# Passive YIG fixed-coupling pilot

## Decision and scope

Test whether a second passive mode permits two phase-sensitive outputs to distinguish a preceding pulse from the current pulse. Use a Tier 1 temporal coupled-mode model. Advance to micromagnetic calibration if a fixed coupling separates the pulse contributions without suppressing the current response below the chosen observation threshold.

## Evidence and assumptions

Watt and Kostylev, [original PDF](../../papers/PhysRevApplied.13.034057.pdf), pp. 2–3, Fig. 1, report a YIG surface-wave delay line in an active feedback experiment. Its passive line provides a reference launch geometry and delay. The active feedback circuit is outside this model. The extra passive mode, its coupling and its lifetime are hypothetical. A mode-level result does not specify a fabricable coupler.

## Architecture and equations

In a frame rotating at the assumed common resonance frequency, use two passive, degenerate modes with equal amplitude decay rate. During a pulse, the first mode alone is driven. The equations are `da/dt = -Gamma a - i kappa b + s(t)` and `db/dt = -Gamma b - i kappa a`. Compare zero coupling with nonzero fixed coupling. The port observables are calibrated complex envelopes proportional to `a` and `b`. The common feed delay precedes both responses. Start at rest. Assume matched terminations, no direct electrical feedthrough, no reflections, and constant coupling. The second channel is a dark reference in the zero-coupling limit.

## Parameters

| Parameter | Value or range | Unit | Source and conditions | Uncertainty |
| --- | --- | --- | --- | --- |
| Reference strip length, width, thickness | 0.022, 0.004, 0.000043 | m | Watt and Kostylev, PDF p. 2 | Reference only |
| Reference antenna spacing and bias | 0.012, about 259,000, in-plane parallel to antennas | m, A/m | Same source, 3250 Oe converted to SI | Bias and geometry are not calibrated for the second mode |
| Common propagation delay | 50 | ns | Same source, PDF p. 3 | Approximate; common delay does not affect relative separability |
| Pulse width and start spacing | 10; 10, 20, 40, 80, 160 | ns | Pilot assumptions | Must fit the measured bandwidth |
| Mode amplitude decay times | 25, 50, 100 | ns | Sensitivity assumptions | Not verified |
| Coupling kappa / 2pi | 0, 1, 2, 5, 10 | MHz | Sensitivity assumptions | Not verified |
| Normalized input envelope | +1 or −1 phase symbol | dimensionless | Coherent phase coding | Drive power and carrier frequency not verified |
| Second-mode geometry, Ms, Aex, Gilbert alpha, anisotropy | Not verified | SI | Required for spatial calibration | No device prediction |

## Run specification

Use exact complex mode propagation for rectangular pulses in Node.js on the local CPU. Evaluate both port envelopes at the end of pulse 2, through an ideal coherent demodulator. Compute each pulse contribution separately using linearity. Expected runtime under 5 s and output under 30 KB. No random inputs.

## Baselines and validation

Check the zero-coupling rectangular-pulse limit, agreement between single and split time propagation, and exact unforced energy decay. Compare the old pulse vector with the current pulse vector after projecting out the latter in real I/Q space. Also report port-1-only and amplitude-only behavior where applicable. Use a two-mode or micromagnetic calibration against measured or source-specific coupling, linewidth, antenna bandwidth and group delay as the higher-fidelity check.

## Outputs and decision rule

Report arrival and sampling times, complex amplitudes, phases and the magnitude of the old-pulse component orthogonal to the current pulse. Normalize by the uncoupled response to one pulse. Use 0.1 for the separable old response and 0.5 for the current response as screening thresholds. These are dimensionless pilot criteria, with noise and electrical calibration unresolved. Both thresholds must hold to advance a candidate for calibration.
