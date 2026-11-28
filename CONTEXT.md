# SpinNN research context

## Research Objectives and Scope

### Primary objective

Design **YIG-based spin-wave information-processing architectures** and determine, by simulation and transparent benchmarks, when they offer practical computational functions. Investigate three distinct tracks:

- **A — Physical reservoir computing (PRC):** a driven YIG dynamical system whose internal physics is usually fixed while an electronic/software readout is trained. Establish fading memory, accessible dynamical states, nonlinearity where required, and competitive task performance.
- **B — Trainable spin-wave neural networks:** magnonic interference, routing, or coupled-mode networks whose geometry, phase, bias fields, coupling, or other **physically implementable internal weights** can be designed or adjusted. Do not mistake a fixed wave network plus trained readout for a physically trainable network.

- **C — Language models with embedded physical dynamics:** benchmark a language model whose internal state update incorporates a physical model before fabricating a device for this architecture. Start with a discretized Landau–Lifshitz–Gilbert (LLG) state module in one layer of a small causal Transformer. Test whether the dynamics improve sequence memory or next-token prediction under controlled budgets. For a hardware candidate, map the useful dynamics and required input/output observables to a realizable YIG system.

Compare inductive/CPW excitation, YIG waveguides, interferometers, patterned/coupled resonators, and **Pt/YIG/Pt SHE-input–ISHE-output** proposals. Pt/YIG/Pt is a candidate architecture, not an established operating reservoir in this project. Do not impose fading-memory criteria on a feedforward network that does not claim temporal memory.

### Central design questions

For each architecture specify: (1) input encoding, state, output, and physically controllable parameters; (2) what computation occurs in YIG versus transducers/electronics/software; (3) target geometry, field magnitude/direction, frequency and time scales; (4) damping, noise, thermal effects, fabrication tolerance and readout bandwidth; (5) measurable performance relative to linear/electronic baselines; (6) exactly what simulation result would reject or advance the design.

**Initial milestone:** model a single YIG spin-wave delay line with one input and two observation channels; establish propagation, delay, attenuation and accessible memory before proposing complex networks. Then compare a branched/interference device and a Pt-based input/output version. Choose numerical geometry from verified sources or label it as a sweep assumption; do not silently fix film thickness or interface efficiency.

## Simulation models and physical scope

1. **Tier 0 — analytic checks.** Equilibrium magnetization, film FMR/Kittel limits, exchange–dipolar spin-wave dispersion, group velocity, phase, attenuation, thickness and width modes, and boundary assumptions.
2. **Tier 1 — reduced computational models.** Transfer or scattering, coupled-mode, delay, and complex-envelope models describe the input `u(t)`, dynamical state `x(t)`, physical controls `theta`, observable `y(t)`, and optional trained readout `W_out`.
3. **Tier 2 — micromagnetic reference.** Landau–Lifshitz–Gilbert dynamics can resolve spatial magnetization with exchange, demagnetizing fields, anisotropy, Zeeman fields, damping, and excitation. Thermal fields or spin torques can be included when relevant.
4. **Tier 3 — Pt/YIG/Pt transduction and transport.** Absolute ISHE voltage predictions require a model of spin injection into YIG and spin-to-charge conversion at the output. The relevant transport may include coherent spin-wave propagation, incoherent magnon diffusion, and heat diffusion.

Linear wave interference is linear in field amplitude. Intensity detection squares the amplitude and can give a nonlinear measured response. LLG dynamics can be nonlinear and deterministic. The effect of stronger nonlinearity or lower damping on computing performance depends on the task and operating point.

## Simulation-first roadmap

- **M0:** inspect actual tools/hardware and build a source-based YIG parameter ledger; validate FMR/dispersion and a small LLG reference case.
- **M1:** YIG delay line: pulse propagation, delay, attenuation, response versus field/frequency/geometry; compare to analytic dispersion.
- **M2:** minimal PRC: realistic observations, memory capacities and nonlinear tasks; compare with linear and no-propagation baselines.
- **M3:** minimal neural network: two-path interferometer, branching network or coupled modes; physically implementable weights, inverse-design or tuning, robustness.
- **M4:** Pt/YIG/Pt: add justified injection/readout, transport, heat and crosstalk models; estimate electrical observability with uncertainties.
- **M5:** compare candidate designs and issue one actionable geometry/parameter table, credible predicted plots and a list of unresolved verification requirements.

- **Track C milestone (before fabrication for Track C):** compare the LLG model with a standard Transformer and a generic recurrent module with the same input/output structure. Use the same dataset splits, tokenizer, context length and training token budget. Match trainable parameter counts as closely as practical and report differences in compute, inference throughput and peak memory. Measure synthetic long-range retrieval accuracy and held-out next-token loss across multiple seeds. If a gain over the recurrent control reproduces, ablate the LLG terms and compare the required response with validated YIG delay-line simulations before selecting a fabrication candidate.
