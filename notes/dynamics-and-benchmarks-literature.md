# Shared methods — LLG modeling and computing benchmarks

## Which methods and controls carry across YIG reservoirs and token-driven LLG experiments

### Research question

Which methods and controls carry across YIG reservoirs and token-driven LLG experiments?

### Papers and evidence

- *Recent advances in physical reservoir computing: A review*. Overview of physical reservoir architectures and benchmarks. Survey evidence locations: [PDF p. 3], [PDF p. 12], [PDF p. 1]. [Survey entry](survey.md#1-s20-s0893608019300784-mainpdf)
- *Metrics for spin-based computing*. Metrics for comparing spin-based computing. Survey evidence locations: [PDF p. 2], [PDF p. 3], [PDF p. 4]. [Survey entry](survey.md#251017653v2pdf)
- *Pattern Recognition in a Bucket*. Foundational liquid-state computing reference. Survey evidence locations: [PDF p. 5], [PDF p. 6]. [Survey entry](survey.md#978-3-540-39432-7_63pdf)
- *Information Processing Capacity of Spintronic Oscillator*. Information processing capacity for a spintronic oscillator. Survey evidence locations: [PDF p. 3]. [Survey entry](survey.md#advanced-intelligent-systems---2023---tsunegi---information-processing-capacity-of-spintronic-oscillatorpdf)
- *Spin-wave emission with current-controlled frequency by a PMA-based spin-Hall oscillator*. Current tuning in a PMA-based spin Hall oscillator as a cross-platform example. Survey evidence locations: [PDF p. 1]. [Survey entry](survey.md#bechberger-2026-current-controlledpdf)
- *Tutorial: Simulating modern magnetic material systems in mumax3*. MuMax3 setup for spin-orbit-torque simulations. Survey evidence locations: [PDF p. 7], [PDF p. 13], [PDF p. 10]. [Survey entry](survey.md#joos-2023-mumax-sotpdf)
- *Generation linewidth of an auto-oscillator with a nonlinear frequency shift: Spin-torque nano-oscillator*. Nonlinear frequency shift and auto-oscillator linewidth. Survey evidence locations: [PDF p. 1]. [Survey entry](survey.md#kim-2008pdf)
- *Nakajima_2020_Jpn._J._Appl._Phys._59_060501.pdf*. Physical reservoir computing overview. Title unverified in the survey. Survey evidence locations: [PDF p. 2]. [Survey entry](survey.md#nakajima_2020_jpn_j_appl_phys_59_060501pdf)
- *Real-time Hall-effect detection of current-induced magnetization dynamics in ferrimagnets*. Time-resolved Hall readout in Pt/GdFeCo as a cross-material measurement reference. Survey evidence locations: [PDF p. 4]. [Survey entry](survey.md#s41467-021-20968-0pdf)
- *Nonlinear Auto-Oscillator Theory of Microwave Generation by Spin-Polarized Current*. Reduced nonlinear oscillator models for bias, linewidth and locking. Survey evidence locations: [PDF p. 1], [PDF p. 30]. [Survey entry](survey.md#slavin-2009pdf)
- *Information Processing Capacity of Dynamical Systems*. Information processing capacity framework. Survey evidence locations: [PDF p. 1]. [Survey entry](survey.md#srep00514pdf)
- *Nonlinear analysis of magnetization dynamics excited by spin Hall eﬀect*. Theoretical nonlinear LLG analysis of spin Hall excitation. Survey evidence locations: [PDF p. 1]. [Survey entry](survey.md#taniguchi-2015pdf)
- *Instability analysis of spin-torque oscillator with an in-plane magnetized free layer and a perpendicularly magnetized pinned layer*. Stability and self-oscillation thresholds in a spin-torque geometry. Survey evidence locations: [PDF p. 3], [PDF p. 7], [PDF p. 10]. [Survey entry](survey.md#taniguchi-2016pdf)

### Comparison and synthesis

Benchmark references separate what is measured from the mechanism that generates the state. Oscillator and solver references help define reduced models, stability checks and observables. Project inference: transfer benchmark definitions and validation procedures across platforms while keeping material-specific parameters tied to each setup.

### Open questions and next decision

For Track A use matched readout dimensionality and delayed tasks. For Track C compare with a generic recurrent control under matched state size and budget, then test state-reset and LLG-term ablations.
