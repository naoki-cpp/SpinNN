"""Evaluate installed Orbit/LLG variants through a pinned LM Evaluation Harness."""

import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

import torch
from lm_eval import evaluator
from lm_eval.models.huggingface import HFLM
from lm_eval.models.utils_hf import stop_sequences_criteria

from orbit_llg import install_llg, set_llg_enabled
from orbit_controls import install_control
from orbit_benchmark import recompute_frozen_linear, token_loss, windows

TASKS = (
    "arc_challenge", "arc_easy", "boolq", "hellaswag", "mmlu",
    "openbookqa", "piqa", "sciq", "winogrande", "gsm8k",
)


def adapt(model, tokenizer, adapters, q4_linear, corpus, seed):
    raw = corpus.read_bytes()
    text = raw.decode("utf-8")
    batches = windows(tokenizer, text[:len(text) * 9 // 10], 24, 3, seed)
    torch.manual_seed(seed)
    adapters.float().requires_grad_(True)
    recompute_frozen_linear(model, q4_linear)
    optimizer = torch.optim.AdamW(adapters.parameters(), lr=0.0002)
    losses = []
    for batch in batches:
        optimizer.zero_grad(set_to_none=True)
        loss = token_loss(model, batch)
        if not torch.isfinite(loss):
            raise FloatingPointError("Nonfinite adapter training loss")
        loss.backward()
        if not all(p.grad is not None and torch.isfinite(p.grad).all() for p in adapters.parameters()):
            raise FloatingPointError("Missing or nonfinite adapter gradient")
        optimizer.step()
        losses.append(loss.item())
    adapters.zero_grad(set_to_none=True)
    adapters.requires_grad_(False)
    return {"corpus_sha256": hashlib.sha256(raw).hexdigest(), "seed": seed,
            "losses": losses, "tokens": 72, "learning_rate": 0.0002}


class OrbitHarness(HFLM):
    def _model_call(self, inps, attn_mask=None, labels=None):
        if labels is not None:
            raise ValueError("Orbit uses causal language modeling")
        with torch.no_grad():
            return self.model(input_ids=inps, attention_mask=attn_mask, use_cache=False).logits

    def _model_generate(self, context, max_length, stop, **generation_kwargs):
        generation_kwargs.pop("use_cache", None)
        if generation_kwargs.get("temperature", 0) == 0:
            generation_kwargs.setdefault("do_sample", False)
            generation_kwargs.pop("temperature", None)
        criteria = stop_sequences_criteria(self.tokenizer, stop, context.shape[1], context.shape[0])
        return self.model.generate(
            input_ids=context, max_length=max_length, stopping_criteria=criteria,
            pad_token_id=self.tokenizer.pad_token_id, use_cache=False, **generation_kwargs,
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model_dir", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--mode", choices=("orbit", "base", "reset", "carry", "mlp2", "gru"), required=True)
    parser.add_argument("--exchange", type=float, default=0.0, help="Signed dimensionless ring exchange")
    parser.add_argument("--topology", choices=("ring", "ring-opposite"), default="ring")
    parser.add_argument("--substeps", type=int, default=4, help="Coupled LLG substeps per token")
    parser.add_argument("--adapter", type=Path, help="Orbit or LLG state_dict from adapter training")
    parser.add_argument("--adapt-corpus", type=Path, help="Pre-adapt LLG on separate local text")
    parser.add_argument("--adapt-seed", type=int, default=11)
    parser.add_argument("--tasks", nargs="+", choices=(*TASKS, "mmlu_elementary_mathematics"),
                        default=TASKS)
    parser.add_argument("--limit", type=int, help="Maximum examples per leaf task")
    parser.add_argument("--max-length", type=int)
    parser.add_argument("--num-fewshot", type=int)
    parser.add_argument("--chat-template", action="store_true")
    parser.add_argument("--precision", choices=("release", "auto", "fp16"), default="release",
                        help="Keep the published BF16 loader precision, or choose a comparison override")
    parser.add_argument("--max-gen-tokens", type=int, help="Optional cap for small generation tests")
    args = parser.parse_args()
    if args.limit is not None and args.limit < 1:
        parser.error("--limit must be positive")
    if args.max_gen_tokens is not None and args.max_gen_tokens < 1:
        parser.error("--max-gen-tokens must be positive")
    if args.exchange != 0 and args.mode not in {"reset", "carry"}:
        parser.error("--exchange requires reset or carry mode")
    if args.substeps < 1:
        parser.error("--substeps must be positive")
    if args.adapt_corpus and args.mode not in {"reset", "carry"}:
        parser.error("Corpus adaptation requires an LLG mode")
    if args.adapter and args.mode == "base":
        parser.error("The base mode does not use adapter weights")
    if args.mode in {"mlp2", "gru"} and not args.adapter:
        parser.error("Classical controls require a trained adapter")
    if args.adapter and args.adapt_corpus:
        parser.error("Select either --adapter or --adapt-corpus")
    if args.output.exists() or not args.output.parent.is_dir():
        parser.error("Output must be a new file in an existing directory")
    if not (args.model_dir / "backbone/model.safetensors").is_file():
        parser.error("Orbit release must be present locally")
    if not torch.cuda.is_available():
        parser.error("CUDA is required for this benchmark")
    native_bf16 = torch.cuda.is_bf16_supported(including_emulation=False)
    if args.precision == "release" and not native_bf16:
        parser.error("Release precision requires a GPU with native BF16 support; "
                     "use --precision auto or fp16 for a separate comparison")
    sys.path.insert(0, str(args.model_dir.resolve()))
    from orbit import Q4Linear, load_model

    model, tokenizer = load_model(str(args.model_dir.resolve()))
    bf16 = args.precision == "release" or (args.precision == "auto" and native_bf16)
    if not bf16:
        model.half()
        model._orbit_adapters.float()
    training = None
    if args.mode == "orbit" and args.adapter:
        adapters = model._orbit_adapters.float()
        adapters.load_state_dict(torch.load(args.adapter, weights_only=True, map_location="cpu"))
        for adapter in adapters.values():
            for path in adapter.core.paths:
                path.compile()
    if args.mode != "orbit":
        if args.mode in {"mlp2", "gru"}:
            adapters = install_control(model, args.mode)
        else:
            adapters = install_llg(
                model, "carry" if args.mode == "carry" else "reset",
                exchange=args.exchange, substeps=args.substeps,
                topology=args.topology,
            )
        if args.adapter:
            adapters.float()
            adapters.load_state_dict(torch.load(args.adapter, weights_only=True, map_location="cpu"))
        if args.adapt_corpus:
            training = adapt(model, tokenizer, adapters, Q4Linear, args.adapt_corpus, args.adapt_seed)
        if args.mode == "base":
            set_llg_enabled(model, False)

    wrapped = OrbitHarness(pretrained=model, tokenizer=tokenizer, backend="causal",
                           batch_size=1, max_length=args.max_length, enable_thinking=False)
    torch.cuda.reset_peak_memory_stats()
    started = time.perf_counter()
    result = evaluator.simple_evaluate(
        model=wrapped, tasks=list(args.tasks), limit=args.limit, num_fewshot=args.num_fewshot,
        apply_chat_template=args.chat_template, log_samples=True,
        gen_kwargs={"max_gen_toks": args.max_gen_tokens} if args.max_gen_tokens is not None else None,
    )
    torch.cuda.synchronize()
    result["orbit_eval"] = {
        "mode": args.mode, "adapter": str(args.adapter) if args.adapter else None, "training": training,
        "llg_exchange": args.exchange, "llg_substeps": args.substeps if args.exchange else None,
        "llg_topology": args.topology if args.exchange else None,
        "limit_per_leaf": args.limit, "max_length": args.max_length,
        "generation_token_cap": args.max_gen_tokens,
        "num_fewshot_override": args.num_fewshot, "chat_template": args.chat_template,
        "gpu": torch.cuda.get_device_name(), "torch": torch.__version__, "cuda": torch.version.cuda,
        "precision_policy": args.precision, "native_bf16": native_bf16,
        "dtype": "bf16" if bf16 else "fp16", "seconds": time.perf_counter() - started,
        "peak_allocated_bytes": torch.cuda.max_memory_allocated(),
    }
    with args.output.open("x", encoding="utf-8") as output:
        json.dump(result, output, ensure_ascii=False, indent=2, default=str)


if __name__ == "__main__":
    main()
