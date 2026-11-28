"""Probe delayed symbol retrieval from the frozen Orbit LLG core's m_x and m_y.

Inputs are dimensionless, eight-channel drives bounded by pi. A seeded random
symbol replaces channel zero at one time index. Independent distractors fill
all other entries. Only the state after the last input is visible to a ridge
readout fitted separately per hook, delay, and exchange condition.
"""

import argparse
import hashlib
import json
import platform
from pathlib import Path

import torch

from orbit_llg import LLGCore


@torch.no_grad()
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkpoint", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--exchange", type=float, required=True)
    parser.add_argument("--substeps", type=int, default=4)
    args = parser.parse_args()
    if args.exchange == 0 or args.substeps < 1 or args.output.exists():
        parser.error("Use nonzero exchange, positive substeps and a fresh output path")

    torch.set_num_threads(1)
    weights = torch.load(args.checkpoint, map_location="cpu", weights_only=True)
    hooks = {
        key.rsplit(".", 2)[0]: value
        for key, value in weights.items()
        if key.endswith(".core.log_step")
    }
    if not hooks:
        raise ValueError("No trained LLG integration steps found in checkpoint")

    train_size, test_size, length = 1024, 512, 48
    delays = (0, 1, 2, 4, 8, 16, 32)
    seeds = (17, 29, 41)
    ridge = 1e-2
    rows = []
    for seed in seeds:
        rng = torch.Generator().manual_seed(seed)
        shape = (train_size + test_size, length, 8)
        distractors = (2 * torch.rand(shape, generator=rng, dtype=torch.float64) - 1) * torch.pi
        labels = torch.randint(4, (shape[0],), generator=rng)
        targets = torch.nn.functional.one_hot(labels, 4).double()
        for delay in delays:
            drive = distractors.clone()
            drive[:, -1 - delay, 0] = (2 * labels.double() / 3 - 1) * torch.pi
            for hook, log_step in hooks.items():
                predictions = {}
                for name, exchange, substeps in (
                    ("off", 0.0, args.substeps),
                    ("on", args.exchange, args.substeps),
                    ("refined", args.exchange, 4 * args.substeps),
                ):
                    core = LLGCore("carry", exchange=exchange, substeps=substeps).double()
                    core.log_step.copy_(log_step)
                    features = core(drive)[:, -1]
                    if not torch.isfinite(features).all():
                        raise FloatingPointError("Nonfinite spin readout")
                    fit = features[:train_size]
                    features = (features - fit.mean(0)) / fit.std(0).clamp_min(1e-12)
                    fit = features[:train_size]
                    centered_targets = targets[:train_size] - targets[:train_size].mean(0)
                    gram = fit.T @ fit + train_size * ridge * torch.eye(fit.shape[1], dtype=fit.dtype)
                    readout = torch.linalg.solve(gram, fit.T @ centered_targets)
                    scores = features[train_size:] @ readout + targets[:train_size].mean(0)
                    predictions[name] = scores.argmax(1).eq(labels[train_size:])

                rows.append({
                    "seed": seed, "delay": delay, "hook": hook,
                    **{name: int(correct.sum()) for name, correct in predictions.items()},
                    "on_only": int((predictions["on"] & ~predictions["off"]).sum()),
                    "off_only": int((predictions["off"] & ~predictions["on"]).sum()),
                    "refinement_flips": int((predictions["refined"] != predictions["on"]).sum()),
                })

    result = {
        "checkpoint": str(args.checkpoint),
        "checkpoint_sha256": hashlib.sha256(args.checkpoint.read_bytes()).hexdigest(),
        "core_sha256": hashlib.sha256(Path(__file__).with_name("orbit_llg.py").read_bytes()).hexdigest(),
        "probe_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "torch": torch.__version__, "python": platform.python_version(), "dtype": "float64",
        "exchange": args.exchange, "topology": "ring", "substeps": args.substeps,
        "train": train_size, "test": test_size, "length": length, "ridge": ridge,
        "delays": delays, "seeds": seeds, "chance": 0.25,
        "log_step": {hook: value.tolist() for hook, value in hooks.items()},
        "rows": rows,
    }
    with args.output.open("x", encoding="utf-8") as output:
        json.dump(result, output, indent=2)


if __name__ == "__main__":
    main()
