"""Bounded, paired Orbit-9B benchmark on a local text corpus and release."""

import argparse
import hashlib
import json
import math
import sys
import time
from pathlib import Path

import torch
from torch.nn import functional as F
from torch.utils.checkpoint import checkpoint

from orbit_llg import install_llg, set_llg_enabled


def windows(tokenizer, text, context, count, seed):
    ids = tokenizer(text, add_special_tokens=False, verbose=False)["input_ids"]
    if len(ids) < count * (context + 1):
        raise ValueError("Insufficient tokens for disjoint benchmark windows")
    offsets = range(0, len(ids) - context, context + 1)
    rng = torch.Generator().manual_seed(seed)
    indices = torch.randperm(len(offsets), generator=rng)[:count].tolist()
    return [torch.tensor([ids[offsets[i]:offsets[i] + context + 1]]) for i in indices]


def token_loss(model, ids):
    ids = ids.to("cuda")
    logits = model(input_ids=ids[:, :-1], use_cache=False).logits
    return F.cross_entropy(logits[0].float(), ids[0, 1:])


@torch.inference_mode()
def evaluate(model, batches):
    token_loss(model, batches[0])
    torch.cuda.synchronize()
    torch.cuda.reset_peak_memory_stats()
    start = time.perf_counter()
    losses = [token_loss(model, ids) for ids in batches]
    torch.cuda.synchronize()
    elapsed = time.perf_counter() - start
    values = torch.stack(losses).cpu().tolist()
    if not all(math.isfinite(value) for value in values):
        raise FloatingPointError("Nonfinite evaluation loss")
    count = sum(ids.shape[-1] - 1 for ids in batches)
    return {"loss": sum(values) / len(values), "window_losses": values, "tokens": count,
            "seconds": elapsed, "tokens_per_second": count / elapsed,
            "peak_allocated_bytes": torch.cuda.max_memory_allocated(),
            "peak_reserved_bytes": torch.cuda.max_memory_reserved()}


def recompute_frozen_linear(root, q4_linear):
    # Frozen quantized matrices are unpacked in forward. Recompute them in backward.
    for module in root.modules():
        if type(module) is q4_linear:
            original = module.forward

            def forward(x, run=original):
                if torch.is_grad_enabled() and x.requires_grad:
                    return checkpoint(run, x, use_reentrant=False)
                return run(x)

            module.forward = forward


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model_dir", type=Path)
    parser.add_argument("corpus", type=Path)
    parser.add_argument("--context", type=int, default=24)
    parser.add_argument("--steps", type=int, default=3)
    parser.add_argument("--windows", type=int, default=4)
    parser.add_argument("--seeds", type=int, nargs="+", default=[11, 22, 33])
    args = parser.parse_args()
    if min(args.context, args.steps, args.windows) < 1:
        parser.error("context, steps, and windows must be positive")
    if not (args.model_dir / "backbone/model.safetensors").is_file():
        parser.error("Orbit backbone must be present locally")
    if not torch.cuda.is_available():
        parser.error("CUDA is required for this benchmark")
    sys.path.insert(0, str(args.model_dir.resolve()))
    from orbit import Q4Linear, load_model

    raw = args.corpus.read_bytes()
    corpus = raw.decode("utf-8")
    boundary = len(corpus) * 9 // 10
    report = {
        "config": vars(args) | {"model_dir": str(args.model_dir), "corpus": str(args.corpus),
                                "corpus_sha256": hashlib.sha256(raw).hexdigest(),
                                "test_seed": 7919, "lr": 0.0002, "train_characters": boundary},
        "environment": {"torch": torch.__version__, "cuda": torch.version.cuda,
                        "gpu": torch.cuda.get_device_name(), "python": sys.version.split()[0]},
        "results": {},
    }
    print("Loading verified local Orbit model", flush=True)
    model, tokenizer = load_model(str(args.model_dir.resolve()))
    dtype = "bfloat16" if torch.cuda.is_bf16_supported(including_emulation=False) else "float16"
    if dtype == "float16":
        model.half()
        # The published adapter explicitly converts its FFN input to FP32.
        model._orbit_adapters.float()
    report["environment"]["model_dtype"] = dtype
    test = windows(tokenizer, corpus[boundary:], args.context, args.windows, 7919)
    results = report["results"]
    results["orbit"] = evaluate(model, test)
    print("Finished published Orbit inference", flush=True)
    adapters = install_llg(model, "carry", trainable=True)
    # Keep tiny trainable parameters in FP32 for stable optimizer updates.
    adapters.float()
    recompute_frozen_linear(model, Q4Linear)
    set_llg_enabled(model, False)
    results["base"] = evaluate(model, test)
    set_llg_enabled(model, True)
    initial = {key: value.detach().clone() for key, value in adapters.state_dict().items()}
    for mode in ("reset", "carry"):
        results[mode] = []
        for adapter in adapters.values():
            adapter.core.mode = mode
        for seed in args.seeds:
            adapters.load_state_dict(initial)
            torch.manual_seed(seed)
            train = windows(tokenizer, corpus[:boundary], args.context, args.steps, seed)
            optimizer = torch.optim.AdamW(adapters.parameters(), lr=0.0002)
            before = evaluate(model, test)
            torch.cuda.reset_peak_memory_stats()
            start = time.perf_counter()
            losses = []
            for ids in train:
                optimizer.zero_grad(set_to_none=True)
                loss = token_loss(model, ids)
                if not torch.isfinite(loss):
                    raise FloatingPointError("Nonfinite training loss")
                loss.backward()
                if not all(p.grad is not None and torch.isfinite(p.grad).all() for p in adapters.parameters()):
                    raise FloatingPointError("Missing or nonfinite adapter gradients")
                optimizer.step()
                losses.append(loss.item())
            torch.cuda.synchronize()
            training = {"losses": losses, "seconds": time.perf_counter() - start,
                        "peak_allocated_bytes": torch.cuda.max_memory_allocated(),
                        "tokens": args.steps * args.context}
            del optimizer
            adapters.zero_grad(set_to_none=True)
            after = evaluate(model, test)
            results[mode].append({"seed": seed, "before": before, "after": after, "training": training})
            print(f"Finished LLG {mode}, seed {seed}", flush=True)
    report["adapter_parameters"] = sum(p.numel() for p in adapters.parameters())
    report["checks"] = {"same_test_windows": True, "unadapted_backbone_frozen": True,
                        "native_bfloat16": dtype == "bfloat16", "kv_cache": False}
    print("BENCHMARK_JSON", json.dumps(report), flush=True)


if __name__ == "__main__":
    main()
