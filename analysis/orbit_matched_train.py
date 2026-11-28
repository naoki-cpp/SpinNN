"""Train Orbit and LLG adapters under a shared, locally reproducible protocol."""

import argparse
import hashlib
import json
import math
import sys
from pathlib import Path
from types import MethodType

import torch

from orbit_benchmark import evaluate, recompute_frozen_linear, token_loss, windows
from orbit_llg import install_llg
from orbit_controls import install_control


def trainable_ring_forward(core, x):
    from orbit import _gate

    shape = x.shape[:-1]
    x = x.reshape(-1, 8)
    states = []
    for path in core.paths:
        state = path.encode(x)
        for layer in range(3):
            for q in range(8):
                a, b = path.theta[layer, q]
                c, s = torch.cos(a / 2), torch.sin(a / 2)
                state = _gate(state, torch.stack((c, -s, s, c)).reshape(2, 2), q)
                e = torch.exp(-0.5j * b)
                state = _gate(state, torch.diag(torch.stack((e, e.conj()))), q)
            for permutation in path.permutations[layer]:
                state = state.index_select(-1, permutation)
        states.append(state)
    amplitudes = core.route(x).softmax(-1).sqrt() * torch.exp(1j * core.phase)
    joint = torch.stack(states, dim=1) * amplitudes[:, :, None]
    ref = core.paths[0]
    z = joint.abs().square().sum(1) @ ref.z_sign
    cross = sum(
        (joint.conj()[:, :, None, :] * joint[:, perm][:, :, ref.x_index]).sum((1, 3)).real
        for perm in (core.perm1, core.perm2)
    ) / 2
    return torch.cat((z, cross), -1).reshape(*shape, 16)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model_dir", type=Path)
    parser.add_argument("corpus", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--mode", required=True, choices=("orbit", "reset", "carry", "mlp2", "gru"))
    parser.add_argument("--steps", type=int, default=200)
    parser.add_argument("--examples-per-step", type=int, default=5)
    parser.add_argument("--seed", type=int, default=17)
    parser.add_argument("--exchange", type=float, default=0.0)
    parser.add_argument("--topology", choices=("ring", "ring-opposite"), default="ring")
    parser.add_argument("--substeps", type=int, default=8)
    args = parser.parse_args()
    if min(args.steps, args.examples_per_step) < 1:
        parser.error("Training steps and examples per step must be positive")
    if not math.isfinite(args.exchange) or args.substeps < 1:
        parser.error("Exchange must be finite and substeps must be positive")
    if args.mode not in {"reset", "carry"} and args.exchange != 0:
        parser.error("Exchange is only available for LLG")
    args.output.mkdir()
    sys.path.insert(0, str(args.model_dir.resolve()))
    from orbit import Q4Linear, load_model

    model, tokenizer = load_model(str(args.model_dir.resolve()))
    model.requires_grad_(False)
    native_bf16 = torch.cuda.is_bf16_supported(including_emulation=False)
    if not native_bf16:
        model.half()
    adapters = model._orbit_adapters.float()
    device = next(adapters.parameters()).device
    raw = args.corpus.read_bytes()
    text = raw.decode("utf-8")
    boundary = len(text) * 9 // 10
    context = 24
    train = windows(tokenizer, text[:boundary], context, args.steps * args.examples_per_step, args.seed)
    dev = windows(tokenizer, text[boundary:], context, 16, 7919)
    lr = 0.0002
    if args.mode == "orbit":
        x = torch.linspace(-math.pi, math.pi, 24, device=device).reshape(3, 8)
        with torch.no_grad():
            for adapter in adapters.values():
                if not native_bf16:
                    for path in adapter.core.paths:
                        path.compile()
                expected = adapter.core(x)
                actual = trainable_ring_forward(adapter.core, x)
                torch.testing.assert_close(actual, expected, atol=1e-5, rtol=1e-5)
                adapter.core.forward = MethodType(trainable_ring_forward, adapter.core)
    elif args.mode in {"mlp2", "gru"}:
        torch.manual_seed(args.seed)
        adapters = install_control(model, args.mode).float()
    else:
        adapters = install_llg(
            model, args.mode, trainable=True, exchange=args.exchange, substeps=args.substeps,
            topology=args.topology,
        ).float()

    torch.manual_seed(args.seed)
    for adapter in adapters.values():
        adapter.down.reset_parameters()
        adapter.up.reset_parameters()
    if args.mode == "orbit":
        with torch.no_grad():
            for adapter in adapters.values():
                adapter.core.route.reset_parameters()
                adapter.core.phase.zero_()
                for path in adapter.core.paths:
                    path.theta.normal_(std=0.05)
    adapters.requires_grad_(True)
    recompute_frozen_linear(model, Q4Linear)
    optimizer = torch.optim.AdamW(adapters.parameters(), lr=lr)
    config = {
        "mode": args.mode, "seed": args.seed, "steps": args.steps,
        "examples": len(train), "examples_per_step": args.examples_per_step,
        "context": context, "corpus_sha256": hashlib.sha256(raw).hexdigest(),
        "ordered_training_sha256": hashlib.sha256(
            torch.cat(train).numpy().tobytes()
        ).hexdigest(),
        "lr": lr, "optimizer": "AdamW", "loss": "next-token cross-entropy",
        "trainable_parameters": sum(p.numel() for p in adapters.parameters()),
        "exchange": args.exchange, "substeps": args.substeps if args.exchange else None,
        "topology": args.topology if args.exchange else None,
        "dtype": "bf16" if native_bf16 else "fp16", "torch": torch.__version__,
        "cuda": torch.version.cuda, "gpu": torch.cuda.get_device_name(),
    }
    (args.output / "config.json").write_text(json.dumps(config, indent=2))
    best = evaluate(model, dev)["loss"]
    print(f"initial held-out loss {best:.6f}", flush=True)
    torch.save(adapters.state_dict(), args.output / "best.pt")
    with (args.output / "metrics.jsonl").open("x", encoding="utf-8") as log:
        for step in range(1, args.steps + 1):
            optimizer.zero_grad(set_to_none=True)
            first = (step - 1) * args.examples_per_step
            losses = []
            for batch in train[first:first + args.examples_per_step]:
                loss = token_loss(model, batch)
                if not torch.isfinite(loss):
                    raise FloatingPointError("Nonfinite training loss")
                (loss / args.examples_per_step).backward()
                losses.append(loss.item())
            if not all(p.grad is not None and torch.isfinite(p.grad).all() for p in adapters.parameters()):
                raise FloatingPointError("Missing or nonfinite adapter gradients")
            optimizer.step()
            record = {"step": step, "training_loss": sum(losses) / len(losses)}
            if step % 20 == 0 or step == args.steps:
                val = evaluate(model, dev)["loss"]
                record["validation_loss"] = val
                if val <= best:
                    best = val
                    torch.save(adapters.state_dict(), args.output / "best.pt")
            log.write(json.dumps(record) + "\n")
            log.flush()
            print(json.dumps(record), flush=True)
    torch.save(adapters.state_dict(), args.output / "last.pt")


if __name__ == "__main__":
    main()
