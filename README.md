# SpinNN

SpinNN explores spin-wave computing in yttrium iron garnet (YIG) and sequence models with magnetization dynamics through simulation. See the [research roadmap](CONTEXT.md) and [YIG coupling study](analysis/designs/yig-fixed-coupling-pilot.md).

## LLG language model

SpinNN replaces the simulated quantum circuit in LeonaQ-Orbit-9B's adapters with eight spins governed by the Landau–Lifshitz–Gilbert (LLG) equation. The adapter supports token-wise reset, state carryover, and configurable nearest-neighbor ring coupling.

Across eight completed tasks, mean accuracy was **69.19%** for the Qwen baseline, **69.16%** for uncoupled LLG, and **69.18%** for antiferromagnetically coupled LLG. The two LLG conditions used the same trained weights.

[Interim report (Japanese)](analysis/spinnn-benchmark-interim-20261125-ja.html) · [Results CSV](analysis/benchmark-results-20261127.csv) · [Adapter code](analysis/orbit_llg.py)

## Run the experiments

Set up the [CPU notebook](analysis/track-c-llg-transformer.ipynb) with uv, then select the **SpinNN (CPU)** kernel in JupyterLab.

```sh
uv sync --locked --group notebook
uv run --locked --group notebook python -m ipykernel install --user --name spinnn-cpu --display-name "SpinNN (CPU)"
```

GPU evaluation requires CUDA-enabled PyTorch, a local copy of [Orbit-9B](https://huggingface.co/LeonaQuantum/LeonaQ-Orbit-9B/tree/22e37091bf5ebae21a5f61c22cb70db6b3f6982d), and LM Evaluation Harness. See the [benchmark protocol](analysis/orbit-public-benchmark.md) for setup and evaluation settings.
