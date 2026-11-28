# Track C plan — LLG versus matched selective recurrence

## Decision and scope

Test whether carrying a dimensionless LLG state improves delayed retrieval over a generic selective recurrence in a small frozen Transformer. This pilot is an auxiliary test of the memory mechanism. The main benchmark compares the published Orbit-9B simulated quantum circuit against its LLG replacement on the same frozen Qwen3.5-9B backbone and the same ten benchmark tasks.

## Evidence and assumptions

- **Executed evidence.** In an early evaluation, Orbit carryover gained two correct ARC-Easy answers and lost two correct BoolQ answers. The small frozen-adapter run produced low retrieval scores. These observations motivate calibrating the task before comparing updates. [Benchmark interim report](../spinnn-benchmark-interim-20261125-ja.html) · [Small-model notebook](../track-c-llg-frozen-adapter.ipynb)
- **Verified literature.** Mamba uses input-dependent retention and compares selective and time-invariant updates on selective copying (PDF pp. 6, 9, 11). Kojima et al. vary the reasoning and answer-extraction protocol (PDF pp. 4–6). Synthetic retrieval is the primary test. GSM8K is a separate evaluation with a fixed protocol within each comparison. [Survey](../../notes/survey.md#mamba-linear-time-sequence-modeling-with-selective-state-spaces) · [Track C synthesis](../../notes/track-c-prior-work.md#selective-recurrence-and-gsm8k-evaluation-controls)
- **Assumption.** The state update is dimensionless. Geometry, material parameters and conversion to SI time are not applicable.

## Architecture and equations

Reuse the frozen Transformer, adapter location, input and output projections, and residual scale in the [existing notebook](../track-c-llg-frozen-adapter.ipynb). LLG evolves each unit spin with a field constant within a token step: `dm/dτ = -(m × h + α m × (m × h))/(1 + α²)`. Use the notebook's closed-form step. For the generic control use `z_t = r_t ⊙ z_(t-1) + (1 - r_t) ⊙ u_t`, with fixed mappings from the shared projected input to the drive and retention. Use constant retention for the time-invariant control. Match trainable parameter counts for the full-size controls. Report a sensitivity check with 16 active coordinates, corresponding to the intrinsic degrees of freedom of eight unit spins, and disclose any difference in effective capacity.

## Parameters

| Parameter | Value or range | Unit | Source and conditions | Uncertainty |
| --- | --- | --- | --- | --- |
| Backbone width / context | 32 / 24 | features / tokens | Existing notebook | Fixed for pilot |
| LLG state / damping / step | 8 / 0.02 / 1 | spins / dimensionless / dimensionless | Existing notebook | No physical calibration |
| Generic recurrent state | 24 primary, 16 sensitivity | coordinates | Match stored or intrinsic LLG dimensions | Capacity can still differ |
| Residual scale | 0.1 | dimensionless | Existing notebook | Fixed for pilot |
| Training seeds | 11, 22, 33 | seed identifiers | Existing run | Three seeds for pilot |
| Retrieval lags | 4, 10, 18 | tokens | Existing task | Fixed for pilot |
| Final test size | 1,024 per lag and seed | sequences | Proposed | Fixed before final test |

## Run specification

**Proposed.** Extend the existing frozen-adapter notebook and use the JupyterLab CPU kernel. Start with batch size 8, 60 backbone steps, 40 adapter steps and AdamW at 0.003 from the prior run. Calibrate on a separate split and freeze the settings before final testing. Train the backbone once per seed. Share adapter training batches and token budgets across variants. Use disjoint training, calibration and final sequences with common evaluation examples across variants. Record the executed notebook hash, environment, solver, settings and seeds. Planning estimates are under five minutes, 2 GB RAM and 10 MB of output. Check these estimates on the first seed.

## Baselines and validation

Compare the backbone alone, reset LLG, fixed-retention recurrence, selective recurrence and carryover LLG. Reset persistent state at independent sample boundaries. Verify causality, frozen weights, trainable counts, finite gradients and unit spin norm. Cross-check the closed-form LLG step against a refined numerical integrator on representative fields. On calibration examples, require an answer-copy oracle to score 100%, shuffled targets to stay near chance and at least one trained model to exceed chance at the shortest lag. Resolve calibration failures before the final comparison.

## Outputs and decision rule

Report accuracy and cross-entropy by lag and seed, paired correctness differences, parameter counts, throughput and peak memory. Advance if carryover LLG improves on selective recurrence by at least 3 percentage points on average over lags 10 and 18, shows a positive long-lag difference in every seed, and outperforms reset LLG. These are proposed pilot gates. If the gain falls short or varies in sign, record the result as evidence about the small-model memory mechanism. The Orbit-9B versus LLG benchmark has its own matched evaluation protocol. Select a common corpus split and training budget before a later held-out next-token loss comparison.
