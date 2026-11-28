"""Measure delayed linear readout and input mixing in an eight-spin LLG reservoir."""

import hashlib
import json
import math
import time
from pathlib import Path

import torch

import orbit_llg
from orbit_llg import LLGCore


def delayed_readout(train_x, test_x, train_y, test_y):
    mean = train_x.mean(0)
    scale = train_x.std(0).clamp_min(1e-12)
    train_x = (train_x - mean) / scale
    test_x = (test_x - mean) / scale
    target_mean = train_y.mean(0)
    ridge = torch.eye(train_x.shape[-1], dtype=train_x.dtype) * (1e-3 * len(train_x))
    weights = torch.linalg.solve(train_x.T @ train_x + ridge, train_x.T @ (train_y - target_mean))
    error = test_y - (test_x @ weights + target_mean)
    total = (test_y - target_mean).square().sum()
    return float(1 - error.square().sum() / total)


@torch.no_grad()
def main():
    torch.set_num_threads(2)
    started = time.perf_counter()
    lags = (0, 1, 4, 10, 18)
    start = 32
    steps = 64
    n_train, n_test = 96, 48
    seed = 11
    rng = torch.Generator().manual_seed(seed)
    inputs = (2 * torch.rand(n_train + n_test, steps, 8, generator=rng, dtype=torch.float64) - 1)
    probe = torch.zeros(2, 1, 8, dtype=torch.float64)
    probe[1, 0, 0] = math.pi
    results = []
    for exchange, topology in ((0.0, "ring"), *((j, t) for j in (0.2, -0.2)
                                    for t in ("ring", "ring-opposite"))):
        for mode in ("reset", "carry"):
            model = LLGCore(mode, exchange=exchange, substeps=32, topology=topology).double()
            states = model(inputs * math.pi)
            design = states[:, start:].reshape(-1, 16)
            split = n_train * (steps - start)
            scores = {}
            for lag in lags:
                target = inputs[:, start-lag:steps-lag].reshape(-1, 8)
                scores[str(lag)] = delayed_readout(design[:split], design[split:],
                                                   target[:split], target[split:])
            response = model(probe).reshape(2, 8, 2)
            opposite = (response[1, 4] - response[0, 4]).norm().item()
            error = None
            if exchange:
                reference = LLGCore(mode, exchange=exchange, substeps=128, topology=topology).double()
                error = (states[:2] - reference(inputs[:2] * math.pi)).abs().max().item()
                if error > 1e-3:
                    raise RuntimeError(f"Substep convergence failed: {topology}, {exchange}, {mode}: {error}")
            results.append(dict(exchange=exchange, topology=topology, mode=mode,
                                delayed_r2=scores, opposite_probe=opposite, reference_error=error))
    print(json.dumps(dict(seed=seed, torch=torch.__version__, dtype="float64", steps=steps,
                          train_sequences=n_train, test_sequences=n_test, washout=start,
                          ridge_per_row=0.001, substeps=32, reference_substeps=128,
                          core_sha256=hashlib.sha256(Path(orbit_llg.__file__).read_bytes()).hexdigest(),
                          seconds=time.perf_counter() - started, results=results)))


if __name__ == "__main__":
    main()
