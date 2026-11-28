# Draft research plan

<!-- research-workflow:generated:start -->
Project context: `AGENTS.md (research objective section)`. **Draft only; not approved for execution.**

All feasibility, novelty and performance predictions require human assessment.

**PROVISIONAL: Literature survey incomplete (2 failed PDFs).**
This plan uses only independently source-checked evidence already available. Unprocessed papers may change the conclusions; novelty has not been established.

- Unprocessed: `ADVS-12-2411777.pdf`
- Unprocessed: `wang-2023-perspective.pdf`

## Provisional validation agenda (NOT an executable experiment plan)

The candidate hypotheses below are unverified. Their observations and controls describe what must be clarified before a lab protocol can be approved.

### Reducing device size decreases delay time; thinner YIG films lower group velocity to offset this.

- Candidate: `hyp-99f97eac5718b7f5`; review status: `needs_revision`
- Evidence anchors: [044902_1_online.pdf p.6](../papers/044902_1_online.pdf#page=6)
- Alternative mechanism: The observed delay time invariance is due to changes in antenna coupling efficiency or impedance matching rather than intrinsic group velocity changes.
- Alternative mechanism: Spin-wave dispersion relations are dominated by geometric confinement effects that scale differently than film thickness, making simple linear compensation impossible.
- Needed control: Maintain constant bias magnetic field and excitation frequency across all device sizes and film thicknesses to isolate geometric and material parameters.
- Needed control: Use identical antenna designs and separation distances normalized by the scaling factor to ensure fair comparison of propagation physics.
- Missing specification: missing_predictions, missing_falsifiers
- Feasibility, novelty and apparatus availability: unverified; human assessment required.

### PRC uses fixed nonlinear dynamics with trained readout; trainable networks require physically adjustable internal weights.

- Candidate: `hyp-23fd7fa76f1bfa73`; review status: `needs_revision`
- Evidence anchors: [1-s2.0-S0893608019300784-main.pdf p.3](../papers/1-s2.0-S0893608019300784-main.pdf#page=3), [Nakajima_2020_Jpn._J._Appl._Phys._59_060501.pdf p.2](../papers/Nakajima_2020_Jpn._J._Appl._Phys._59_060501.pdf#page=2)
- Alternative mechanism: The observed 'trainability' is actually an artifact of a specific geometric resonance that happens to align with the input, not a generalizable weight adjustment.
- Alternative mechanism: Performance in PRC tasks arises from overfitting the readout layer to noise rather than genuine reservoir dynamics.
- Needed control: Measure spin-wave propagation velocity and attenuation length independently of bias fields to ensure waveguide integrity.
- Needed control: Verify SHE efficiency by measuring voltage across Pt layers without YIG excitation to decouple electronic artifacts from magnonic effects.
- Missing specification: missing_predictions, missing_falsifiers
- Feasibility, novelty and apparatus availability: unverified; human assessment required.

### In YIG/Pt bilayers at high microwave power, the observed spectral deformation is primarily driven by spin-wave excitations rather than uniform magnetization precession (cone mode) or material heating, as evidenced by control measurements on varying line widths that underscore the specific role of spin-wave excitations.

- Candidate: `hyp-1220f6955a547c4a`; review status: `needs_revision`
- Evidence anchors: [073901_1_online.pdf p.2](../papers/073901_1_online.pdf#page=2)
- Potential observation: If the deformation is driven by spin waves, varying the line width $W$ will alter the magnitude of the spectral deformation signature in a manner consistent with waveguide mode confinement, while uniform precession signatures should remain invariant or scale differently.
- Potential observation: If heating were the primary driver, the signal would saturate or show a monotonic dependence on temperature/power density independent of the specific spin-wave mode structure.
- Disconfirming observation: The spectral deformation persists and scales identically in samples with line widths below the cutoff for the specific spin-wave mode, implying a non-propagating mechanism (e.g., uniform precession or heating).
- Disconfirming observation: The signal magnitude correlates linearly with measured temperature rise rather than microwave power input, indicating Joule heating as the primary driver.
- Disconfirming observation: The spectral deformation exhibits symmetry consistent with uniform cone-mode precession (e.g., no dependence on propagation direction or specific waveguide boundaries) despite varying line widths.
- Alternative mechanism: Uniform magnetization precession (cone mode) generating a symmetric $V_{ISHE}$ that mimics the observed scaling due to geometric calibration artifacts.
- Alternative mechanism: Joule heating of the Pt layer causing thermoelectric voltages or magneto-thermal effects that mimic spin-wave signatures.
- Alternative mechanism: Linear interference between counter-propagating spin waves creating standing wave patterns indistinguishable from single-wave signatures without spatial profiling.
- Needed control: Measure $V_{ISHE}$ at low microwave power where only linear response is expected to establish the baseline thermal/precession background and confirm signal disappearance below the spin-wave excitation threshold.
- Needed control: Perform measurements on a YIG/Pt system with a line width too narrow to support the specific spin-wave mode in question (below cutoff) to verify if the signal disappears or changes scaling behavior as predicted for wave-based mechanisms.
- Needed control: Monitor sample temperature explicitly during high-power experiments to decouple thermoelectric contributions from pure spin-Hall effects.
- Feasibility, novelty and apparatus availability: unverified; human assessment required.

### In a YIG-based physical reservoir computing architecture, the specific geometry of microstrip line transducers and the feedback attenuation level will determine whether the system exhibits sufficient fading memory to solve non-linear temporal tasks.

- Candidate: `hyp-9e2fce0e693ff4c9`; review status: `needs_revision`
- Evidence anchors: [1-s2.0-B9780123742933000031-main.pdf p.14](../papers/1-s2.0-B9780123742933000031-main.pdf#page=14)
- Potential observation: Increasing attenuation should reduce nonlinearity and degrade performance on tasks requiring long-term memory.
- Potential observation: Optimizing transducer spacing should maximize the accessible dynamical states for classification tasks.
- Disconfirming observation: The system fails to show any fading memory regardless of attenuation settings or transducer geometry.
- Disconfirming observation: Spin waves decay too rapidly to support the required feedback loop timescales.
- Alternative mechanism: The lack of performance may be due to insufficient nonlinearity in the YIG material rather than suboptimal transducer configuration.
- Alternative mechanism: External noise sources may dominate the signal, masking the effects of the feedback loop design.
- Needed control: Maintain constant bias fields and temperature across all trials.
- Needed control: Use a fixed electronic readout layer while varying only the physical reservoir parameters.
- Feasibility, novelty and apparatus availability: unverified; human assessment required.
<!-- research-workflow:generated:end -->
