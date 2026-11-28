# Literature survey

<!-- paper-survey:3de5ac96656dd0b7:start -->
## breitbach-2026-neuron-v3.pdf
<!-- paper-survey:metadata v=4 sha256=6db2e8faf812437e91086943ef0607eac7bf5c453cb3eea6a3d99e5622dc751f context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** An all-magnonic neuron with tunable fading memory [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** Not verified
- **Volume:** Not verified
- **Pages / article:** Not verified
- **DOI:** Not verified
- **Publication status:** unknown

### Summary

- **Objective:** To experimentally demonstrate an all-magnonic neuron capable of reacting to magnon inputs with thresholded, amplified firing and subsequent self-reset. [PDF p. 1]
- **Objective:** To enable all-magnonic operation and cascading through the demonstrated device functionality. [PDF p. 1]
- **Methods:** The device utilizes micro-antenna excitation on an ultra-low damping garnet with perpendicular magnetic anisotropy (PMA). [PDF p. 1]
- **Methods:** The approach exploits the positive magnon frequency shift to realize nonlinear activation. [PDF p. 1]
- **Methods:** Two RF-pulses with specific durations and frequencies are applied to the input port and the neuron respectively. [PDF p. 4]
- **Methods:** An objective lens with a numerical aperture (NA) of 0.85 is used to achieve a spot size of approximately 300 nm on the sample. [PDF p. 9]
- **Methods:** The sample is mounted between the poles of an electromagnet to apply a homogeneous external magnetic field. [PDF p. 9]
- **Findings:** Brillouin light scattering spectroscopy reveals a transient neuron response with tunable fading memory. [PDF p. 1]
- **Findings:** A 25% change in pump power results in a 3-order-of-magnitude tuning in memory time. [PDF p. 1]
- **Findings:** The demonstrated tunable fading memory enables the temporal integration of up to 50 magnon pulses. [PDF p. 1]
- **Findings:** The frequency f1 was optimized to achieve high pulse quality characterized by low pulse dispersion and high group velocity. [PDF p. 4]
- **Findings:** The effective laser power on the sample is measured to be 3 mW. [PDF p. 9]

### Complete page-level evidence

- **c001, PDF p. 1, result:** The study experimentally demonstrates an all-magnonic neuron that reacts to magnon inputs with thresholded, amplified magnon firing and subsequent self-reset, enabling all-magnonic operation and cascading. — **Verbatim:** “Here, we experimentally demonstrate an all-magnonic neuron that reacts to magnon inputs with thresholded, ampliﬁed magnon ﬁring and subsequent self-reset, enabling all-magnonic operation and cascading.”
- **c002, PDF p. 1, method:** The device utilizes micro-antenna excitation on an ultra-low damping garnet with perpendicular magnetic anisotropy (PMA), exploiting the positive magnon frequency shift to realize nonlinear activation. — **Verbatim:** “Our approach is based on micro-antenna excitation on an ultra-low damping garnet with perpendicular magnetic anisotropy (PMA), where we exploit the positive magnon frequency shift to realize nonlinear activation.”
- **c003, PDF p. 1, result:** Brillouin light scattering spectroscopy reveals a transient neuron response with tunable fading memory, where a 25% change in pump power results in a 3-order-of-magnitude tuning in memory time. — **Verbatim:** “Using Brillouin light scattering spectroscopy, we uncover a transient neuron response with tunable fading memory: A 25% change in pump power results in a 3-order-of-magnitude tuning in memory time,”
- **c004, PDF p. 1, result:** The demonstrated tunable fading memory enables the temporal integration of up to 50 magnon pulses. — **Verbatim:** “which we harness, demonstrating temporal integration of up to 50 magnon pulses.”
- **c005, PDF p. 4, method:** The experimental setup utilizes two RF-pulses with specific durations and frequencies applied to the input port and the neuron respectively. — **Verbatim:** “Two RF-pulses of duration ∆τ1 = 15 ns and ∆τN = 1 µs and frequency f1 = 2.2 GHz and fN = 1.69 GHz are generated and applied to input 1 and to the neuron, respectively.”
- **c006, PDF p. 4, result:** The frequency f1 was optimized to achieve high pulse quality characterized by low pulse dispersion and high group velocity. — **Verbatim:** “Note that f1 was optimized for high pulse quality (low pulse dispersion, high vG), but triggering with other frequencies is generally possible if enough positive nonlinear frequency shift can be induced, see also Fig. 5.”
- **c007, PDF p. 9, method:** The experimental setup utilizes an objective lens with a numerical aperture (NA) of 0.85 to achieve a spot size of approximately 300 nm on the sample. — **Verbatim:** “itsa magniﬁcation, compensating microscope objec- of 100× own amplitude cross-shift by the magnon mode ck, andtive (NA = 0.85), resulting in a spot size of approximately 300 nm.”
- **c008, PDF p. 9, method:** The sample is mounted between the poles of an electromagnet to apply a homogeneous external magnetic field. — **Verbatim:** “The sample is mounted between the poles of an electro- magnet to apply a homogeneous external magnetic field.”
- **c009, PDF p. 9, result:** The effective laser power on the sample is measured to be 3 mW. — **Verbatim:** “The eﬀective laser power on the sample is 3 mW.”

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper directly addresses Project Goal A (Physical Reservoir Computing) by demonstrating a device with tunable fading memory and temporal integration capabilities. It also partially addresses Goal B (Trainable networks) by showing how physical parameters (pump power, frequency) can be adjusted to alter network dynamics, though the primary focus is on an 'all-magnonic neuron' rather than a fully trainable weight-adjustment architecture. The evidence covers specific implementation details like excitation methods, materials, and readout techniques requested in the project scope.
- **Potential connection (inference):** Implement a Physical Reservoir Computing (PRC) architecture using the demonstrated all-magnonic neuron to perform temporal integration of input sequences (up to 50 pulses) via tunable fading memory. [PDF p. 1]
- **Potential connection (inference):** Design a YIG-based dynamical system utilizing micro-antenna excitation on ultra-low damping garnet with perpendicular magnetic anisotropy (PMA) to achieve nonlinear activation through positive magnon frequency shifts. [PDF p. 1]
- **Potential connection (inference):** Benchmark the device's computational function by characterizing transient responses using Brillouin light scattering spectroscopy to verify memory time tuning relative to pump power changes. [PDF p. 1, PDF p. 9]
- **Potential connection (inference):** Optimize input pulse parameters (frequency and duration) to achieve high group velocity and low dispersion for efficient signal propagation in the YIG waveguide. [PDF p. 4]

<!-- paper-survey:3de5ac96656dd0b7:end -->

<!-- paper-survey:c57873e91b159669:start -->
## 022405_1_online.pdf
<!-- paper-survey:metadata v=4 sha256=b1e4db312c102fadf1aeb28c12ff45dfe63a61115bda706ec73b325624312edc context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Magnon-based logic in a multi-terminal YIG/Pt nanostructure [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Appl. Phys. Lett. [PDF p. 1]
- **Year:** 2016 [PDF p. 1]
- **Volume:** 109 [PDF p. 1]
- **Pages / article:** 022405 [PDF p. 1]
- **DOI:** 10.1063/1.4958893 [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** The study investigates a proof-of-principle logic device utilizing a ferrimagnetic insulator Yttrium Iron Garnet (YIG) with Platinum (Pt) strips serving as injectors and detectors for non-equilibrium magnons. [PDF p. 2]
- **Methods:** The researchers experimentally observed the incoherent superposition of magnons generated by different injectors within the device structure. [PDF p. 2]
- **Methods:** The non-local voltage detected at the central detector strip scales linearly with the charge current applied to either of the two outer injector strips, confirming that the injection efficiency is comparable for both. [PDF p. 3]
- **Findings:** The observed phenomenon enables the implementation of a fully functional majority gate capable of performing multiple logic operations, specifically AND and OR, within the same device. [PDF p. 2]
- **Findings:** Linear fits to the data for individual strip biasing yield a proportionality constant a1 of approximately 3.77 x 10^-7 V/A m^2. [PDF p. 3]
- **Open questions:** The proposed magnonic device demonstrates promising characteristics for applications, including clocking frequencies on the order of several GHz and straightforward down-scaling capabilities. [PDF p. 2]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper directly addresses the project's primary objective of designing YIG-based spin-wave architectures by demonstrating a proof-of-principle logic device using YIG and Pt strips (c001). It provides experimental evidence for incoherent superposition of magnons from different injectors (c002) and confirms comparable injection efficiencies via linear scaling of non-local voltage (c005). Crucially, it validates the feasibility of implementing logic operations like AND and OR within a single device structure (c003), which aligns with the goal of determining practical computational functions. The reported GHz clocking frequencies (c004) also support the investigation of time scales required for such architectures.
- **Potential connection (inference):** Utilize the demonstrated incoherent superposition of magnons from multiple injectors to implement a physical reservoir computing node where internal physics performs logic operations before readout. [PDF p. 2]
- **Potential connection (inference):** Adopt the Pt/YIG/Pt strip geometry as a baseline architecture for designing trainable spin-wave neural networks, leveraging the confirmed comparable injection efficiency between outer injector strips to ensure balanced input encoding. [PDF p. 2, PDF p. 3]
- **Potential connection (inference):** Benchmark the device's non-local voltage response against electronic baselines using the established linear proportionality constant (approx. 3.77 x 10^-7 V/A m^2) to quantify readout bandwidth and efficiency. [PDF p. 3]

<!-- paper-survey:c57873e91b159669:end -->

<!-- paper-survey:c934d9b8f3e18a9d:start -->
## 044902_1_online.pdf
<!-- paper-survey:metadata v=4 sha256=460fbe2bccea6de53bdaedf22bd5001bb78a88ff03f3aa1d31c0a477286b7c51 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Enhancing computational performance of a spin-wave reservoir computer with input synchronization [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** 2021 [PDF p. 2]
- **Volume:** 129 [PDF p. 2]
- **Pages / article:** 044902 [PDF p. 2]
- **DOI:** 10.1063/5.0033292 [PDF p. 2]
- **Publication status:** unknown

### Summary

- **Findings:** The short-term memory (STM) and parity-check (PC) capacities of the system reach maximum values of 4.68 and 1.74, respectively. [PDF p. 2]
- **Limitations:** Scaling down the device reduces antenna separation, which significantly lowers the delay time. [PDF p. 6]
- **Limitations:** Using thinner YIG films to lower the group velocity can offset the issue of reduced delay time caused by scaling down. [PDF p. 6]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper directly addresses Project Goal A (Physical Reservoir Computing) by providing quantitative benchmarks for Short-Term Memory (STM) and Parity-Check (PC) capacities. It also addresses Goal B's design constraints regarding device scaling, delay times, and material parameters (film thickness) to optimize performance.
- **Potential connection (inference):** Utilize the reported maximum STM capacity of 4.68 as a baseline benchmark for evaluating the memory depth of new YIG-based PRC architectures designed in this project. [PDF p. 2]
- **Potential connection (inference):** Apply the finding that thinner YIG films lower group velocity to counteract the reduction in delay time caused by scaling down antenna separation, thereby maintaining or extending the fading memory window required for reservoir computing tasks. [PDF p. 6]

<!-- paper-survey:c934d9b8f3e18a9d:end -->

<!-- paper-survey:baf8ad6aa5292e4f:start -->
## 073901_1_online.pdf
<!-- paper-survey:metadata v=4 sha256=467ebb52ddd53129810cb5338ec891d3f43f3e4eb60b41f68e167fdf491e3124 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Spectral shape deformation in inverse spin Hall voltage in Y3Fe5O12|Pt bilayers at high microwave power levels [PDF p. 1]
- **Authors:** Not verified
- **Journal:** J. Appl. Phys. [PDF p. 1]
- **Year:** 2015 [PDF p. 1]
- **Volume:** 117 [PDF p. 1]
- **Pages / article:** 073901 [PDF p. 1]
- **DOI:** 10.1063/1.4908211 [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** To investigate the spectral deformation of microwave absorption and inverse spin Hall voltage signals in YIGjPt bilayers as a function of microwave power. [PDF p. 2]
- **Methods:** Measurements were performed on YIGjPt bilayers within a 9.45-GHz TE011 cavity, varying microwave power from 0.15 to 200 mW. [PDF p. 2]
- **Methods:** Control measurements were conducted on thin-film YIGjPt systems with varying line widths. [PDF p. 2]
- **Methods:** YIG samples were coated with a 14-nm-thick platinum film via rf sputtering to enhance spin-orbit coupling effects. [PDF p. 3]
- **Findings:** As microwave power increases, the resonance field shifts to higher values and the initially Lorentzian spectra become asymmetric. [PDF p. 2]
- **Findings:** The effective saturation magnetization of the YIG films was measured as 103 ± 5 kA/m, and the damping constant was (7.0 ± 1.0) × 10⁻⁴. [PDF p. 3]
- **Findings:** Coating YIG samples with a 14-nm-thick platinum film increased the line width to (0.52 ± 0.02) mT due to enhanced spin-orbit coupling effects. [PDF p. 3]
- **Findings:** Control measurements indicate that spin-wave excitations play a significant role in the spectral deformation observed at high microwave power levels. [PDF p. 2]
- **Limitations:** The observed spectral deformation cannot be adequately explained by the opening of the magnetization precession cone or by heating of the YIG material. [PDF p. 2]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper provides direct experimental evidence regarding YIG/Pt bilayers, specifically addressing the spectral deformation and line-width broadening caused by spin-wave excitations at high microwave power (c003). This directly informs Project Goal A (Physical Reservoir Computing) by validating the nonlinearity and accessible dynamical states in driven YIG systems. It also addresses Goal B by characterizing the Pt/YIG/Pt interface efficiency and damping effects (c005, c004), which are critical for designing physically implementable internal weights or readout mechanisms.
- **Potential connection (inference):** Utilize the observed spectral deformation and asymmetry in YIGjPt bilayers as a mechanism to establish nonlinearity and fading memory required for Physical Reservoir Computing (PRC) architectures, distinguishing it from simple heating effects (c001, c002). [PDF p. 2]
- **Potential connection (inference):** Incorporate the measured damping constant and saturation magnetization of YIG films into simulation models to predict propagation delay and attenuation for single-input delay lines before scaling to complex networks (c004). [PDF p. 3]
- **Potential connection (inference):** Design Pt/YIG/Pt input-output transducers using the verified 14-nm Pt thickness, accounting for the specific line-width broadening caused by spin-orbit coupling at the interface to optimize readout bandwidth (c005). [PDF p. 3]
- **Potential connection (inference):** Leverage control measurements on varying line widths to tune device geometry for maximizing spin-wave interference effects in trainable neural network architectures (c003). [PDF p. 2]

<!-- paper-survey:baf8ad6aa5292e4f:end -->

<!-- paper-survey:6916af2bd0e16c1c:start -->
## 082405_1_online.pdf
<!-- paper-survey:metadata v=4 sha256=962b6089c712a025a199f66ea0bb4405702843cca0b5537cea1a6f4089163cf9 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Direct detection of magnon spin transport by the inverse spin Hall effect [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Appl. Phys. Lett. [PDF p. 1]
- **Year:** 2012 [PDF p. 1]
- **Volume:** 100 [PDF p. 1]
- **Pages / article:** 082405 [PDF p. 1]
- **DOI:** 10.1063/1.3689787 [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** To demonstrate the conversion of traveling magnons into an electron carried spin current. [PDF p. 2]
- **Methods:** A time-resolved experiment using a spatially separated inductive spin-wave source and an inverse spin Hall effect (ISHE) detector was conducted. [PDF p. 2]
- **Methods:** A spin-wave packet was excited in a yttrium-iron garnet waveguide by a microwave signal. [PDF p. 2]
- **Methods:** Detection was performed 3 mm away using an attached platinum layer to measure a delayed ISHE voltage pulse. [PDF p. 2]
- **Findings:** A spin-wave packet excited in the waveguide was detected as a delayed ISHE voltage pulse at a distance of 3 mm. [PDF p. 2]
- **Findings:** The observed delay in the detection signal is attributed to the finite spin-wave group velocity. [PDF p. 2]
- **Findings:** The results serve as proof of magnon spin transport. [PDF p. 2]
- **Limitations:** While the experiment suggests that spin waves can be used for information transfer over macroscopic distances in spintronic devices, this is a suggestion based on the results rather than a demonstrated capability within the specific experimental setup described. [PDF p. 2]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper directly addresses Project Goal A (Physical Reservoir Computing) by validating the core mechanism of magnon spin transport and conversion to electrical signals via ISHE, which is essential for readout. It also supports Goal B by demonstrating a specific Pt/YIG/Pt architecture mentioned in the project scope as a candidate.
- **Potential connection (inference):** Utilize the demonstrated Pt/YIG/Pt structure as a baseline input-output transducer module for simulating spin-wave delay lines and reservoir computing nodes, validating the conversion efficiency of magnons to electron spin currents. [PDF p. 2]
- **Potential connection (inference):** Incorporate the measured finite spin-wave group velocity (delay) into simulation models to accurately predict signal propagation times and memory depth in YIG-based architectures. [PDF p. 2]
- **Potential connection (inference):** Use the 3 mm macroscopic transfer distance as a benchmark parameter when evaluating fabrication tolerances and noise thresholds for long-range spin-wave interconnects in the proposed networks. [PDF p. 2]

<!-- paper-survey:6916af2bd0e16c1c:end -->

<!-- paper-survey:948e31298055046c:start -->
## 1-s2.0-0022369757900100-main.pdf
<!-- paper-survey:metadata v=4 sha256=a2fe85ece8eb49378d4a8871eff01ea5a30fc59bf990ed381fb572a484cf63ed context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** THE THEORY OF FERROMAGNETIC RESONANCE AT HIGH SIGNAL POWERS [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** Not verified
- **Volume:** Not verified
- **Pages / article:** Not verified
- **DOI:** Not verified
- **Publication status:** unknown

### Summary

- **Objective:** The paper develops a more complete theory of ferromagnetic resonance at high signal powers, focusing on the new state of the medium beyond the threshold. [PDF p. 1]
- **Objective:** The study aims to explain anomalous effects in microwave absorption at high signal powers, specifically resonance saturation and a secondary absorption peak. [PDF p. 1]
- **Methods:** The analysis restricts equation (22) to terms of first order in a00 to derive expressions for spin waves where 2w is close to w0, utilizing relations (16) and (23) to define the coefficients. [PDF p. 8]
- **Methods:** The theory predicts that susceptibility rises from unity at a critical power to a maximum and then declines steadily to zero as power increases indefinitely. [PDF p. 17]
- **Findings:** Anomalous effects in microwave absorption at high signal powers, specifically resonance saturation and a secondary absorption peak, are caused by instabilities of uniform precessional motion against spin-wave disturbances. [PDF p. 1]
- **Findings:** These disturbances grow exponentially when the signal level exceeds certain threshold values. [PDF p. 1]
- **Findings:** The relation between frequency omega_k and wave vector k is identified as the dispersion relation or spin-wave spectrum. [PDF p. 7]
- **Findings:** A threshold condition for instability in spin wave precession amplitude requires the product of magnetic field and wave number terms to exceed a specific function of frequency detunings. [PDF p. 8]
- **Findings:** Experimental measurements by Dr. H. E. D. Scovil on a manganese-ferrite sphere at X band showed good agreement with the theory, except on the high-power side of the maximum where unexplained instabilities added to the susceptibility. [PDF p. 17]
- **Limitations:** Progress beyond the formal solution is not currently possible due to unknown integrals over combinations of wave functions. [PDF p. 5]
- **Limitations:** The derived subsidiary absorption term wldt is noted to be of order 02/oM, which corresponds to values far beyond those normally attainable for the signal field unless specific conditions regarding frequency proximity are met. [PDF p. 8]
- **Limitations:** On the high-power side of the maximum, unexplained instabilities added to the susceptibility, causing a deviation from theoretical predictions. [PDF p. 17]
- **Open questions:** The nature of further unexplained instabilities observed on the high-power side of the maximum susceptibility remains unclear. [PDF p. 17]

### Relevance to the project

- **Assessment:** medium
- **Reason:** Batch 1: The paper provides foundational theoretical evidence regarding spin-wave instability thresholds and high-power ferromagnetic resonance (claims c001, c005, c008). This is relevant to Project Goal A (Physical Reservoir Computing) for understanding the 'new state of the medium beyond the threshold' where fading memory might emerge or degrade. However, the paper lacks specific data on YIG materials, Pt/YIG/Pt transducers, or simulation benchmarks required for the project's primary objective.
- **Potential connection (inference):** Use the derived instability threshold condition (claim c005) to define the operational power limits for YIG delay lines before spin-wave disturbances grow exponentially and disrupt information processing. [PDF p. 1, PDF p. 8]
- **Potential connection (inference):** Leverage the theoretical prediction of susceptibility saturation and decline (claim c008) to model nonlinearity in driven YIG systems, distinguishing between linear propagation regimes and high-power nonlinear states. [PDF p. 1, PDF p. 17]
- **Potential connection (inference):** Apply the dispersion relation identified in the study (claim c004) as a baseline for simulating spin-wave propagation characteristics in YIG waveguides within the project's numerical models. [PDF p. 7]

<!-- paper-survey:948e31298055046c:end -->

<!-- paper-survey:f31c5d1f8f9705da:start -->
## 1-s2.0-B9780123742933000031-main.pdf
<!-- paper-survey:metadata v=4 sha256=c42161e0352c5b734dd51f64020adc638d6ed1b6f33f24d2c81b3948bfb9e4bb context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Nonlinear Spin Waves in Magnetic Film Feedback Rings [PDF p. 1]
- **Authors:** Not verified
- **Journal:** SOLID STATE PHYSICS [PDF p. 1]
- **Year:** 2011 [PDF p. 1]
- **Volume:** 62 [PDF p. 1]
- **Pages / article:** Not verified
- **DOI:** Not verified
- **Publication status:** unknown

### Summary

- **Objective:** The chapter reviews recent advances in nonlinear spin waves within YIG film strip-based active feedback rings. [PDF p. 2]
- **Objective:** The text identifies YIG as the preferred material for studying nonlinear spin-wave excitations due to its exceptionally low spin-wave decay rate compared to other available magnetic materials. [PDF p. 2]
- **Objective:** The study investigates nonlinear spin waves, specifically categorizing them by dispersion and nonlinearity coefficients to determine their ability to support solitons or exhibit attractive/repulsive interactions. [PDF p. 10, PDF p. 11]
- **Objective:** The research utilizes Yttrium iron garnet (YIG) thin films as the substrate for feedback ring systems to study spin wave propagation and resonance. [PDF p. 11, PDF p. 13]
- **Objective:** The paper investigates the transmission profile, mode excitation, and pulse formation in a YIG film feedback ring, specifically analyzing the transition from uniform frequency combs to soliton states. [PDF p. 18, PDF p. 19]
- **Objective:** The study aims to classify different types of solitons (bright, dark/black, gray) based on the Nonlinear Schroedinger equation and their dependence on parameters like amplitude and phase jump. [PDF p. 20, PDF p. 21, PDF p. 22, PDF p. 23]
- **Objective:** The study investigates self-generated soliton pulses, three-wave interactions in backward volume spin waves, and the conditions under which Modulational Instability (MI) occurs. [PDF p. 24, PDF p. 26, PDF p. 31, PDF p. 33]
- **Objective:** The paper aims to determine the correlation dimension of chaotic signals generated in YIG film feedback rings and investigate how this dimension can be tuned by changing the ring gain parameter. [PDF p. 39, PDF p. 40]
- **Objective:** The study seeks to demonstrate that chaotic excitation can occur through modulation instability (MI) in systems with repulsive nonlinearity, a phenomenon previously unobserved for such nonlinearity types. [PDF p. 46]
- **Objective:** To investigate the complexity of chaotic spin waves in YIG film feedback rings and demonstrate that this complexity can be tuned by adjusting the ring gain G, which is critical for radar applications. [PDF p. 46]
- **Methods:** Spin waves in magnetic thin films are analyzed using Maxwell equations and the magnetic torque equation with appropriate electromagnetic boundary conditions under the magnetostatic approximation. [PDF p. 4]
- **Methods:** The chapter reviews the self-generation of envelope solitons and symmetry-breaking nonlinear modes starting with an introduction to the nonlinear Schro¨dinger equation. [PDF p. 3]
- **Methods:** Section IV describes the excitations of chaotic spin waves through different nonlinear processes as well as the tuning of the features of chaotic spin waves. [PDF p. 3]
- **Methods:** An approximate dispersion relation for the forward volume spin wave has been derived using Equation (2.1), which relates frequency omega to wavenumber k and film thickness d. [PDF p. 5]
- **Methods:** The experiments employ YIG thin film strips cut from single-crystal (111) wafers, magnetized to saturation by an external static magnetic field. [PDF p. 11, PDF p. 13]
- **Methods:** An active feedback ring system is constructed using microstrip transducers for excitation and detection, with the detection signal fed back to the excitation transducer via an adjustable attenuator and a microwave amplifier. [PDF p. 13, PDF p. 14]
- **Methods:** To minimize reflections from the film strip ends, the setup uses either a very long film strip (keeping transducers &gt;10 mm from ends) or shapes the film ends into a triangular form. [PDF p. 14]
- **Methods:** The microwave amplifier is selected to exhibit a linear response over a wide dynamic and frequency range to ensure nonlinear responses originate solely from spin waves. [PDF p. 14]
- **Methods:** The transmission profile was obtained by introducing an external microwave signal into the ring, sweeping its frequency, and measuring the strength of the ring signal. [PDF p. 16]
- **Methods:** Data analysis involves comparing observed pulse train periods with calculated ring round trip times defined as the sum of propagation time in the YIG film and electronic circuits. [PDF p. 19]
- **Methods:** Experiments utilized a transducer-YIG-transducer structure with a YIG film strip measuring 5.0 mm in thickness, 1.88 mm in width, and 60 mm in length, where the transducer separation was set to 5.0 mm. [PDF p. 34]
- **Methods:** Measurements included observing uniform trains of self-generated soliton pulses, analyzing spectral peak spacing, and using phase-sensitive detection for nonlinear mode analysis. [PDF p. 24, PDF p. 26, PDF p. 29]
- **Methods:** The study compared calculated dispersion curves with measured transmission and output power versus input power responses at different magnetic fields. [PDF p. 35]
- **Methods:** The correlation dimension was determined by calculating the correlation sum C for various probing distances r, plotting log(C) versus log(r), and determining the slope of this plot. [PDF p. 39]
- **Methods:** The experimental setup utilized a 5.0-mm-thick, 1.3-mm-wide, 22.2-mm-long YIG film strip with the magnetic field oriented in the plane of and perpendicular to the length direction of the strip. [PDF p. 40]
- **Methods:** The delay window tw used for calculating the embedding dimension m was determined using a correlation integral approach and was found to be approximately 2.5 ms. [PDF p. 43]
- **Methods:** A specific YIG strip geometry (6.8 mm thick, 2.2 mm wide, 46.0 mm long) and magnetic field strength (1200 Oe) were utilized to isolate surface spin wave interactions by excluding three-wave interactions between surface and backward volume spin waves. [PDF p. 46]
- **Methods:** The study analyzes power-frequency spectra and correlation dimension versus embedding dimension responses to characterize chaotic signals at different ring gains. [PDF p. 46, PDF p. 49]
- **Methods:** Specific measurements of mother and daughter comb spacing are performed as the ring gain is varied. [PDF p. 49]
- **Findings:** Active feedback in YIG film feedback rings compensates for energy dissipation and imposes a phase constraint on spin waves. [PDF p. 3]
- **Findings:** The text describes the analysis of spin wave propagation in long and narrow magnetic thin film strips, categorizing them into forward volume, backward volume, and surface spin waves under the magnetostatic approximation. [PDF p. 4]
- **Findings:** The dispersion diagrams illustrate the change of spin-wave frequency omega with wavenumber k, showing characteristic frequencies defined by gyromagnetic ratio g, net internal static magnetic field H, and saturation induction 4piMs. [PDF p. 4]
- **Findings:** In the configuration where the magnetic film strip is magnetized to saturation by a field H0 along the film normal, the system supports the propagation of a forward volume spin wave. [PDF p. 5]
- **Findings:** Surface spin waves are nonreciprocal, with propagation direction dependent on the sign of the wavenumber vector relative to the magnetization. [PDF p. 6]
- **Findings:** The surface spin wave exhibits a frequency that increases with wavenumber, which is characteristic of a forward volume spin wave but opposite to a backward volume spin wave. [PDF p. 7]
- **Findings:** The surface spin wave displays a negative dispersion coefficient (D&lt;0), contrasting with the positive dispersion of a backward volume spin wave, indicating that the sign of the dispersion coefficient can be changed by rotating the field in the film plane. [PDF p. 7]
- **Findings:** For a given field strength, the frequency of a surface spin wave is always higher than that of a backward volume spin wave, which facilitates three-wave nonlinear interactions between these modes at low fields. [PDF p. 7]
- **Findings:** The nonlinearity of a spin wave is defined as the change in its frequency with respect to its amplitude. [PDF p. 8]
- **Findings:** For forward volume spin waves near the resonance frequency, the nonlinearity coefficient N is proportional to the film saturation induction and independent of the external field. [PDF p. 9]
- **Findings:** Backward volume and surface spin waves exhibit a negative nonlinearity coefficient, corresponding to attractive nonlinearity capable of supporting bright solitons, which contrasts with forward volume spin waves. [PDF p. 10]
- **Findings:** The nonlinearity coefficient N for backward volume and surface spin waves depends on both the film saturation induction and the external field, a property distinct from that of forward volume spin waves. [PDF p. 10]
- **Findings:** Forward volume spin waves are characterized by a negative dispersion coefficient and a positive nonlinearity coefficient, resulting in attractive nonlinearity. [PDF p. 11]
- **Findings:** Backward volume spin waves have a positive dispersion coefficient and a negative nonlinearity coefficient, also resulting in attractive nonlinearity. [PDF p. 11]
- **Findings:** Surface spin waves exhibit a negative dispersion coefficient and a negative nonlinearity coefficient, leading to repulsive nonlinearity. [PDF p. 11]
- **Findings:** YIG has a cubic magneto-crystalline anisotropy with an easy axis along the (111) direction, characterized by first-order constant K1 of -6100 erg/cm3 and second-order constant K2 of 260 erg/cm3 at room temperature. [PDF p. 12]
- **Findings:** The ferromagnetic resonance linewidth in YIG crystals is approximately 0.2 Oe at 10 GHz, corresponding to an intrinsic damping constant alpha of about 3 x 10^-5. [PDF p. 12]
- **Findings:** Each unit cell of YIG has a net magnetic moment of 40mB because each Fe3+ ion possesses a magnetic moment of five Bohr magnetons. [PDF p. 12]
- **Findings:** The measured transmission profile for a YIG feedback ring exhibits multiple peaks corresponding to ring resonances and eigenmode frequencies, which match the calculated frequencies. [PDF p. 15]
- **Findings:** Due to dispersion, the eigenmode frequencies in the YIG strip are non-uniformly spaced, whereas the eigenmode wavenumbers are uniformly spaced. [PDF p. 15]
- **Findings:** At higher ring gain, more modes are excited in the frequency domain and the time-domain profile breaks into a train of narrow pulses. [PDF p. 18]
- **Findings:** At even higher ring gain, additional modes are excited corresponding to a narrowing of the time-domain pulses. [PDF p. 18]
- **Findings:** The observed frequency combs are uniform with the same spacing, proving that the majority of modes (except the first two) are not ring eigenmodes but are excited through four-wave interactions. [PDF p. 18]
- **Findings:** The period of the pulse trains corresponds to the ring round trip time, indicating that there is only a single spin-wave pulse circulating within the feedback ring. [PDF p. 19]
- **Findings:** At the highest ring gain levels, the generated pulses are identified as solitons. [PDF p. 19]
- **Findings:** Solitons with carrier waves are classified as envelope solitons and can be described using the nonlinear Schroedinger (NLS) equation. [PDF p. 20]
- **Findings:** For a nonlinear spin-wave packet, competition between dispersion and nonlinearity determines whether self-broadening or self-narrowing occurs, leading to bright or dark solitons depending on the sign of the product DN. [PDF p. 21]
- **Findings:** When m=1, the dip goes to zero and the phase undergoes a jump of pi, forming a black soliton. When m&lt;1, the dip has nonzero amplitude and the phase jump is less than pi, forming a gray soliton. [PDF p. 22]
- **Findings:** The spatial width of a bright soliton is inversely related to its peak amplitude; larger amplitude solitons are narrower. [PDF p. 23]
- **Findings:** A nearly black soliton (m=0.9999) exhibits a near-zero amplitude and a phase jump approaching pi at the dip center. [PDF p. 23]
- **Findings:** A gray soliton with m=0.8 displays a rounder dip than the black soliton and possesses a phase jump of approximately 1.85 radians. [PDF p. 23]
- **Findings:** Experimental data shows a uniform train of self-generated soliton pulses with a period of 94.3 ns, matching the estimated ring round trip time, indicating the continuous circulation of a single soliton. [PDF p. 24]
- **Findings:** The use of two-element transducers modifies the spin-wave passband and thereby controls the spectral properties of the system. [PDF p. 25]
- **Findings:** Bright solitons were measured using conventional single-element transducers, indicating that specific control mechanisms are not required for their self-generation. [PDF p. 26]
- **Findings:** The spectral peak spacing of 14.6 MHz corresponds to a repetition period of 68.5 ns, which matches the time-domain periods and indicates that the soliton train results from the continuous circulation of a single black soliton in the ring. [PDF p. 26]
- **Findings:** Three-wave interactions involve splitting (annihilation of a long-wavelength wave to form two short-wavelength waves with half the frequency) and confluence (annihilation of two short-wavelength waves to form a long-wavelength wave with twice the frequency). [PDF p. 31]
- **Findings:** The interplay between splitting and confluence processes results in a broad spectrum centered on the frequency of the initial mode. [PDF p. 31]
- **Findings:** In terms of quantum mechanics, the described three-wave interactions correspond to three-magnon scattering, where specified conditions describe energy and momentum conservations. [PDF p. 31]
- **Findings:** For waves with repulsive nonlinearity, the standard Nonlinear Schrödinger (NLS) equation analysis excludes the possibility of Modulational Instability (MI), whereas higher-order NLS (HONLS) equations do predict this effect. [PDF p. 33]
- **Findings:** At a magnetic field of 753 Oe, the Pout–Pin responses for different frequencies are observed to be linear. [PDF p. 35]
- **Findings:** At a magnetic field of 300 Oe, the system exhibits clear saturation responses in transmission versus input power (Pin). [PDF p. 36]
- **Findings:** The experiments demonstrated that the dimension of a chaotic signal can be tuned simply by changing the ring gain parameter. [PDF p. 40]
- **Findings:** Chaotic excitation in YIG film feedback rings was achieved through three-wave interactions between surface and backward volume spin waves, a mechanism illustrated in Figure IV.1b. [PDF p. 40]
- **Findings:** As ring gain was increased, the system exhibited a transition from uniform frequency combs to period-doubling (frequency-halving) and finally to chaotic spectra characterized by mode washout. [PDF p. 42]
- **Findings:** At a gain level of 1.63 dB, a new ring eigenmode appeared approximately 30 MHz lower than the first eigenmode, which subsequently enhanced and eventually led to mode washout as gain increased. [PDF p. 42]
- **Findings:** By changing the gain G, the correlation dimension can be tuned over a wide range from 2 to 8, revealing two distinct regimes separated at G=1.7 dB. [PDF p. 43]
- **Findings:** The first regime (G=1.1–1.7 dB) corresponds to a situation where only one ring eigenmode was excited, while the second regime (G=1.7–2.5 dB) corresponds to a situation involving multiple modes. [PDF p. 43]
- **Findings:** The correlation dimension of chaotic signals excited in a YIG film feedback ring increases roughly linearly with ring gain G in both the one-eigenmode and two-eigenmode regimes, but the rate of increase is greater in the second regime. [PDF p. 44]
- **Findings:** When transitioning from the one-eigenmode regime to the two-eigenmode regime, there is a sharp jump in correlation dimension of approximately one unit. [PDF p. 44]
- **Findings:** Analysis of ACF data reveals two distinct regimes corresponding to one-eigenmode and two-eigenmode situations, consistent with observations from correlation dimension data. [PDF p. 44]
- **Findings:** As ring gain increases, fast oscillations appear on the main peak of the autocorrelation function (ACF) profiles for chaotic signals, and these oscillations are also present on the side peaks. [PDF p. 45]
- **Findings:** With an increase in ring gain (G), the main peak of the autocorrelation function becomes narrower. [PDF p. 45]
- **Findings:** Increasing the ring gain G from 0 to 11 dB transitions the system from a continuous wave response through periodic modulation and slight chaos to strong chaotic behavior where initial periodic modulation disappears completely. [PDF p. 46]
- **Findings:** Increasing the ring gain G to 6.5 dB causes more daughter modes to develop, and the entire spectrum appears slightly chaotic. [PDF p. 48]
- **Findings:** At a gain of 6.9 dB, a frequency-halving (or period-doubling) response is observed in the power-frequency spectra. [PDF p. 48]
- **Findings:** When the gain is increased to 11 dB, all spectral peaks broaden and wash out into a broad chaotic spectrum. [PDF p. 48]
- **Findings:** The broad chaotic spectrum observed at high gain corresponds to the chaotic waveform shown in Figures IV.9d and e. [PDF p. 48]
- **Findings:** Increasing the ring gain leads to an increase in the correlation dimension of the chaotic signal, with a dimension of approximately 3.5 at 6.9 dB and 7.9 at 11 dB. [PDF p. 49]
- **Findings:** As the ring gain increases from 6.0 to 6.5 dB, the mother comb spacing increases from about 72.53 to about 72.73 MHz, while the daughter comb spacing increases from about 5.12 to about 5.27 MHz. [PDF p. 49]
- **Limitations:** For high-power spin waves, the saturation magnetization Ms must be replaced with Mz in dispersion equations to account for nonlinearity. [PDF p. 8]
- **Limitations:** In the case of a backward volume spin wave, the precession is not circular but elliptical. [PDF p. 9]
- **Limitations:** The derivation of the expression for Mz requires the assumption that Mz is static over many precession cycles. [PDF p. 10]
- **Limitations:** To ensure nonlinear responses originate solely from spin waves rather than electronic artifacts, strict linearity requirements are imposed on the microwave amplifier. [PDF p. 14]
- **Limitations:** Calculations regarding frequency shifts ignore phase shifts from electronic circuits and the anisotropy field in the YIG film. [PDF p. 16]
- **Limitations:** The change in the slope of the dispersion curve with wavenumber is not noticeable within the relatively narrow wavenumber range shown, but becomes evident only when considering a wider wavenumber range. [PDF p. 15]
- **Limitations:** The preceding discussions regarding pulse trains and single pulses are specifically applicable only to situations where three-wave nonlinear interactions are prohibited. [PDF p. 19]
- **Limitations:** Curves c and d in Figure III.4 were measured with a slight difference in the frequency of the pumping microwave signal. [PDF p. 28]
- **Limitations:** Without phase-sensitive detection, the signals corresponding to the normal nonlinear mode, symmetry-breaking modes, and a baseline signal appear identical. [PDF p. 29]
- **Limitations:** The half-frequency modes generated during three-wave splitting possess very large wavenumbers, which prevents them from being detected by the standard detection transducer used in the experiment. [PDF p. 36]
- **Limitations:** While time-domain data demonstrated chaotic spin waves, the provided measurements did not offer direct information regarding the complexity of these chaotic signals. [PDF p. 42]
- **Limitations:** The first regime (G=1.1–1.7 dB) corresponds to a situation where only one ring eigenmode was excited, while the second regime (G=1.7–2.5 dB) corresponds to a situation involving multiple modes. [PDF p. 43]
- **Limitations:** While chaos and fractals are distinct concepts, fractal structures frequently appear within the phase space associated with chaotic systems. [PDF p. 49]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper directly addresses Project Goal A (Physical Reservoir Computing) by reviewing active feedback rings in YIG that compensate for dissipation and impose phase constraints (c003), which are essential for establishing fading memory. It supports Goal B (Trainable networks) by detailing physically implementable parameters like bias fields, geometry, and coupling via dispersion relations (c008, c011). The synthesis covers necessary methods (Maxwell/torque equations, c007) and material properties (YIG low decay rate, c001) required for the proposed architectures. Batch 2: The paper provides fundamental physical parameters (damping, anisotropy constants, nonlinearity coefficients) and experimental methodologies (feedback ring systems, microstrip transducers, reflection minimization) directly applicable to the project's goal of designing YIG-based spin-wave architectures. Specifically, it offers evidence for soliton support via attractive nonlinearity (c021-c026) and detailed setup configurations for active feedback loops (c032-c034), which are critical for evaluating Physical Reservoir Computing (Track A) and Trainable Networks (Track B). Batch 3: The paper provides direct evidence on YIG feedback ring dynamics, mode excitation via four-wave interactions, pulse formation, and soliton classification (bright/dark/gray/black). This aligns with Project Goal A (Physical Reservoir Computing) by establishing fading memory (round-trip time), accessible dynamical states (pulse trains/solitons), and nonlinearity mechanisms. It also supports Goal B by defining physically implementable internal weights via dispersion/nonlinearity balance (DN product) and soliton parameters (amplitude, phase jump). Batch 4: The paper provides fundamental evidence on self-generated solitons, three-wave interactions (splitting/confluence), and nonlinearity regimes in YIG films. This supports Project Goal A (Physical Reservoir Computing) by validating the existence of fading memory via circulating solitons (c059, c062) and nonlinear dynamics required for computation. It also informs Goal B regarding physical weight implementation through interference and coupling effects inherent to three-wave scattering (c066, c067). However, the paper focuses on backward volume waves in a specific ring geometry with fixed parameters rather than designing tunable architectures or comparing transducer types (Pt/YIG/Pt) as explicitly requested in the project goals. Batch 5: The paper provides direct experimental evidence on YIG film feedback rings, specifically addressing the 'Physical reservoir computing (PRC)' track by demonstrating tunable chaotic dynamics via gain control. It offers concrete data on correlation dimension tuning (c077, c084), regime transitions between single and multiple eigenmodes (c085, c087), and specific geometric parameters for isolating surface spin waves (c092). This evidence supports the project's goal of establishing fading memory and accessible dynamical states in driven YIG systems. Batch 6: The paper provides specific evidence on tuning chaotic spin-wave complexity in YIG feedback rings via gain adjustment (c094-c100). This supports Project Goal A (Physical Reservoir Computing) by demonstrating how to establish accessible dynamical states and nonlinearity. However, the paper focuses on fixed-gain chaotic regimes for radar applications rather than the 'trainable' internal weights or specific readout architectures (Pt/YIG/Pt) required for Goal B. The evidence confirms that gain tuning alters spectral properties and correlation dimensions, which is relevant for benchmarking PRC performance but does not address fabrication tolerances or electronic/software readout training protocols.
- **Potential connection (inference):** Utilize active feedback rings in YIG films to compensate for energy dissipation and impose phase constraints, enabling the establishment of fading memory required for reservoir computing tasks. [PDF p. 3]
- **Potential connection (inference):** Model spin-wave propagation using derived dispersion relations that relate frequency to wavenumber and film thickness to define target geometry and operating frequencies for delay lines. [PDF p. 4, PDF p. 5]
- **Potential connection (inference):** Select YIG as the substrate material due to its exceptionally low spin-wave decay rate compared to other magnetic materials, ensuring longer coherence times for information processing. [PDF p. 2]
- **Potential connection (inference):** Design networks utilizing forward volume or surface spin waves, leveraging their specific dispersion characteristics (e.g., negative dispersion coefficient for surface waves) and nonreciprocal properties for routing and interference. [PDF p. 6, PDF p. 7]
- **Potential connection (inference):** Implement nonlinear interactions by tuning external fields to facilitate three-wave mixing between surface and backward volume modes, utilizing the frequency hierarchy established at low fields. [PDF p. 7]
- **Potential connection (inference):** Utilize the identified attractive nonlinearity coefficients for backward volume spin waves to design soliton-based delay lines or logic gates within the YIG substrate, leveraging the specific dependence of these coefficients on external fields as a tuning mechanism for internal weights. [PDF p. 10, PDF p. 11]
- **Potential connection (inference):** Implement the active feedback ring architecture described in the paper to create a driven YIG dynamical system capable of sustaining oscillations, serving as the core physical substrate for Physical Reservoir Computing (PRC) tasks. [PDF p. 13, PDF p. 14]
- **Potential connection (inference):** Adopt the microstrip transducer placement and film end-shaping techniques to minimize reflections and ensure clean signal propagation, establishing a reliable baseline for measuring fading memory and attenuation in single delay lines. [PDF p. 11, PDF p. 14]
- **Potential connection (inference):** Use the measured intrinsic damping constant (alpha ~ 3e-5) and linewidth data to benchmark thermal effects and noise floors against electronic baselines for the proposed architectures. [PDF p. 12]
- **Potential connection (inference):** Model a single YIG spin-wave delay line with one input and two observation channels using the ring feedback geometry to establish propagation delay, attenuation, and memory depth defined by the round-trip time. [PDF p. 19]
- **Potential connection (inference):** Design a Physical Reservoir Computing (PRC) architecture where the YIG ring gain controls mode excitation to transition from uniform frequency combs to soliton states, providing nonlinearity and fading memory for electronic readout training. [PDF p. 18, PDF p. 19]
- **Potential connection (inference):** Implement trainable internal weights by adjusting the dispersion (D) and nonlinearity (N) product sign to select between self-broadening (dark solitons) or self-narrowing (bright solitons), effectively setting network parameters. [PDF p. 21]
- **Potential connection (inference):** Utilize four-wave interactions in the YIG film to generate uniform frequency combs for multi-channel input encoding, distinguishing these from ring eigenmodes. [PDF p. 18]
- **Potential connection (inference):** Classify and utilize specific soliton types (bright, dark/black, gray) based on amplitude and phase jump parameters to create distinct computational states or logic levels within the network. [PDF p. 20, PDF p. 22, PDF p. 23]
- **Potential connection (inference):** Validate simulation models by comparing observed pulse train periods against calculated ring round-trip times (YIG propagation + electronic circuit delay) to verify memory and timing accuracy. [PDF p. 16, PDF p. 19]
- **Potential connection (inference):** Utilize the continuous circulation of a single soliton to establish fading memory for Physical Reservoir Computing tasks, leveraging the observed 94.3 ns period matching ring round-trip time. [PDF p. 24, PDF p. 26]
- **Potential connection (inference):** Design nonlinear processing units based on three-wave splitting and confluence to generate broad spectra for complex signal manipulation in spin-wave networks. [PDF p. 31]
- **Potential connection (inference):** Investigate higher-order Nonlinear Schrödinger (HONLS) equations to model Modulational Instability (MI) effects predicted for repulsive nonlinearity regimes in YIG devices. [PDF p. 33]
- **Potential connection (inference):** Utilize the identified gain threshold (G=1.7 dB) as a design parameter to transition the system from a single-eigenmode regime to a multi-mode regime, thereby increasing the correlation dimension and expanding the accessible state space for reservoir computing tasks. [PDF p. 43]
- **Potential connection (inference):** Implement the specific YIG strip geometry (6.8 mm thick, 2.2 mm wide) and magnetic field strength (1200 Oe) to isolate surface spin wave interactions, ensuring the system operates in a regime suitable for studying repulsive nonlinearity and modulation instability. [PDF p. 46]
- **Potential connection (inference):** Design the readout electronics to capture fast oscillations appearing on the autocorrelation function peaks as ring gain increases, leveraging these features to distinguish between different chaotic regimes during operation. [PDF p. 45]
- **Potential connection (inference):** Utilize the demonstrated tunability of chaotic spin waves in YIG feedback rings by adjusting ring gain G to establish distinct dynamical states (e.g., period-doubling at 6.9 dB, broad chaos at 11 dB) for Physical Reservoir Computing tasks. [PDF p. 46, PDF p. 48]
- **Potential connection (inference):** Measure the correlation dimension of chaotic signals as a function of ring gain to quantify the complexity and fading memory capacity of the YIG dynamical system. [PDF p. 49]
- **Potential connection (inference):** Analyze the evolution of mother and daughter comb spacings with varying gain to characterize spectral broadening and mode development in the spin-wave reservoir. [PDF p. 49]

<!-- paper-survey:f31c5d1f8f9705da:end -->

<!-- paper-survey:f23702599e041057:start -->
## 1-s2.0-S0304885323013355-main.pdf
<!-- paper-survey:metadata v=4 sha256=e3f6b6f143d06e2bda3e93de422940502b75416e87f89876b4fffc38843b9662 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Influence of the operating regime of the magnonic active ring oscillator on the performance of the magnonic reservoir computer based on it [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Journal of Magnetism and Magnetic Materials [PDF p. 1]
- **Year:** 2024 [PDF p. 1]
- **Volume:** 591 [PDF p. 1]
- **Pages / article:** 171685 [PDF p. 1]
- **DOI:** 10.1016/j.jmmm.2023.171685 [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Findings:** The MRC in the presence of thermal fluctuations proved to be a complicated task. [PDF p. 2]

### Relevance to the project

- **Assessment:** low
- **Reason:** Batch 1: The provided evidence (c001) discusses the difficulty of 'MRC' (likely Magnetic Reservoir Computing or a similar metric) in the presence of thermal fluctuations. While the project goals explicitly investigate Physical Reservoir Computing (PRC) and require establishing fading memory and nonlinearity, the specific finding that MRC is a 'complicated task' under thermal noise does not directly validate or invalidate the proposed YIG architectures without knowing what MRC refers to in this context. The evidence lacks details on YIG-specific parameters, simulation benchmarks, or comparisons with electronic baselines required by the project's central design questions.

<!-- paper-survey:f23702599e041057:end -->

<!-- paper-survey:6617a96ae1dd2b4b:start -->
## 1-s2.0-S0893608019300784-main.pdf
<!-- paper-survey:metadata v=4 sha256=fa57d2a3c799bbb4f0dd879474092f343213a26baf36b6221a52747bfdf220b7 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Recent advances in physical reservoir computing: A review [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Neural Networks [PDF p. 1]
- **Year:** 2019 [PDF p. 1]
- **Volume:** 115 [PDF p. 1]
- **Pages / article:** 100 [PDF p. 1]
- **DOI:** Not verified
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** The review discusses current issues and perspectives related to physical reservoir computing to expand its practical applications and develop next-generation machine learning systems. [PDF p. 1]
- **Findings:** Reservoir Computing frameworks are categorized into two types: conventional RC where the reservoir is fixed and only readout weights are trained, and physical RC where the reservoir is realized using a physical system or device. [PDF p. 3]
- **Findings:** A reservoir utilizing node interaction from light scattering through a microscopic slide with a simple layer of white paint was proposed and applied to logical function operation, with signal input via a micro-mirror array. [PDF p. 12]
- **Limitations:** The review discusses current issues related to physical reservoir computing. [PDF p. 1]

### Relevance to the project

- **Assessment:** medium
- **Reason:** Batch 1: The paper provides foundational definitions for Physical Reservoir Computing (PRC) and contrasts it with conventional RC, which directly addresses Project Goal A. However, the paper lacks specific evidence regarding YIG materials, spin-wave dynamics, or magnonic architectures (Goal B), relying instead on optical scattering examples.
- **Potential connection (inference):** Use the PRC vs. conventional RC distinction to clarify that the proposed YIG project must distinguish between fixed-dynamics readout training and physically trainable internal weights (geometry/bias fields) as per Goal A and B. [PDF p. 3]
- **Potential connection (inference):** Apply the framework of defining 'physical systems or devices' as reservoirs to validate whether a YIG delay line qualifies as a physical RC unit before attempting complex network designs. [PDF p. 1, PDF p. 3]

<!-- paper-survey:6617a96ae1dd2b4b:end -->

<!-- paper-survey:a08e148cb001cfbb:start -->
## 172405_1_online.pdf
<!-- paper-survey:metadata v=4 sha256=c4f6edb194cc5449dfb6ad6f98a237b978f23935fea58a38009b7afb1d6c6c00 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Electrical manipulation of spin pumping signal through nonlocal thermal magnon transport [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** 2019 [PDF p. 2]
- **Volume:** 115 [PDF p. 2]
- **Pages / article:** 172405 [PDF p. 2]
- **DOI:** 10.1063/1.5111469 [PDF p. 2]
- **Publication status:** unknown

### Summary

- **Findings:** The spin-pumping voltage appears in both the first and second harmonic signals during nonlocal magnon transport measurements due to the influence of specific factors. [PDF p. 2]

### Relevance to the project

- **Assessment:** low
- **Reason:** Batch 1: The provided evidence (c001) describes a specific experimental artifact or phenomenon regarding spin-pumping voltage appearing in harmonic signals during nonlocal magnon transport. The project goals focus on designing architectures for Physical Reservoir Computing (PRC) and Trainable Spin-Wave Neural Networks, specifically investigating fading memory, trainable weights, and comparing excitation methods like Pt/YIG/Pt. While the evidence mentions Pt/YIG/Pt, it does so in the context of a measurement result rather than validating the architecture's computational capabilities or addressing the design questions regarding input encoding, state dynamics, or performance benchmarks required by the project.

<!-- paper-survey:a08e148cb001cfbb:end -->

<!-- paper-survey:49cad631f32683f1:start -->
## 242402_1_online.pdf
<!-- paper-survey:metadata v=4 sha256=09f3e35d965d01933a4cd58c52c8dc869daf02c69cf917668eb25e5aca2094a7 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Spin wave interference detection via inverse spin Hall effect [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Appl. Phys. Lett. [PDF p. 1]
- **Year:** 2021 [PDF p. 1]
- **Volume:** 118 [PDF p. 1]
- **Pages / article:** 242402 [PDF p. 1]
- **DOI:** 10.1063/5.0055402 [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Findings:** The study observed a maximum spin wave signal at a frequency of 4.972 GHz and a bias magnetic field of 1100 Oe, which aligns with the BVMSW dispersion relation. [PDF p. 3]

### Relevance to the project

- **Assessment:** medium
- **Reason:** Batch 1: The paper provides specific experimental validation (Claim c001) regarding YIG spin-wave resonance conditions (frequency and bias field). This supports Project Goal 3.2's requirement to define 'target geometry, field magnitude/direction' and verify parameters against dispersion relations before designing complex networks. However, the evidence is limited to a single point measurement of maximum signal without data on propagation delay, attenuation, or memory effects required for the Primary Objective (PRC) or the specific architecture comparisons (Pt/YIG/Pt).
- **Potential connection (inference):** Use the verified resonance parameters (4.972 GHz at 1100 Oe) as a baseline calibration point for simulating YIG delay lines and establishing the operating window for spin-wave devices. [PDF p. 3]

<!-- paper-survey:49cad631f32683f1:end -->

<!-- paper-survey:41fea41f522cc14c:start -->
## 2510.17653v2.pdf
<!-- paper-survey:metadata v=4 sha256=445a0539c95c7d75c7c75e308bb0c9b28bcc01ba167f3b7a5ac215c4417a98fb context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Metrics for spin-based computing [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** Not verified
- **Volume:** Not verified
- **Pages / article:** Not verified
- **DOI:** Not verified
- **Publication status:** preprint (arXiv marker)

### Summary

- **Objective:** The Technical Review aims to present key advances of spin-based computing schemes, focusing on incorporating magnetic and spintronic elements into neuromorphic architectures and benchmarking different approaches. [PDF p. 2]
- **Objective:** The paper investigates physical oscillator array Ising machines, spin-diodes, MTJ-based stochastic devices (p-bits), and skyrmion/STNO reservoirs to address combinatorial optimization problems and improve computational speed and power consumption. [PDF p. 6]
- **Objective:** The paper investigates high-order memory components in reservoirs, scalability of Spin Wave Ising Machines (SWIMs), and performance metrics like time-to-solution for various spin-based Ising machine architectures. [PDF p. 11, PDF p. 12, PDF p. 13]
- **Methods:** The system leverages high-speed dynamics by using a series of spintronic diodes to receive RF inputs and generate output DC voltage proportional to input power and frequencies, which then drives oscillators acting as neurons. [PDF p. 3]
- **Methods:** In time-multiplexed spin-wave Ising machines (SWIM), artificial Ising spin states are realized using phase binarized RF pulses that propagate along a YIG delay line, with coupling controlled either physically via additional delay lines or digitally using FPGA-based measurement and feedback blocks. [PDF p. 6]
- **Methods:** Micromagnetic simulations are used to estimate transient speeds of spin-diodes. [PDF p. 7]
- **Methods:** Active spin-diodes utilize injection locking mechanisms to achieve high sensitivity. [PDF p. 7]
- **Methods:** Devices are considered with a working frequency of 5 GHz and 1 ns transient times for synapses and neurons monolithically integrated with CMOS. [PDF p. 7]
- **Methods:** Double-free-layer MTJs are suggested as a technique to achieve bias-voltage independence while preserving stochastic behavior. [PDF p. 9]
- **Methods:** Synthetic antiferromagnetic structures are employed in the free layer of nanomagnets to improve resilience against external magnetic field perturbations. [PDF p. 9]
- **Methods:** Informational processing capacity (IPC) is used to characterize both linear and nonlinear reservoir memories simultaneously, distinct from MC which refers only to the linear component. [PDF p. 11]
- **Methods:** Dispersion-less propagation of spin-waves is achieved using dipole-exchange hybridization and combining different magnetization schemes. [PDF p. 15]
- **Methods:** SWIM time traces are used to measure time-to-saturation (τsat) and time-to-solution (τsolution) parameters for 4- and 8-spin MAX-CUT problem computations. [PDF p. 12]
- **Methods:** Digital implementations of s-MTJ systems are utilized to demonstrate performance at scales between 10,000 and 50,000 p-bits. [PDF p. 15]
- **Findings:** Jung et al. demonstrated inference on crossbar arrays of monolithically integrated MTJ-CMOS cells with 4,096 MTJs achieving a power efficiency of 405 tera-operations per second per watt (TOPS W−1). [PDF p. 2]
- **Findings:** The proposed architecture consumes an estimated 10 femtojoules per synaptic operation and 100 femtojoules per neural operation using 20 nm MTJs. [PDF p. 3]
- **Findings:** Spintronic probabilistic-bit (p-bit) implementations based on stochastic magnetic tunnel junctions (s-MTJs) require roughly four orders of magnitude fewer transistors than high-quality CMOS pseudo-random number generators. [PDF p. 4]
- **Findings:** Experiments have observed random telegraph noise on the nanosecond timescale in in-plane easy axis s-MTJs, which is a critical metric for computation speed. [PDF p. 4]
- **Findings:** Reservoir computing models can achieve remarkable learning efficiency and outperform more standard supervised models including gated RNNs (LSTM) and Transformers on benchmarking. [PDF p. 5]
- **Findings:** Spin Hall nano-oscillators (SHNOs) can be fabricated with dimensions as small as 10 nm and are capable of mutually synchronizing in networks comprising up to 100,000 nano-oscillators. [PDF p. 6]
- **Findings:** Physical oscillator array Ising machines offer the advantage that relaxation does not require computational control, whereas time-multiplexed cases only require a simple and fast matrix multiplication operation, enabling acceleration of computational speed and reduction in power consumption. [PDF p. 6]
- **Findings:** The transient speed of spin-diodes to reach their stationary response is estimated to be between 5 and 6 times the inverse of the resonance frequency based on micromagnetic simulations. [PDF p. 7]
- **Findings:** Active spin-diodes utilizing injection locking can achieve a sensitivity of 4 MV/W, representing an improvement of more than 3 to 4 orders of magnitude compared to passive configurations. [PDF p. 7]
- **Findings:** Considering a working frequency of 5 GHz with 1 ns transient times for synapses and neurons monolithically integrated with CMOS, the time to complete a single inference task can be around a few tens of ns for each network layer. [PDF p. 7]
- **Findings:** A fixed-free MTJ with in-plane magnetic anisotropy combined with CMOS demonstrates 50/50 probability fluctuations on the microsecond scale. [PDF p. 8]
- **Findings:** A double-free MTJ design, which involves removing the fixed layer, is effectively bias-independent and exhibits sub-microsecond dynamics. [PDF p. 8]
- **Findings:** A theoretically proposed SAF design for both free layers is expected to be bias-independent and free of dipolar coupling for any device diameter, exhibiting nanosecond time scales. [PDF p. 8]
- **Findings:** Recent experimental studies have achieved fluctuation speeds in the range of microseconds to nanoseconds using in-plane easy-axis MTJs, corresponding to bit generation rates of MHz to GHz. [PDF p. 8]
- **Findings:** Spin-transfer-torque (s-MTJs) produce large signal amplitudes during switching, with resistance fluctuations generating voltage swings between 100 mV and 200 mV. [PDF p. 9]
- **Findings:** Employing synthetic antiferromagnetic structures in the free layer of nanomagnets significantly improves resilience against external magnetic field perturbations. [PDF p. 9]
- **Findings:** Figure 3a illustrates that nonlinearity (NL) is distributed inhomogeneously in a computationally defined skyrmion reservoir due to the spatial distribution of magnetic skyrmions and their nonlinear dynamics excited by current. [PDF p. 10]
- **Findings:** Figure 3c presents MC(k) obtained by a single shot and averaged data as a function of k in physical reservoirs based on a STNO. [PDF p. 10]
- **Findings:** The quality of reproducing targeted data in a reservoir decreases as the delay increases, which is quantified by MC(k) plotted against k. [PDF p. 11]
- **Findings:** High-order (nonlinear) memory components can be strongly present and behave differently from the linear component as a function of feedback gain. [PDF p. 11]
- **Findings:** For spin-wave time-multiplexed Ising machines, the single solution time is estimated to be between 1 and 10^3 microseconds. [PDF p. 12]
- **Findings:** SWIMs utilizing dense all-to-all connectivity via digital coupling control using FPGAs are scalable to large spin states, with potential scaling to over 100,000 spins. [PDF p. 13]
- **Findings:** Time-multiplexed spin-wave Ising machines offer a pathway for large-scale implementations but suffer from a slow time-to-solution parameter ranging from tens to hundreds of microseconds due to low interaction frequencies. [PDF p. 14]
- **Findings:** SHNO- and STNO-based Ising Machines achieve power consumption in the range of a few milliwatts due to low nonlinear thresholds enabling nanoscale oscillators to reach saturation at low signal amplitudes. [PDF p. 14]
- **Findings:** Digital implementations of s-MTJ systems have demonstrated performance at scales between 10,000 and 50,000 p-bits. [PDF p. 15]
- **Limitations:** The separation between memory and processing in conventional digital CMOS-based hardware is identified as a major bottleneck for time and energy consumption when running and training neural networks. [PDF p. 2]
- **Limitations:** If non-activation functions between layers are implemented by digital circuits, an analog-to-digital conversion at each layer becomes the next bottleneck in terms of energy and footprint. [PDF p. 2]
- **Limitations:** The architecture relies on frequency matching between neurons and synapses rather than spatial arrangement to define network topology. [PDF p. 3]
- **Limitations:** Traditional computational methods struggle with Combinatorial Optimization problems because the number of possible combinations grows factorially with the problem size. [PDF p. 6]
- **Limitations:** Passive spin-diodes face challenges where rectification curves exhibit positive and negative voltages at different frequencies, meaning small variations in parameters like resonance frequency can reduce energetic performance. [PDF p. 7]
- **Limitations:** Power consumption is expected to be a primary limitation for scaling probabilistic systems beyond the regime of up to one million bits in single chips. [PDF p. 9]
- **Limitations:** Performance tends to be significantly better for simulated reservoirs than experimental systems due to the lack of experimental noise and drift in simulations. [PDF p. 11]
- **Limitations:** Classical Ising machines often get trapped in a local suboptimal solution, especially when the system involves more than 10-100 equivalent Ising spins. [PDF p. 13]
- **Limitations:** The scalability of Spin-Hall Nano-Oscillator (SHNO) and Spin-Torque Nano-Oscillator (STNO)-based Ising Machines is hindered by the difficulties of implementing all-to-all interconnections in a single-layer nanofabricated array. [PDF p. 14]
- **Limitations:** Energy costs from peripheral circuitry such as amplifiers in RF neurons or multiply-and-accumulate operations can become the dominant source of energy consumption. [PDF p. 14]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper directly addresses the project's primary objective by benchmarking spin-based computing schemes (c004) and providing specific evidence for Physical Reservoir Computing (PRC) architectures using YIG delay lines with fading memory properties (c014, c010). It also offers comparative data on energy efficiency and device scaling relevant to the project's scope of designing YIG-based spin-wave information-processing architectures. Batch 2: The paper addresses spin-wave information processing via spin-diodes, MTJs, skyrmions, and STNOs (claims c015-c032), which aligns with the project's goal of designing YIG-based architectures (Track A: PRC and Track B: Trainable networks). However, the specific material system (YIG) is not the primary focus; instead, the paper focuses on MTJs, synthetic antiferromagnets, and skyrmions. The paper provides relevant metrics for speed (c017), sensitivity (c018), and nonlinearity characterization (c029, c032) that can inform the benchmarking of YIG devices against electronic baselines. Batch 3: The paper directly addresses Project Goal A (Physical Reservoir Computing) by analyzing high-order memory components in spin-wave reservoirs and their behavior under feedback gain. It also supports Goal B (Trainable networks) by discussing scalability via digital coupling control (FPGAs) and comparing different architectures (SWIM, SHNO/STNO). The synthesis provides specific metrics (time-to-solution, power consumption, scalability limits) relevant to the project's benchmarks.
- **Potential connection (inference):** Implement a Physical Reservoir Computing (PRC) architecture using a YIG delay line where RF pulses act as artificial Ising spins, utilizing physical coupling via additional delay lines or digital FPGA feedback for training the readout layer. [PDF p. 5, PDF p. 6]
- **Potential connection (inference):** Benchmark the proposed YIG architectures against MTJ-CMOS crossbar arrays to evaluate power efficiency (e.g., TOPS/W) and energy consumption per operation (synaptic vs. neural). [PDF p. 2, PDF p. 3]
- **Potential connection (inference):** Utilize stochastic magnetic tunnel junctions (s-MTJs) or Spin Hall nano-oscillators (SHNOs) as alternative or complementary components for probabilistic processing or high-density synchronization within the YIG hybrid system. [PDF p. 4, PDF p. 6]
- **Potential connection (inference):** Address the memory-wall bottleneck identified in conventional CMOS by integrating spintronic elements that process and store information simultaneously, reducing analog-to-digital conversion overheads. [PDF p. 2]
- **Potential connection (inference):** Use micromagnetic simulation estimates of transient speeds (5-6x inverse resonance frequency) to set realistic time-scale expectations for YIG spin-wave delay lines before complex network design. [PDF p. 7]
- **Potential connection (inference):** Apply the concept of Informational Processing Capacity (IPC) to evaluate both linear and nonlinear memory components in proposed YIG interferometer architectures, distinct from standard linear metrics. [PDF p. 11]
- **Potential connection (inference):** Adopt bias-independent design strategies (e.g., double-free-layer or SAF structures) for YIG/Pt interface readout elements to ensure robustness against field perturbations during operation. [PDF p. 9]
- **Potential connection (inference):** Utilize high-order nonlinear memory components in YIG delay lines to enhance reservoir computing performance beyond linear propagation limits, specifically by tuning feedback gain as indicated in claim c033. [PDF p. 11]
- **Potential connection (inference):** Design scalable Spin Wave Ising Machines (SWIMs) using digital coupling control via FPGAs to achieve large-scale spin states (&gt;100,000 spins), addressing the scalability requirement in Goal B. [PDF p. 13]
- **Potential connection (inference):** Evaluate time-multiplexed architectures for combinatorial optimization tasks, accepting a solution time range of 1 to 10^3 microseconds as a trade-off for large-scale implementation potential. [PDF p. 12, PDF p. 14]
- **Potential connection (inference):** Investigate dispersion-less propagation techniques using dipole-exchange hybridization to optimize waveguide geometry and reduce signal distortion in YIG-based architectures. [PDF p. 15]
- **Potential connection (inference):** Benchmark peripheral circuitry energy costs (amplifiers, RF neurons) against the intrinsic low power of nanoscale oscillators to identify dominant energy consumption sources in hybrid Pt/YIG/Pt systems. [PDF p. 14]

<!-- paper-survey:41fea41f522cc14c:end -->

<!-- paper-survey:4305bf517117fa3e:start -->
## 2606.11703v1.pdf
<!-- paper-survey:metadata v=4 sha256=f29979e2091c35b50e6e244d27cd4b5e206412e0713bb87f8fa6f41c7ef2e758 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Integrated magnonic neural circuits based on nonlinear wave neurons [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** Not verified
- **Volume:** Not verified
- **Pages / article:** Not verified
- **DOI:** Not verified
- **Publication status:** unknown

### Summary

- **Objective:** To demonstrate integrated magnonic neural circuits using nonlinear threshold neurons in nanoscale yttrium iron garnet (YIG) waveguides that perform weighted summation of spin-wave inputs and feature pump-controlled nonlinear activation for tunable firing thresholds. [PDF p. 1, PDF p. 2]
- **Objective:** To experimentally realize programmable threshold neurons, reconfigurable weighted classification, and deterministic cascading between sequential neuronal stages within a seven-neuron integrated magnonic circuit. [PDF p. 1, PDF p. 2]
- **Objective:** The study demonstrates a three-input nonlinear magnonic neuron fabricated from a YIG film that performs majority operations and weighted classification. [PDF p. 5, PDF p. 6]
- **Objective:** The research aims to show that such a device can be dynamically reconfigured for different tasks via electrical control without changing geometry. [PDF p. 7]
- **Objective:** The work investigates the phase robustness of nonlinear spin-wave propagation compared to conventional interference-based systems. [PDF p. 7, PDF p. 8]
- **Objective:** The study validates deterministic cascading between interconnected neurons and successful physical classification of binary letter patterns. [PDF p. 9, PDF p. 10, PDF p. 12]
- **Objective:** To demonstrate magnonic neurons that overcome obstacles in wave-based information processing by enabling deterministic neuron-to-neuron communication without external signal restoration, synchronization, or conditioning. [PDF p. 12]
- **Methods:** The three-input magnonic threshold neuron is fabricated from a 47-nm-thick YIG film using electron-beam lithography, where a positive electron-beam resist serves as the etching mask during ion-beam milling. [PDF p. 3]
- **Methods:** The device comprises three 800-nm-wide YIG waveguides connected to a central combining region and a pump-controlled output waveguide, with four gold stripe antennas patterned on top having widths of 1.4 μm and 1.6 μm respectively. [PDF p. 3]
- **Methods:** An external magnetic field of 320 mT is applied along the z-axis to saturate magnetization out-of-plane, enabling forward volume spin waves with strong nonlinear behavior. [PDF p. 3]
- **Methods:** Microwave pulses of 0.8 μs duration and 1 μs period at 5.1 GHz are applied to both input and pump antennas, with power adjusted so that spin waves are directly excited at inputs while the pump antenna operates within its bistable region. [PDF p. 3]
- **Methods:** The neuronal activation threshold is continuously controlled through pump power, allowing switching between regimes requiring N=3, N=2, or N=1 active inputs, and N=0 for direct excitation. [PDF p. 3]
- **Methods:** Continuously tunable input weights are achieved via a direct current applied to the input antenna, which generates an asymmetric Oersted field that partially reflects propagating spin waves. [PDF p. 4]
- **Methods:** The effective neuronal weight is continuously tuned from nearly 1 to 0 using this current-controlled mechanism. [PDF p. 4]
- **Methods:** The experimental realization utilizes a 47-nm-thick YIG film with three input waveguides merging into a central combining region connected to a pump-controlled output waveguide. [PDF p. 4]
- **Methods:** An out-of-plane magnetic field of 320 mT is applied to establish the forward-volume spin-wave geometry. [PDF p. 4]
- **Methods:** Measurements were performed over 15x7.5 μm² regions centered on each neuronal stage using a μBLS system with limited scanning range. [PDF p. 9]
- **Methods:** YIG films were grown on GGG substrates via liquid-phase epitaxy and characterized using stripline vector network analyser ferromagnetic resonance and BLS spectroscopy. [PDF p. 13]
- **Methods:** Individual Y-shaped magnonic neurons were fabricated from a 103-nm-thick YIG film using a Cr/Ti hard mask and ion-beam milling. [PDF p. 13]
- **Methods:** Cascaded neurons and integrated circuits were fabricated from a 47-nm-thick YIG film using a positive electron-beam resist as the etching mask during ion-beam milling. [PDF p. 13]
- **Methods:** Micromagnetic simulations were conducted using the GPU-accelerated MuMax3 package incorporating exchange and dipolar interactions. [PDF p. 14]
- **Findings:** Activated neurons emit self-normalized outputs with intensities largely independent of input amplitudes, and nonlinear phase self-adjustment suppresses sensitivity to relative input phases. [PDF p. 1, PDF p. 2]
- **Findings:** The system enables deterministic cascading between sequential neuronal stages without external signal restoration. [PDF p. 1, PDF p. 2]
- **Findings:** The researchers successfully demonstrated reconfigurable physical pattern recognition in a seven-neuron integrated magnonic circuit through experimental classification of the binary letter patterns 'HUST'. [PDF p. 1]
- **Findings:** A multi-neuron integrated magnonic chip containing the demonstrated nonlinear threshold neurons was fabricated and operated. [PDF p. 2]
- **Findings:** When the activation threshold is set to the N=2 regime, the three-input magnonic neuron performs a majority operation, generating a high-output state only when at least two inputs are simultaneously active. [PDF p. 5]
- **Findings:** Once the nonlinear activation threshold is exceeded, the emitted output intensity becomes nearly independent of the exact input configuration due to self-normalized nonlinear excitation. [PDF p. 6]
- **Findings:** Weighted classification is achieved by applying direct currents to selected input antennas, modifying propagation efficiency via locally generated asymmetric Oersted fields. [PDF p. 6]
- **Findings:** The same physical neuron can be dynamically reconfigured to perform different classification tasks without modifying the device geometry. [PDF p. 7]
- **Findings:** Conventional interference-based systems face challenges due to sensitivity to phase fluctuations and fabrication imperfections that accumulate errors. [PDF p. 7]
- **Findings:** The device exhibits phase robustness where nonlinear spin-wave propagation redistributes incoming wave populations such that both in-phase and out-of-phase excitation conditions generate nearly identical effective excitation conditions. [PDF p. 8]
- **Findings:** The magnonic neuron operates as a nonlinear phase-insensitive element where a broad range of input phase configurations are transformed into a deterministic and nearly identical output state. [PDF p. 8]
- **Findings:** When only one input is activated, the system fails to cascade because the weak output cannot trigger the second neuron's nonlinear emission state. [PDF p. 9]
- **Findings:** The integrated magnonic neural network successfully demonstrates deterministic cascading between two interconnected nonlinear magnonic neurons. [PDF p. 10]
- **Findings:** The network successfully classifies four binary letter patterns (H, U, S, T), with diagonal elements in the classification matrix being significantly larger than off-diagonal elements. [PDF p. 12]
- **Findings:** Despite patterns H and U differing by only a single input feature, the output intensities differ by more than one order of magnitude, highlighting strong nonlinear selectivity. [PDF p. 12]
- **Findings:** The demonstrated magnonic neurons enable deterministic neuron-to-neuron communication without external signal restoration, synchronization, or conditioning through intrinsic nonlinear spin-wave dynamics. [PDF p. 12]
- **Findings:** Nonlinear spin-wave dynamics transform diverse input states into robust regenerated output states. [PDF p. 12]
- **Findings:** A network of seven interconnected neurons was demonstrated, with the current size limited by planar microwave routing and electrical interconnection density rather than the neuron architecture itself. [PDF p. 13]
- **Findings:** Increasing network complexity does not inherently require global phase control or external restoration stages because threshold activation, signal regeneration, and phase stabilization are performed locally within each neuron. [PDF p. 13]
- **Limitations:** Scalable physical neural hardware has remained elusive because wave systems generally lack cascadable nonlinear neurons with signal regeneration and phase-robust operation. [PDF p. 1]
- **Limitations:** Conventional interference-based computing systems face challenges in scalable neural hardware due to sensitivity to phase fluctuations and fabrication imperfections that accumulate errors during wave propagation. [PDF p. 7]
- **Limitations:** Measurements were restricted to 15x7.5 μm² regions centered on each neuronal stage due to the limited scanning range of the μBLS system. [PDF p. 9]
- **Limitations:** In conventional wave-computing architectures, reliable multi-stage integration generally requires external amplification, calibration or active error compensation due to sensitivity to phase errors and losses. [PDF p. 12]
- **Limitations:** The current network size is primarily limited by planar microwave routing and electrical interconnection density rather than by the neuron architecture itself. [PDF p. 13]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper directly addresses Project Goal A (Physical Reservoir Computing) by demonstrating a YIG-based system with fading memory, nonlinearity, and competitive task performance (pattern recognition). It also addresses Goal B (Trainable Spin-Wave Neural Networks) by providing a physically trainable architecture where internal weights are adjusted via DC currents and thresholds via pump power, distinguishing this from fixed networks with trained readouts. Batch 2: The paper directly addresses Project Goal A (Physical Reservoir Computing) by demonstrating a YIG-based system with fading memory (delay lines implied by propagation), accessible dynamical states (nonlinear thresholds), and competitive task performance (classification of H, U, S, T). It also addresses Goal B (Trainable networks) by showing dynamic reconfiguration via electrical control (Oersted fields) rather than geometry changes. The evidence covers specific architectures (3-input neurons, cascaded networks), materials (47-nm YIG), and operating conditions (320 mT field). Batch 3: The paper directly addresses Project Goal A (Physical Reservoir Computing) by demonstrating YIG-based architectures with intrinsic nonlinear dynamics that provide fading memory and signal regeneration without external conditioning. It also addresses Goal B (Trainable networks) by showing how local threshold activation and programmable weighting can be implemented in YIG neurons, distinguishing this from simple fixed-wave interference. The synthesis explicitly contrasts these magnonic approaches with conventional wave-computing limitations regarding phase errors and losses.
- **Potential connection (inference):** Implement a Physical Reservoir Computing (PRC) architecture using the demonstrated YIG threshold neurons to establish fading memory and perform binary pattern recognition tasks without external training of the physical layer. [PDF p. 1, PDF p. 2]
- **Potential connection (inference):** Construct a trainable magnonic neural network where synaptic weights are physically implemented via asymmetric Oersted fields generated by DC currents in input antennas, allowing continuous tuning of weight values from 0 to 1. [PDF p. 4]
- **Potential connection (inference):** Design a reconfigurable classification circuit capable of adapting its activation threshold (N=3 down to N=0 inputs) via pump power control to handle varying input signal strengths or noise levels. [PDF p. 2, PDF p. 3]
- **Potential connection (inference):** Develop a multi-stage cascading network utilizing the self-normalized output and phase-insensitive properties of the YIG neurons to enable deterministic signal propagation between sequential stages without external restoration electronics. [PDF p. 1, PDF p. 2]
- **Potential connection (inference):** Implement a Physical Reservoir Computing (PRC) architecture using the demonstrated 3-input nonlinear magnonic neuron to perform majority voting and weighted classification tasks, leveraging self-normalized nonlinear excitation for robust output. [PDF p. 5, PDF p. 6, PDF p. 7]
- **Potential connection (inference):** Design a dynamically reconfigurable spin-wave neural network where internal weights are adjusted via direct currents in input antennas to modify propagation efficiency, enabling continuous adaptation without geometric changes. [PDF p. 6, PDF p. 7]
- **Potential connection (inference):** Utilize the nonlinear phase-insensitive nature of the YIG device to build robust interferometers that maintain deterministic output states despite input phase fluctuations or fabrication imperfections. [PDF p. 7, PDF p. 8]
- **Potential connection (inference):** Construct cascaded magnonic neural networks by connecting nonlinear neurons via curved waveguides to achieve deterministic multi-stage computation and pattern classification. [PDF p. 9, PDF p. 10, PDF p. 12]
- **Potential connection (inference):** Implement a Physical Reservoir Computing (PRC) architecture using the demonstrated Y-shaped magnonic neurons to achieve deterministic neuron-to-neuron communication and robust signal regeneration without external amplification or synchronization stages. [PDF p. 12, PDF p. 13]
- **Potential connection (inference):** Design scalable spin-wave neural networks where internal weights are physically implemented via geometry and coupling, leveraging the finding that network complexity scaling is limited by interconnect density rather than the neuron architecture itself. [PDF p. 13]
- **Potential connection (inference):** Utilize the specific material parameters (Ms = 140.7 kA/m, alpha = 2e-4) and fabrication methods (LPE growth on GGG, ion-beam milling with Cr/Ti or e-beam resist masks) to build simulation benchmarks for YIG-based computational functions. [PDF p. 13]
- **Potential connection (inference):** Employ GPU-accelerated MuMax3 simulations incorporating exchange and dipolar interactions to model the full space- and time-dependent magnetization dynamics required for benchmarking these architectures against electronic baselines. [PDF p. 14]

<!-- paper-survey:4305bf517117fa3e:end -->

<!-- paper-survey:c7c38d2560c45b5a:start -->
## 6294_1_online.pdf
<!-- paper-survey:metadata v=4 sha256=d113c4008ac9ff43500bc8d09a3aaeccc66c1f9cec5fad100d808656d1ccc5ee context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Nonlinear damping of high-power magnetostatic waves in yttrium–iron–garnet films [PDF p. 1]
- **Authors:** Not verified
- **Journal:** J. Appl. Phys. [PDF p. 1]
- **Year:** 2004 [PDF p. 1]
- **Volume:** 95 [PDF p. 1]
- **Pages / article:** 6294–6301 [PDF p. 1]
- **DOI:** 10.1063/1.1699503 [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Methods:** The experimental setup utilized a film with thickness S of 6.9 mm and width W of 1.4 mm, while the transducer had a width w of 50 mm and length of 2 mm. [PDF p. 4]
- **Methods:** The experiments were conducted with a nominal static applied magnetic field H of 1260 Oe and a zero-wave number band edge frequency vB/2p of 5590 MHz. [PDF p. 4]
- **Findings:** The paper reports fitted effective saturation induction Bs of 1900 G and a gyromagnetic constant g of 2.8 MHz/Oe for the thin film used in the experiments. [PDF p. 4]
- **Findings:** The measured low-power relaxation rate h0 was found to be 4.43106 s-1 for the MSSW configuration and 0.528 s-1 for the MSBVW configuration. [PDF p. 4]

### Relevance to the project

- **Assessment:** medium
- **Reason:** Batch 1: The paper provides specific material parameters (saturation induction, gyromagnetic constant) and device dimensions for YIG films under a static magnetic field. These are foundational data points required for the 'Initial milestone' of modeling a single YIG spin-wave delay line mentioned in the project goals. However, the paper focuses on reporting experimental setup results rather than investigating physical reservoir computing (PRC), trainable networks, or comparing Pt/YIG/Pt architectures as defined in the primary objectives.
- **Potential connection (inference):** Use the reported effective saturation induction (1900 G) and gyromagnetic constant (2.8 MHz/Oe) to initialize simulation parameters for modeling a single YIG spin-wave delay line, specifically calculating propagation velocity and dispersion relations under the specified static field. [PDF p. 4]
- **Potential connection (inference):** Utilize the film thickness (6.9 mm) and width (1.4 mm) data to validate or calibrate geometric assumptions in simulations of spin-wave interference devices, ensuring the model accounts for the specific aspect ratio provided. [PDF p. 4]
- **Potential connection (inference):** Apply the measured low-power relaxation rates for MSSW and MSBVW configurations to estimate signal attenuation and memory decay timescales when designing a physical reservoir computing architecture based on these specific wave modes. [PDF p. 4]

<!-- paper-survey:c7c38d2560c45b5a:end -->

<!-- paper-survey:12bad35cf5df61f4:start -->
## 978-3-540-39432-7_63.pdf
<!-- paper-survey:metadata v=4 sha256=bf96c8d244d6c78b9aeff7346b788a6c3a8dc9b3529543a2100275f7fb4198cf context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Pattern Recognition in a Bucket [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** Not verified
- **Volume:** Not verified
- **Pages / article:** Not verified
- **DOI:** Not verified
- **Publication status:** unknown

### Summary

- **Objective:** The study establishes an analogy between water molecules and neurons in a recurrent neural network to model computational architecture. [PDF p. 1]
- **Objective:** The research aims to solve non-linear problems, such as speech recognition, by adding extra dimensions through processing inputs via a 'water' medium before they reach a perceptron. [PDF p. 6]
- **Objective:** The authors suggest that redundancy in the representation of information within the system allows the perceptron to solve the problem using one of many possible patterns of weights. [PDF p. 7]
- **Methods:** Each captured frame was processed by convolving it with a Sobel edge detection mask, thresholding to remove noise, and averaging the result to produce a 32x24 grid used as input for 50 parallel perceptrons trained using the p-delta rule. [PDF p. 3]
- **Methods:** To recreate the XOR problem, two motors were positioned at opposite sides of a tank; single motor activations on the left and right corresponded to inputs [1 0] and [0 1], while simultaneous activation represented [1 1]. [PDF p. 3]
- **Methods:** One minute of footage was recorded for each of four cases, processed into frames, randomized for training a linear readout perceptron, and a separate set was collected as a test set. [PDF p. 4]
- **Methods:** Due to motor frequency response limitations, sound samples were pre-processed using a Short-Time Fourier transform with a sliding window, splitting samples into eight time slices and averaging the 1-3000Hz range into eight frequency bands to create an 8x8 matrix. [PDF p. 4]
- **Methods:** The p-delta rule was used to train perceptrons for non-linearly separable tasks, driving liquid motors where each of the eight frequency bands controlled one motor for 4 seconds. [PDF p. 5]
- **Methods:** The separation property was approximated by defining input distance as the difference in the number of motors stimulating the water between two trials. [PDF p. 9]
- **Findings:** Convergence to an optimal solution for the XOR problem was achieved within 200 epochs with zero mistakes on the training set. [PDF p. 5]
- **Findings:** The perceptrons learned a stereotyped weight matrix characterized by a central negative region and a lateral positive region, forming a center-surround receptive field with a vertical orientation bias. [PDF p. 5]
- **Findings:** The solution to the classification problem depends on mean amplitudes of wave fronts being different in different regions of the grid rather than interference patterns. [PDF p. 5]
- **Findings:** Feeding speech data directly into a perceptron resulted in a classification error rate of at least 25%, whereas passing the input through water reduced this error to 1.5%. [PDF p. 6]
- **Findings:** The mean weight matrix exhibits a center-surround receptive field structure where uniform activation cancels out, while asymmetric stimulation produces net positive output on the corresponding side of the field. [PDF p. 7]
- **Findings:** The mean weight matrix consists of wave front detectors positioned at the top of the image, corresponding to the region with the most distinct wave fronts where motors are closest to the filmed area. [PDF p. 7]
- **Findings:** The complexity of water increases in a staggered fashion as the number of random stimulating motors increases from 0 to 8. [PDF p. 9]
- **Findings:** The water system maintains complexity even with high levels of stimulation, specifically when stimulated by 8 motors. [PDF p. 9]
- **Limitations:** Generalization performance was relatively poor due to significant noise sources including differing motor frequency responses, deteriorating shafts, fluctuating water levels from evaporation, displaced vibrators, camera and tank movement, and variable frame rates. [PDF p. 7]

### Relevance to the project

- **Assessment:** none
- **Reason:** Batch 1: The provided paper describes a physical reservoir computing experiment using water waves and mechanical motors (liquid-based), whereas the project goals explicitly require designing architectures based on Yttrium Iron Garnet (YIG) spin-waves. The material systems, physical mechanisms (hydrodynamic vs. magnonic), and specific components (Pt/YIG/Pt interfaces, YIG waveguides) mentioned in the project goals are absent from the paper's evidence. Batch 2: The provided paper evidence (claims c016-c019) describes a physical reservoir computing experiment using water and motor stimulation to simulate information processing. The project goals explicitly require designing YIG-based spin-wave architectures, investigating specific magnonic phenomena (spin waves, damping, SHE/ISHE), and comparing electronic vs. magnonic implementations. There is no overlap in the physical substrate (water vs. YIG), the signal carriers (ripples/motors vs. spin waves), or the specific device architectures (CPW, interferometers, Pt/YIG/Pt). The paper's findings on water complexity do not provide evidence regarding the feasibility, benchmarks, or design constraints of YIG spin-wave systems.

<!-- paper-survey:12bad35cf5df61f4:end -->

<!-- paper-survey:d9d5f16f3d4a8338:start -->
## Advanced Intelligent Systems - 2023 - Tsunegi - Information Processing Capacity of Spintronic Oscillator.pdf
<!-- paper-survey:metadata v=4 sha256=e5f1a167af7e0d4809b328dfcbf58ae33c99109252030b8a3f0a1621079e0efa context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Information Processing Capacity of Spintronic Oscillator [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** 2023 [PDF p. 1]
- **Volume:** 9 [PDF p. 2]
- **Pages / article:** 2300175 [PDF p. 1]
- **DOI:** 10.1002/aisy.202300175 [PDF p. 1]
- **Publication status:** unknown

### Summary

- **Objective:** The study investigates the dynamical state of the spintronic oscillator by simultaneously injecting a feedback signal and random input data. [PDF p. 3]
- **Methods:** The researchers first studied the dynamical state of the spintronic oscillator when the feedback signal and random input data were simultaneously injected. [PDF p. 3]
- **Limitations:** The slight broadening observed in the dynamical trajectory concentrated around a circle is attributed to noise or non-idealities in the system. [PDF p. 3]

### Relevance to the project

- **Assessment:** medium
- **Reason:** Batch 1: The paper provides foundational evidence regarding the dynamical state of spintronic oscillators under simultaneous feedback and random input injection (c001), which directly addresses Project Goal A (Physical Reservoir Computing) by establishing a method to probe internal physics. However, the paper lacks specific findings on YIG material properties, Pt/YIG/Pt transducer architectures, or simulation benchmarks required for the project's primary objective of designing practical computational functions.
- **Potential connection (inference):** Utilize the methodology of simultaneously injecting feedback and random input data to characterize the fading memory and accessible dynamical states of a YIG-based Physical Reservoir Computing (PRC) system. [PDF p. 3]

<!-- paper-survey:d9d5f16f3d4a8338:end -->

<!-- paper-survey:4a5c6447eb9697fd:start -->
## balynskiy-2021-interference.pdf
<!-- paper-survey:metadata v=4 sha256=852ace39ef966ec1dff102a87058a768ac3affae75e5f4720bd9bb92390b8545 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Spin Wave Interference Detection via Inverse Spin Hall Effect [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** Not verified
- **Volume:** Not verified
- **Pages / article:** Not verified
- **DOI:** Not verified
- **Publication status:** unknown

### Summary

- **Objective:** The primary objective of this work is to extend the approach of spin-wave detection using inverse spin Hall effect (ISHE) to two-spin-wave interference, specifically to demonstrate the correlation between the phase difference of interfering spin waves and the produced ISHE voltage. [PDF p. 2]
- **Methods:** The experimental setup consists of a 9.5 μm thick YIG waveguide with a 10 nm Pt strip detector, magnetized along its long axis to support backward volume magnetostatic waves (BVMSW). [PDF p. 2]
- **Methods:** Two 50 μm-wide Au microstrip antennae are placed at different distances from the Pt detector (2 mm and 4 mm respectively) to generate spin waves and mitigate direct coupling effects. [PDF p. 2]
- **Methods:** The antennae are connected to a Keysight N5241A programmable network analyzer (PNA) which serves as a common input and allows independent detection of SW signals. [PDF p. 2]
- **Methods:** A phase shifter is included in the circuit to control the initial phase difference between excited spin waves, while a Lock-In Amplifier SR830 DSP detects the DC ISHE voltage synchronized with the PNA's sweeping frequency. [PDF p. 2]
- **Findings:** The maximum output signal for spin wave generation was observed at a frequency of 4.972 GHz and a bias magnetic field of 1100 Oe. [PDF p. 3]
- **Findings:** Experimental data demonstrated prominent spin wave propagation over a distance of 10 mm at room temperature. [PDF p. 3]
- **Findings:** The maximum ISHE voltage of -5.5 μV was detected at a bias magnetic field of 1100 Oe when the field was directed along the axes of the YIG waveguide. [PDF p. 3]
- **Findings:** Reversing the bias magnetic field resulted in a polarity change of the ISHE voltage, with a maximum detected voltage of 4.2 μV appearing at -1100 Oe. [PDF p. 3]
- **Findings:** The minimum measured ISHE voltage is about -0.6 µV, attributed to destructive spin wave interference at a phase difference of Δφ=π. [PDF p. 4]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper directly addresses Project Goal A (Physical Reservoir Computing) by demonstrating a YIG dynamical system with controllable internal physics (phase, bias field) and an electronic readout (ISHE). It validates the core mechanism for computing via interference (Claim c003, c008), which is essential for reservoir computing kernels. The paper also addresses Goal B by showing how geometry (antenna placement) and physical parameters (bias field direction) act as weights/inputs (Claims c001, c006, c007).
- **Potential connection (inference):** Implement a Physical Reservoir Computing (PRC) node using the YIG waveguide where input encoding is performed via antenna excitation and readout via ISHE voltage, leveraging the demonstrated correlation between phase difference and output voltage for nonlinear mapping. [PDF p. 2, PDF p. 4]
- **Potential connection (inference):** Design a trainable spin-wave interference device where 'weights' are physically implemented by adjusting the bias magnetic field direction (flipping polarity) or antenna distances to control constructive/destructive interference patterns. [PDF p. 2, PDF p. 3]
- **Potential connection (inference):** Validate the feasibility of Pt/YIG/Pt architectures for input/output transduction by adopting the specific geometry (9.5 μm YIG, 10 nm Pt detector) and excitation scheme (Au microstrip antennae) proven to support backward volume magnetostatic waves over 10 mm. [PDF p. 2, PDF p. 3]

<!-- paper-survey:4a5c6447eb9697fd:end -->

<!-- paper-survey:4214bfd9c72770d6:start -->
## bechberger-2026-current-controlled.pdf
<!-- paper-survey:metadata v=4 sha256=4e1b9ad85481ba6979fbcee9bf6e655d12826fe77213812eaf844bc8e1d8eb04 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Spin-wave emission with current-controlled frequency by a PMA-based spin-Hall oscillator [PDF p. 1]
- **Authors:** Not verified
- **Journal:** APL Mater. [PDF p. 1]
- **Year:** 2026 [PDF p. 1]
- **Volume:** 14 [PDF p. 1]
- **Pages / article:** 031102 [PDF p. 1]
- **DOI:** 10.1063/5.0314583 [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Methods:** Micromagnetic simulations were performed with a setup where damping is smoothly increased toward the waveguide ends to avoid reflections and mimic an infinite system. [PDF p. 7]
- **Methods:** Simulations of normalized Fourier spectra F(my(t)) as a function of injected spin current IS were obtained on the injector and at a distance of 1.5 μm for three different edge widths. [PDF p. 7]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper provides direct evidence regarding micromagnetic simulation methodologies (claim c001) specifically designed to mimic infinite systems by managing damping at waveguide ends, which aligns with the project's objective to model YIG spin-wave delay lines and establish propagation/attenuation characteristics. Additionally, it offers data on Fourier spectra analysis relative to injected spin current (claim c002), supporting the investigation of input encoding and state dynamics in YIG architectures.
- **Potential connection (inference):** Implement boundary conditions in simulations for YIG delay lines by smoothly increasing damping at waveguide ends to prevent artificial reflections, ensuring accurate modeling of propagation and attenuation as required by the project's initial milestone. [PDF p. 7]
- **Potential connection (inference):** Utilize normalized Fourier spectra analysis of my(t) as a function of injected spin current (IS) to characterize signal transmission efficiency across different edge widths in YIG waveguides. [PDF p. 7]

<!-- paper-survey:4214bfd9c72770d6:end -->

<!-- paper-survey:95444feb25526d38:start -->
## chumak-2012-time-resolved.pdf
<!-- paper-survey:metadata v=4 sha256=c583091d602b54dd6a2c754baf5ce5a2558f769b5366e8c6fbe6059f1c33c5db context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Direct detection of magnon spin transport by the inverse spin Hall eﬀect [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** Not verified
- **Volume:** Not verified
- **Pages / article:** Not verified
- **DOI:** Not verified
- **Publication status:** preprint (arXiv marker)

### Summary

- **Objective:** To detect a short spin-wave packet excited in a yttrium-iron garnet waveguide at a distance of 3 mm using an attached platinum layer. [PDF p. 1]
- **Methods:** A microwave signal is used to excite a short spin-wave packet in a yttrium-iron garnet (YIG) waveguide. [PDF p. 1]
- **Methods:** Detection is performed by measuring the voltage pulse generated via the inverse spin Hall effect in an attached platinum layer. [PDF p. 1]
- **Findings:** A delayed inverse spin Hall effect voltage pulse is detected at a distance of 3 mm from the excitation point. [PDF p. 1]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper provides direct experimental validation of the core mechanism (Pt/YIG/Pt SHE-ISHE) required for Project Goal A (Physical Reservoir Computing) and Goal B (Trainable networks). Specifically, it confirms the feasibility of input excitation via microwave signals and output readout via the inverse spin Hall effect in a Pt layer, which are fundamental building blocks for the proposed architectures. The successful detection of a delayed voltage pulse at 3 mm also validates the concept of 'fading memory' and propagation delay essential for reservoir computing.
- **Potential connection (inference):** Implement the Pt/YIG/Pt architecture as the readout layer for Physical Reservoir Computing (PRC) tasks, utilizing the verified ISHE mechanism to convert spin-wave dynamics into measurable voltage pulses. [PDF p. 1]
- **Potential connection (inference):** Use the demonstrated 3 mm propagation delay and attenuation characteristics to calibrate simulation models for YIG waveguide delay lines before scaling to complex branched or interferometric networks. [PDF p. 1]
- **Potential connection (inference):** Validate the input encoding scheme using microwave signals to excite short spin-wave packets in YIG waveguides, as confirmed by the successful generation of detectable packets in the study. [PDF p. 1]

<!-- paper-survey:95444feb25526d38:end -->

<!-- paper-survey:e4f024a08f52cf1a:start -->
## collet-2015.pdf
<!-- paper-survey:metadata v=4 sha256=c25d080eeb4945ce141590f68370a9465fcde4f7b7c4166df4641a5fcc04d93b context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Generation of coherent spin-wave modes in Yttrium Iron Garnet microdiscs by spin-orbit torque [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** 2015 [PDF p. 1]
- **Volume:** Not verified
- **Pages / article:** Not verified
- **DOI:** Not verified
- **Publication status:** preprint (arXiv marker)

### Summary

- **Objective:** The study demonstrates clear evidence of coherent spin-orbit torque induced auto-oscillation in micron-sized YIG discs with a thickness of 20 nm. [PDF p. 1]
- **Methods:** To achieve full damping compensation and observe coherent effects, the study requires reducing both the thickness and lateral size of the YIG samples. [PDF p. 1]
- **Methods:** The study extracts the spin-mixing conductance of the YIG|Pt interface and calculates the transparency of this interface to spin current. [PDF p. 4]
- **Findings:** The study demonstrates clear evidence of coherent spin-orbit torque induced auto-oscillation in micron-sized YIG discs with a thickness of 20 nm. [PDF p. 1]
- **Findings:** This allows us to extract g↑↓= (3.6±0.5)·1018 m−2, which lies in the same window as previously reported values. [PDF p. 4]
- **Findings:** From the spin-mixing conductance g↑↓, the spin diffusion length λSD and the resistivity ρ of the Pt layer, we can also calculate the transparency of the YIG|Pt interface to spin current, T = 0.2 ± 0.05. [PDF p. 4]
- **Limitations:** The paper notes that the degree of coherence of previously observed auto-oscillations (in thicker samples) had not been addressed in prior work. [PDF p. 1]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper provides critical experimental validation for Project Goal A (Physical Reservoir Computing) by demonstrating coherent auto-oscillations in thin YIG discs, directly addressing the 'damping' and 'coherence' constraints identified in the project's central design questions. It also offers specific quantitative data (spin-mixing conductance, interface transparency) relevant to evaluating Pt/YIG/Pt architectures mentioned in Goal B.
- **Potential connection (inference):** Use the demonstrated coherent auto-oscillation in 20 nm YIG discs as a validated baseline for simulating Physical Reservoir Computing (PRC) units, specifically verifying that thin samples are required to achieve full damping compensation and observable coherence. [PDF p. 1]
- **Potential connection (inference):** Incorporate the extracted spin-mixing conductance ($g_{\uparrow\downarrow}$) and interface transparency ($T$) values into simulation models for Pt/YIG/Pt input-output transducers to benchmark their efficiency against electronic baselines. [PDF p. 4]
- **Potential connection (inference):** Apply the finding that coherence was absent in thicker samples to refine fabrication tolerance assumptions, ensuring future designs strictly adhere to reduced lateral size and thickness constraints to maintain dynamical stability. [PDF p. 1]

<!-- paper-survey:e4f024a08f52cf1a:end -->

<!-- paper-survey:c50d514ee8dc1823:start -->
## cornelissen-2015-diffusion.pdf
<!-- paper-survey:metadata v=4 sha256=099d51e714b594f1e6f11475976e192050115fb733c4d608fa3460f254bbc3d3 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Long distance transport of magnon spin information in a magnetic insulator at room temperature [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** Not verified
- **Volume:** Not verified
- **Pages / article:** Not verified
- **DOI:** Not verified
- **Publication status:** unknown

### Summary

- **Objective:** The study experimentally demonstrates that magnons can be excited and detected fully electrically in linear response within a magnetic insulator. [PDF p. 1]
- **Objective:** Magnons are shown to transport spin angular momentum through the magnetic insulator yttrium iron garnet (YIG) over distances as large as 40 μm. [PDF p. 1]
- **Methods:** The study investigates magnon transport in a non-local geometry consisting of platinum (Pt) strips deposited on a thin YIG film, where one Pt strip acts as an injector and another as a detector. [PDF p. 3]
- **Methods:** The proposed method allows for full electrical excitation and detection of magnon spin signals because the spin accumulation can be induced via the Spin Hall Effect (SHE) and detected via the Inverse Spin Hall Effect (ISHE). [PDF p. 2]
- **Methods:** The authors demonstrate for the first time the excitation and detection of high frequency magnons via a spin accumulation in a paramagnetic normal metal layer, enabling their long distance transport in YIG. [PDF p. 2]
- **Findings:** The researchers identified two distinct transport regimes: a diffusion limited regime for distances shorter than the magnon relaxation length, and a relaxation limited regime for larger distances. [PDF p. 1]
- **Findings:** A sign change observed in the second harmonic signal demonstrates that the underlying physics for electrical and thermal magnon generation differs significantly. [PDF p. 5]
- **Limitations:** The paper identifies that thermal excitation of magnons is a non-linear and relatively slow process that prevents high fidelity transport and conversion of information, making it unsuitable for facilitating magnonic devices operating in linear response at room temperature. [PDF p. 2]
- **Limitations:** Reciprocity does not hold for the second harmonic signal, which is consistent with the expectation that such signals arise from non-linear processes rather than linear response. [PDF p. 6]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper provides foundational evidence for Project Goal A (Physical Reservoir Computing) by demonstrating linear-response electrical excitation and detection of magnons in YIG using Pt/SHE/ISHE interfaces (c001, c005, c006). It validates the specific architecture mentioned in the goals (Pt/YIG/Pt) for signal transduction (c007). Furthermore, it establishes critical physical constraints regarding transport regimes (diffusion vs. relaxation) and explicitly rules out thermal excitation for linear-response devices at room temperature (c003, c004), which directly informs the 'simulation and transparent benchmarks' required by the primary objective.
- **Potential connection (inference):** Utilize the Pt/YIG/Pt geometry with SHE/ISHE interfaces to construct a baseline Physical Reservoir Computing (PRC) node where electronic readout is trained on a YIG dynamical system driven electrically. [PDF p. 1, PDF p. 2]
- **Potential connection (inference):** Model the propagation delay and attenuation of spin waves in YIG to define the 'fading memory' window for reservoir computing tasks, distinguishing between diffusion-limited (&lt; relaxation length) and relaxation-limited regimes. [PDF p. 1]
- **Potential connection (inference):** Design simulation benchmarks that exclude thermal excitation pathways as input mechanisms to ensure high-fidelity linear response operation at room temperature. [PDF p. 2]

<!-- paper-survey:c50d514ee8dc1823:end -->

<!-- paper-survey:a2ec14d4b82c8b09:start -->
## cornelissen-2016-transport-theory.pdf
<!-- paper-survey:metadata v=4 sha256=105fad86530f47cbd730f6d5dee2b5fd5c0e37dfbba567826affc1fc59c673d4 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Magnon spin transport driven by the magnon chemical potential in a magnetic insulator [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** Not verified
- **Volume:** Not verified
- **Pages / article:** Not verified
- **DOI:** Not verified
- **Publication status:** preprint (arXiv marker)

### Summary

- **Objective:** To derive results for the spin Seebeck coefficient in Yttrium Iron Garnet (YIG) and compare them with experimental data. [PDF p. 1]
- **Methods:** The study utilizes a two-dimensional geometry where spin accumulation from a charge current in an injector serves as a boundary condition for the YIG|Pt interface, incorporating an interface layer to model finite spin mixing conductance. [PDF p. 10]
- **Findings:** The derived results for the spin Seebeck coefficient in YIG are found to agree with published experimental data. [PDF p. 1]
- **Findings:** The estimated magnon spin conductivity (σm) at room temperature is calculated to be between 10^5 and 10^6 S/m using the relation σ ∼e2Jsτ/ℏ2Λ3 with a relaxation time τ of approximately 0.1 to 1 ps. [PDF p. 6]
- **Findings:** The relative resistivity change ∆ρ/ρ was found to be independent of the platinum strip width, with a measured value of (2.6 ± 0.09) × 10⁻⁴. [PDF p. 8]

### Relevance to the project

- **Assessment:** low
- **Reason:** Batch 1: The paper focuses on deriving and validating the spin Seebeck coefficient, magnon spin conductivity, and resistivity changes in Pt/YIG/Pt structures. While it addresses material properties relevant to magnonic devices (specifically the Pt/YIG interface), it does not address the project's core objectives of designing information-processing architectures, establishing fading memory for Physical Reservoir Computing, or creating trainable spin-wave neural networks with internal weights.
- **Potential connection (inference):** The validated spin Seebeck coefficient and magnon spin conductivity values (c001, c002) can serve as baseline material parameters for simulating the thermal noise and signal-to-noise ratio in Pt/YIG/Pt input-output transducer designs proposed in the project. [PDF p. 1, PDF p. 6]
- **Potential connection (inference):** The 2D geometry model incorporating interface layers to account for finite spin mixing conductance (c004) provides a methodological template for simulating the boundary conditions of Pt/YIG/Pt devices before fabricating complex interferometers or delay lines. [PDF p. 10]

<!-- paper-survey:a2ec14d4b82c8b09:end -->

<!-- paper-survey:99decf97ea4c8b37:start -->
## ffz7-p6vc.pdf
<!-- paper-survey:metadata v=4 sha256=35e8570431d9bb4f1207b776a28e5dbf929e930c781fb792ca5e7842b8a24dd8 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Predicting the future with magnons: Forecasting chaotic time series with reservoir computing [PDF p. 1]
- **Authors:** Not verified
- **Journal:** PHYSICAL REVIEW APPLIED [PDF p. 1]
- **Year:** 2026 [PDF p. 1]
- **Volume:** 25 [PDF p. 1]
- **Pages / article:** 044047 [PDF p. 1]
- **DOI:** 10.1103/ﬀz7-p6vc [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** The research aims to find a balance between allowing sufficient system response and maintaining enough data overlap for analysis. [PDF p. 10]
- **Methods:** Using a magnetic vortex-state microdisk as a magnon-scattering reservoir, the study transforms a simple microwave input into a high-dimensional spectral output suitable for time-series predictions. [PDF p. 1]
- **Methods:** The nonlinear response was recorded for Brillouin light scattering (BLS) frequencies between 2 and 5.5 GHz to evaluate performance across different geometries. [PDF p. 9]
- **Methods:** Microwave current inputting the MG sequence was optimized specifically to address the fundamental modes in a 5-µm-diameter disk. [PDF p. 9]
- **Methods:** A time window duration of 0.6 ns was determined to be optimal for inputting microwave current via continuous-phase frequency-shift keying by comparing average NRMSE values without binning. [PDF p. 10]
- **Findings:** The study demonstrates that a magnetic vortex-state microdisk can serve as an efficient physical reservoir for predicting chaotic time series by transforming a simple microwave input into a high-dimensional spectral output through intrinsic nonlinear interactions. [PDF p. 1]
- **Findings:** Viable forecasts are achieved even up to a prediction horizon of 300 steps, indicating long-range prediction performance for the Magnon Spin Reservoir (MSR). [PDF p. 5]
- **Findings:** The nonlinear response recorded for BLS frequencies between 2 and 5.5 GHz gets weaker as the geometry of the magnon reservoir deviates from a 5-µm-diameter disk. [PDF p. 9]
- **Findings:** A time window of 0.6 ns is optimal because it allows the magnon system to evolve a clear dynamic response while maintaining sufficient overlap with past data. [PDF p. 10]
- **Findings:** Increasing the time window beyond 0.6 ns leads to reduced overlap with past data due to the limited lifetime of magnons. [PDF p. 10]
- **Limitations:** Spectral resolution governs the trade-off between dimensionality and accuracy. [PDF p. 1]
- **Limitations:** A time window of 0.2 ns was found to be insufficient because the magnon system could not evolve a clear dynamic response within that duration. [PDF p. 10]
- **Open questions:** Combining multiple device geometries systematically improves performance, suggesting further investigation into optimal geometric configurations. [PDF p. 1]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper directly addresses Project Goal A (Physical Reservoir Computing) by demonstrating a YIG-based magnetic vortex-state microdisk as an efficient physical reservoir for time-series prediction. It provides specific design parameters (geometry, frequency range, time window) and performance metrics (prediction horizon) that align with the objective to determine when such architectures offer practical computational functions.
- **Potential connection (inference):** Implement a Physical Reservoir Computing (PRC) architecture using a 5-µm-diameter YIG microdisk with a magnetic vortex state, utilizing intrinsic nonlinear interactions to transform microwave inputs into high-dimensional spectral outputs for chaotic time-series prediction. [PDF p. 1]
- **Potential connection (inference):** Optimize the input signal duration to exactly 0.6 ns via continuous-phase frequency-shift keying to balance sufficient system dynamic evolution against limited magnon lifetime, ensuring viable forecasts up to a horizon of 300 steps. [PDF p. 10]
- **Potential connection (inference):** Design the microwave excitation frequency specifically to address the fundamental modes of the target YIG geometry (e.g., 5-µm disk) to maximize nonlinear response within the 2–5.5 GHz BLS range. [PDF p. 9]
- **Potential connection (inference):** Evaluate device geometries systematically, as combining multiple configurations improves performance, while monitoring spectral resolution trade-offs between dimensionality and accuracy. [PDF p. 1]

<!-- paper-survey:99decf97ea4c8b37:end -->

<!-- paper-survey:9e53911b09a09356:start -->
## gattringer-2022-coupled-model.pdf
<!-- paper-survey:metadata v=4 sha256=ceb2b79294dd24e02a5cd68a4cffed023fdb3affab5678dac431a13563854cb4 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Micromagnetically integrated numerical model of spin pumping based on spin diffusion [PDF p. 1]
- **Authors:** Not verified
- **Journal:** PHYSICAL REVIEW B [PDF p. 1]
- **Year:** 2022 [PDF p. 1]
- **Volume:** 106 [PDF p. 1]
- **Pages / article:** 024417 [PDF p. 1]
- **DOI:** 10.1103/physrevb.106.024417 [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** To present a nanoscopic numerical model of spin pumping that includes spin-torque effects and is fully integrated into a micromagnetics finite-element framework. [PDF p. 1]
- **Objective:** To examine spin-pumping effects and their consequences, such as the inverse spin Hall effect, on a nanoscopic scale. [PDF p. 1]
- **Methods:** The study employs a micromagnetically integrated numerical model that solves a system of two Boltzmann-type equations to describe both spin and charge currents, explicitly including terms for the spin-Hall interaction. [PDF p. 3]
- **Findings:** The proposed model successfully recreates analytical solutions for standard problems and properly models the Gilbert damping of a propagating magnon. [PDF p. 1]
- **Findings:** In the simulated bulk permalloy system, the damping generated by spin pumping reaches approximately half of the intrinsic damping at maximum precession. [PDF p. 3]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper provides a validated nanoscopic numerical model for spin pumping and spin-torque effects integrated into a micromagnetics framework (c001, c004). This directly supports Project Goal A (Physical Reservoir Computing) by offering tools to simulate damping, memory decay, and nonlinearity in YIG systems. It also addresses Goal B by enabling the simulation of 'physically implementable internal weights' via interface engineering (Pt/YIG/Pt), specifically quantifying the impact of spin pumping on Gilbert damping (c005).
- **Potential connection (inference):** Utilize the integrated micromagnetics model to simulate YIG delay lines and branched interferometers, validating propagation, attenuation, and fading memory before hardware fabrication. [PDF p. 1]
- **Potential connection (inference):** Quantify the effective damping increase in Pt/YIG/Pt architectures due to spin pumping to optimize interface design for specific computational lifetimes. [PDF p. 1, PDF p. 3]
- **Potential connection (inference):** Implement the coupled Boltzmann equations solver to model charge and spin current dynamics, including spin-Hall interaction terms, for accurate readout simulation. [PDF p. 3]

<!-- paper-survey:9e53911b09a09356:end -->

<!-- paper-survey:f81b784d516d99a1:start -->
## guo-2026-integrated-neurons.pdf
<!-- paper-survey:metadata v=4 sha256=f29979e2091c35b50e6e244d27cd4b5e206412e0713bb87f8fa6f41c7ef2e758 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Integrated magnonic neural circuits based on nonlinear wave neurons [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** Not verified
- **Volume:** Not verified
- **Pages / article:** Not verified
- **DOI:** Not verified
- **Publication status:** unknown

### Summary

- **Objective:** To demonstrate integrated magnonic neural circuits using nonlinear threshold neurons in nanoscale yttrium iron garnet (YIG) waveguides that perform weighted summation of spin-wave inputs and feature pump-controlled nonlinear activation for tunable firing thresholds. [PDF p. 1, PDF p. 2]
- **Objective:** To experimentally realize programmable threshold neurons, reconfigurable weighted classification, and deterministic cascading between sequential neuronal stages within a seven-neuron integrated magnonic circuit. [PDF p. 1, PDF p. 2]
- **Objective:** The study demonstrates a three-input nonlinear magnonic neuron fabricated from a YIG film that performs majority operations and weighted classification. [PDF p. 5, PDF p. 6]
- **Objective:** The research aims to show that such a device can be dynamically reconfigured for different tasks via electrical control without changing geometry. [PDF p. 7]
- **Objective:** The work investigates the phase robustness of nonlinear spin-wave propagation compared to conventional interference-based systems. [PDF p. 7, PDF p. 8]
- **Objective:** The study validates deterministic cascading between interconnected neurons and successful physical classification of binary letter patterns. [PDF p. 9, PDF p. 10, PDF p. 12]
- **Objective:** To demonstrate magnonic neurons that overcome obstacles in wave-based information processing by enabling deterministic neuron-to-neuron communication without external signal restoration, synchronization, or conditioning. [PDF p. 12]
- **Methods:** The three-input magnonic threshold neuron is fabricated from a 47-nm-thick YIG film using electron-beam lithography, where a positive electron-beam resist serves as the etching mask during ion-beam milling. [PDF p. 3]
- **Methods:** The device comprises three 800-nm-wide YIG waveguides connected to a central combining region and a pump-controlled output waveguide, with four gold stripe antennas patterned on top having widths of 1.4 μm and 1.6 μm respectively. [PDF p. 3]
- **Methods:** An external magnetic field of 320 mT is applied along the z-axis to saturate magnetization out-of-plane, enabling forward volume spin waves with strong nonlinear behavior. [PDF p. 3]
- **Methods:** Microwave pulses of 0.8 μs duration and 1 μs period at 5.1 GHz are applied to both input and pump antennas, with power adjusted so that spin waves are directly excited at inputs while the pump antenna operates within its bistable region. [PDF p. 3]
- **Methods:** The neuronal activation threshold is continuously controlled through pump power, allowing switching between regimes requiring N=3, N=2, or N=1 active inputs, and N=0 for direct excitation. [PDF p. 3]
- **Methods:** Continuously tunable input weights are achieved via a direct current applied to the input antenna, which generates an asymmetric Oersted field that partially reflects propagating spin waves. [PDF p. 4]
- **Methods:** The effective neuronal weight is continuously tuned from nearly 1 to 0 using this current-controlled mechanism. [PDF p. 4]
- **Methods:** The experimental realization utilizes a 47-nm-thick YIG film with three input waveguides merging into a central combining region connected to a pump-controlled output waveguide. [PDF p. 4]
- **Methods:** An out-of-plane magnetic field of 320 mT is applied to establish the forward-volume spin-wave geometry. [PDF p. 4]
- **Methods:** Measurements were performed over 15x7.5 μm² regions centered on each neuronal stage using a μBLS system with limited scanning range. [PDF p. 9]
- **Methods:** YIG films were grown on GGG substrates via liquid-phase epitaxy and characterized using stripline vector network analyser ferromagnetic resonance and BLS spectroscopy. [PDF p. 13]
- **Methods:** Individual Y-shaped magnonic neurons were fabricated from a 103-nm-thick YIG film using a Cr/Ti hard mask and ion-beam milling. [PDF p. 13]
- **Methods:** Cascaded neurons and integrated circuits were fabricated from a 47-nm-thick YIG film using a positive electron-beam resist as the etching mask during ion-beam milling. [PDF p. 13]
- **Methods:** Micromagnetic simulations were conducted using the GPU-accelerated MuMax3 package incorporating exchange and dipolar interactions. [PDF p. 14]
- **Findings:** Activated neurons emit self-normalized outputs with intensities largely independent of input amplitudes, and nonlinear phase self-adjustment suppresses sensitivity to relative input phases. [PDF p. 1, PDF p. 2]
- **Findings:** The system enables deterministic cascading between sequential neuronal stages without external signal restoration. [PDF p. 1, PDF p. 2]
- **Findings:** The researchers successfully demonstrated reconfigurable physical pattern recognition in a seven-neuron integrated magnonic circuit through experimental classification of the binary letter patterns 'HUST'. [PDF p. 1]
- **Findings:** A multi-neuron integrated magnonic chip containing the demonstrated nonlinear threshold neurons was fabricated and operated. [PDF p. 2]
- **Findings:** When the activation threshold is set to the N=2 regime, the three-input magnonic neuron performs a majority operation, generating a high-output state only when at least two inputs are simultaneously active. [PDF p. 5]
- **Findings:** Once the nonlinear activation threshold is exceeded, the emitted output intensity becomes nearly independent of the exact input configuration due to self-normalized nonlinear excitation. [PDF p. 6]
- **Findings:** Weighted classification is achieved by applying direct currents to selected input antennas, modifying propagation efficiency via locally generated asymmetric Oersted fields. [PDF p. 6]
- **Findings:** The same physical neuron can be dynamically reconfigured to perform different classification tasks without modifying the device geometry. [PDF p. 7]
- **Findings:** Conventional interference-based systems face challenges due to sensitivity to phase fluctuations and fabrication imperfections that accumulate errors. [PDF p. 7]
- **Findings:** The device exhibits phase robustness where nonlinear spin-wave propagation redistributes incoming wave populations such that both in-phase and out-of-phase excitation conditions generate nearly identical effective excitation conditions. [PDF p. 8]
- **Findings:** The magnonic neuron operates as a nonlinear phase-insensitive element where a broad range of input phase configurations are transformed into a deterministic and nearly identical output state. [PDF p. 8]
- **Findings:** When only one input is activated, the system fails to cascade because the weak output cannot trigger the second neuron's nonlinear emission state. [PDF p. 9]
- **Findings:** The integrated magnonic neural network successfully demonstrates deterministic cascading between two interconnected nonlinear magnonic neurons. [PDF p. 10]
- **Findings:** The network successfully classifies four binary letter patterns (H, U, S, T), with diagonal elements in the classification matrix being significantly larger than off-diagonal elements. [PDF p. 12]
- **Findings:** Despite patterns H and U differing by only a single input feature, the output intensities differ by more than one order of magnitude, highlighting strong nonlinear selectivity. [PDF p. 12]
- **Findings:** The demonstrated magnonic neurons enable deterministic neuron-to-neuron communication without external signal restoration, synchronization, or conditioning through intrinsic nonlinear spin-wave dynamics. [PDF p. 12]
- **Findings:** Nonlinear spin-wave dynamics transform diverse input states into robust regenerated output states. [PDF p. 12]
- **Findings:** A network of seven interconnected neurons was demonstrated, with the current size limited by planar microwave routing and electrical interconnection density rather than the neuron architecture itself. [PDF p. 13]
- **Findings:** Increasing network complexity does not inherently require global phase control or external restoration stages because threshold activation, signal regeneration, and phase stabilization are performed locally within each neuron. [PDF p. 13]
- **Limitations:** Scalable physical neural hardware has remained elusive because wave systems generally lack cascadable nonlinear neurons with signal regeneration and phase-robust operation. [PDF p. 1]
- **Limitations:** Conventional interference-based computing systems face challenges in scalable neural hardware due to sensitivity to phase fluctuations and fabrication imperfections that accumulate errors during wave propagation. [PDF p. 7]
- **Limitations:** Measurements were restricted to 15x7.5 μm² regions centered on each neuronal stage due to the limited scanning range of the μBLS system. [PDF p. 9]
- **Limitations:** In conventional wave-computing architectures, reliable multi-stage integration generally requires external amplification, calibration or active error compensation due to sensitivity to phase errors and losses. [PDF p. 12]
- **Limitations:** The current network size is primarily limited by planar microwave routing and electrical interconnection density rather than by the neuron architecture itself. [PDF p. 13]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper directly addresses Project Goal A (Physical Reservoir Computing) by demonstrating a YIG-based system with fading memory, nonlinearity, and competitive task performance (pattern recognition). It also addresses Goal B (Trainable Spin-Wave Neural Networks) by providing a physically trainable architecture where internal weights are adjusted via DC currents and thresholds via pump power, distinguishing this from fixed networks with trained readouts. Batch 2: The paper directly addresses Project Goal A (Physical Reservoir Computing) by demonstrating a YIG-based system with fading memory (delay lines implied by propagation), accessible dynamical states (nonlinear thresholds), and competitive task performance (classification of H, U, S, T). It also addresses Goal B (Trainable networks) by showing dynamic reconfiguration via electrical control (Oersted fields) rather than geometry changes. The evidence covers specific architectures (3-input neurons, cascaded networks), materials (47-nm YIG), and operating conditions (320 mT field). Batch 3: The paper directly addresses Project Goal A (Physical Reservoir Computing) by demonstrating YIG-based architectures with intrinsic nonlinear dynamics that provide fading memory and signal regeneration without external conditioning. It also addresses Goal B (Trainable networks) by showing how local threshold activation and programmable weighting can be implemented in YIG neurons, distinguishing this from simple fixed-wave interference. The synthesis explicitly contrasts these magnonic approaches with conventional wave-computing limitations regarding phase errors and losses.
- **Potential connection (inference):** Implement a Physical Reservoir Computing (PRC) architecture using the demonstrated YIG threshold neurons to establish fading memory and perform binary pattern recognition tasks without external training of the physical layer. [PDF p. 1, PDF p. 2]
- **Potential connection (inference):** Construct a trainable magnonic neural network where synaptic weights are physically implemented via asymmetric Oersted fields generated by DC currents in input antennas, allowing continuous tuning of weight values from 0 to 1. [PDF p. 4]
- **Potential connection (inference):** Design a reconfigurable classification circuit capable of adapting its activation threshold (N=3 down to N=0 inputs) via pump power control to handle varying input signal strengths or noise levels. [PDF p. 2, PDF p. 3]
- **Potential connection (inference):** Develop a multi-stage cascading network utilizing the self-normalized output and phase-insensitive properties of the YIG neurons to enable deterministic signal propagation between sequential stages without external restoration electronics. [PDF p. 1, PDF p. 2]
- **Potential connection (inference):** Implement a Physical Reservoir Computing (PRC) architecture using the demonstrated 3-input nonlinear magnonic neuron to perform majority voting and weighted classification tasks, leveraging self-normalized nonlinear excitation for robust output. [PDF p. 5, PDF p. 6, PDF p. 7]
- **Potential connection (inference):** Design a dynamically reconfigurable spin-wave neural network where internal weights are adjusted via direct currents in input antennas to modify propagation efficiency, enabling continuous adaptation without geometric changes. [PDF p. 6, PDF p. 7]
- **Potential connection (inference):** Utilize the nonlinear phase-insensitive nature of the YIG device to build robust interferometers that maintain deterministic output states despite input phase fluctuations or fabrication imperfections. [PDF p. 7, PDF p. 8]
- **Potential connection (inference):** Construct cascaded magnonic neural networks by connecting nonlinear neurons via curved waveguides to achieve deterministic multi-stage computation and pattern classification. [PDF p. 9, PDF p. 10, PDF p. 12]
- **Potential connection (inference):** Implement a Physical Reservoir Computing (PRC) architecture using the demonstrated Y-shaped magnonic neurons to achieve deterministic neuron-to-neuron communication and robust signal regeneration without external amplification or synchronization stages. [PDF p. 12, PDF p. 13]
- **Potential connection (inference):** Design scalable spin-wave neural networks where internal weights are physically implemented via geometry and coupling, leveraging the finding that network complexity scaling is limited by interconnect density rather than the neuron architecture itself. [PDF p. 13]
- **Potential connection (inference):** Utilize the specific material parameters (Ms = 140.7 kA/m, alpha = 2e-4) and fabrication methods (LPE growth on GGG, ion-beam milling with Cr/Ti or e-beam resist masks) to build simulation benchmarks for YIG-based computational functions. [PDF p. 13]
- **Potential connection (inference):** Employ GPU-accelerated MuMax3 simulations incorporating exchange and dipolar interactions to model the full space- and time-dependent magnetization dynamics required for benchmarking these architectures against electronic baselines. [PDF p. 14]

<!-- paper-survey:f81b784d516d99a1:end -->

<!-- paper-survey:da0d837adc972d37:start -->
## h2dw-w3xg.pdf
<!-- paper-survey:metadata v=4 sha256=3f6d309a762a508c47d18e132f1fd25f9ede180080e3ab920ed9588d9151b6f1 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Theory of nonlinear magnetoelectric transport effects in normal metal–magnetic insulator heterostructures [PDF p. 1]
- **Authors:** Not verified
- **Journal:** PHYSICAL REVIEW B [PDF p. 1]
- **Year:** 2026 [PDF p. 1]
- **Volume:** 113 [PDF p. 1]
- **Pages / article:** 014420 [PDF p. 1]
- **DOI:** 10.1103/h2dw-w3xg [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** To identify distinct dependencies of nonlinear effects on frequency, magnetization direction, magnetic field scaling, and system geometry to provide a framework for experimental differentiation. [PDF p. 1]
- **Findings:** The Joule heating rate s(z,t) in normal layers is composed of contributions from both charge and spin currents, leading to a current response quadratic in the electric field E. [PDF p. 6]
- **Findings:** Nonlocal bilinear-response coefficients describe the quadratic-in-E charge current in N2 for an applied electric field in N1, and these coefficients are normalized by the local coefficient vdc,Jo111 (0). [PDF p. 10]
- **Limitations:** The theory presented in Ref. [35] for an F|N bilayer is limited by the macrospin approximation and a lack of accounting for longitudinal spin currents and heat transport across the interface. [PDF p. 8]

### Relevance to the project

- **Assessment:** medium
- **Reason:** Batch 1: The paper provides fundamental theoretical results regarding nonlinear charge and spin currents in bilayer systems (claims c002, c004) and identifies dependencies on frequency and geometry (claim c001). These findings are relevant to the project's goal of designing YIG-based architectures with Pt/YIG/Pt interfaces (Objective 3.1.A/B), specifically for understanding heat transport and current response in transducers. However, the paper explicitly notes limitations regarding longitudinal spin currents and heat transport across interfaces (claim c003) and uses a macrospin approximation, which creates gaps when applying these results to complex YIG waveguide networks where spatial variations are critical.
- **Potential connection (inference):** Utilize the identified dependencies of nonlinear effects on frequency and magnetization direction (c001) to guide the selection of operating parameters for YIG spin-wave devices, ensuring experimental differentiation between linear and nonlinear regimes. [PDF p. 1]
- **Potential connection (inference):** Apply the derived expressions for Joule heating composed of charge and spin current contributions (c002) to model thermal budgets in Pt/YIG/Pt input-output transducer designs, accounting for quadratic electric field responses. [PDF p. 6]
- **Potential connection (inference):** Use the framework of nonlocal bilinear-response coefficients (c004) to estimate cross-talk or signal leakage between adjacent normal layers in multi-channel YIG interferometer architectures. [PDF p. 10]

<!-- paper-survey:da0d837adc972d37:end -->

<!-- paper-survey:024e4252b835faed:start -->
## joos-2023-mumax-sot.pdf
<!-- paper-survey:metadata v=4 sha256=6e2aef17d06c5045787282dad3ede7dde5d776274621e6b3ba807b4c8973bde9 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Tutorial: Simulating modern magnetic material systems in mumax3 [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** 2023 [PDF p. 1]
- **Volume:** 134 [PDF p. 1]
- **Pages / article:** 171101 [PDF p. 1]
- **DOI:** 10.1063/5.0160988 [PDF p. 1]
- **Publication status:** unknown

### Summary

- **Objective:** The paper investigates simulation methods for spin-orbit torque (SOT) and synthetic antiferromagnets (SAF), comparing performance and accuracy, and explores RKKY-coupled skyrmion tubes. [PDF p. 7, PDF p. 8, PDF p. 13]
- **Methods:** Two methods for simulating synthetic antiferromagnets are described: one neglecting the spacer layer entirely and another explicitly adding it as an empty space to improve magnetostatic field calculation accuracy. [PDF p. 8]
- **Methods:** Simulations utilize a 150x150x21 nm grid discretized by 1x1x1 nm cells with Co/Pt strips for both regions. [PDF p. 13]
- **Methods:** The Gilbert damping parameter is set to alpha = 0.01 to investigate high-frequency responses in the GHz range. [PDF p. 16]
- **Methods:** An externally applied sinc pulse with an amplitude of 0.5 mT is used to induce internal breathing modes. [PDF p. 16]
- **Methods:** The time step is set to 1e-11 seconds based on the Nyquist-Shannon theorem to resolve responses up to a maximum frequency of 50 GHz. [PDF p. 16]
- **Findings:** Simulating spin-orbit torque using the Slonczewski spin-transfer torque (STT) implementation in mumax3 is significantly faster than using custom fields, running almost twice as fast on an NVIDIA Titan RTX GPU. [PDF p. 7]
- **Findings:** Identical results are obtained for both the Slonczewski STT implementation and the custom fields implementation. [PDF p. 7]
- **Findings:** Simulations of RKKY-coupled skyrmion tubes in a SAF structure are performed with two configurations: one where the DMI of both regions has the same sign and another where they have opposite signs. [PDF p. 13]
- **Limitations:** Finite-difference simulations are limited to constant cell sizes throughout the simulation volume, leading to a vast increase in the number of cells when simulating multilayer structures with varying layer thicknesses. [PDF p. 10]
- **Limitations:** Further investigation is required for breathing modes at higher frequencies through the application of pulses with higher frequency. [PDF p. 17]
- **Open questions:** Whether smaller Gilbert damping values are needed for investigating even higher frequencies beyond the current setup. [PDF p. 16]
- **Open questions:** How to effectively investigate breathing modes at higher frequencies. [PDF p. 17]

### Relevance to the project

- **Assessment:** low
- **Reason:** Batch 1: The paper focuses on simulation methodologies for synthetic antiferromagnets (SAF), spin-orbit torque, and RKKY-coupled skyrmion tubes using Co/Pt materials. The project goals specifically target YIG-based spin-wave architectures, physical reservoir computing, and trainable magnonic neural networks. While the paper discusses magnetic dynamics and simulation parameters (damping, time steps), it lacks specific evidence regarding YIG properties, spin-wave propagation in yttrium iron garnet, or the specific input/output transduction mechanisms (like Pt/YIG/Pt SHE/ISHE) required by the project.
- **Potential connection (inference):** Adopt the simulation grid discretization strategy (constant cell sizes vs. spacer layer inclusion) for modeling magnetic multilayers, though material parameters must be swapped from Co/Pt to YIG-based stacks. [PDF p. 8, PDF p. 10]
- **Potential connection (inference):** Utilize the specified Gilbert damping parameter (alpha = 0.01) and time step resolution (1e-11 s) as a baseline for setting up high-frequency simulations of YIG spin waves, pending verification that these values are appropriate for YIG's specific frequency range. [PDF p. 16]
- **Potential connection (inference):** Apply the method of inducing internal breathing modes via external sinc pulses as a potential technique for initializing or probing dynamic states in YIG systems, assuming similar pulse amplitudes are effective. [PDF p. 16, PDF p. 17]

<!-- paper-survey:024e4252b835faed:end -->

<!-- paper-survey:ddc19393b502c714:start -->
## jungfleisch-2015-voltage-model.pdf
<!-- paper-survey:metadata v=4 sha256=7ee501c118e85938bb4010b5e76ec4b040e963980cfc44ab6ca0325c7bb94907 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Thickness and power dependence of the spin-pumping effect in Y3Fe5O12/Pt heterostructures measured by the inverse spin Hall effect [PDF p. 1]
- **Authors:** Not verified
- **Journal:** PHYSICAL REVIEW B [PDF p. 1]
- **Year:** 2015 [PDF p. 1]
- **Volume:** 91 [PDF p. 1]
- **Pages / article:** 134407 [PDF p. 1]
- **DOI:** 10.1103/physrevb.91.134407 [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** The study quantitatively investigates the dependence of the spin-pumping effect on YIG film thickness using the inverse spin Hall effect (ISHE). [PDF p. 1]
- **Methods:** The study utilized a VNA-FMR measurement technique to determine the effective magnetization and Gilbert damping parameter for YIG films of varying thicknesses. [PDF p. 3]
- **Methods:** Saturation magnetization was measured by SQUID, while out-of-plane anisotropy constants and fields were determined according to a specific reference. [PDF p. 3]
- **Findings:** An increase in ISHE voltage is observed with increasing YIG film thickness. [PDF p. 1]
- **Findings:** The effective damping parameter of YIG/Pt samples is found to be enhanced as the YIG film thickness decreases. [PDF p. 1]
- **Findings:** For small YIG film thicknesses, a broadening of the linewidth due to nonlinear effects at high excitation powers is suppressed because of a lack of nonlinear multimagnon scattering channels. [PDF p. 1]
- **Findings:** The spin-current density at the interface increases with increasing YIG film thickness because the effective spin-mixing conductance depends inversely on thickness. [PDF p. 4]
- **Findings:** Near a YIG film thickness of 240 nm, the ISHE voltage begins to saturate independently of the applied microwave power in the range of 1 mW to 500 mW. [PDF p. 6]
- **Findings:** The spin-pumping efficiency varies within a range of 30% for different microwave powers without showing a clear trend. [PDF p. 8]
- **Findings:** The spin-pumping process is concluded to be only weakly dependent on the magnitude of the applied microwave power. [PDF p. 8]
- **Findings:** The independence of spin-pumping efficiency from applied power is attributed to energy distribution among the entire magnon spectrum via magnon-magnon interactions. [PDF p. 8]
- **Findings:** Secondary magnons generated through multimagnon scattering contribute to the spin-pumping process. [PDF p. 8]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper provides quantitative data on YIG film thickness dependence for ISHE voltage, damping, and spin-current density. This directly addresses Project Goal 3.1 (Track A: PRC) regarding Pt/YIG/Pt architectures and Goal 3.2 questions on input encoding, state, output, and physically controllable parameters (specifically film thickness). It also informs thermal/noise considerations via damping analysis.
- **Potential connection (inference):** Use the observed saturation of ISHE voltage near 240 nm thickness to define an optimal operating regime for Pt/YIG/Pt reservoir computing nodes where output signal scales linearly with input power before saturation effects dominate. [PDF p. 6]
- **Potential connection (inference):** Select YIG film thicknesses &gt;240 nm to maximize spin-current density at the interface for high-efficiency readout in spin-wave neural networks, leveraging the inverse relationship between effective damping and thickness. [PDF p. 1, PDF p. 4]
- **Potential connection (inference):** Design small-thickness YIG (&lt;~75 nm) delay lines or interferometers where nonlinear multimagnon scattering is suppressed to maintain linearity for specific linear processing tasks, utilizing the lack of broadening at high powers. [PDF p. 1]
- **Potential connection (inference):** Model the effective damping parameter as a function of thickness (e.g., using data points from 20nm to 275nm) to simulate thermal stability and noise floors for different YIG-based architecture candidates. [PDF p. 1, PDF p. 3]

<!-- paper-survey:ddc19393b502c714:end -->

<!-- paper-survey:4cb3ee21163c04c1:start -->
## kajiwara-2010-interconversion.pdf
<!-- paper-survey:metadata v=4 sha256=f0dc1cdf44a5bc5694222cbec4b0da9ae50cb7ca36ffdd54076f8cfffa6e2d8d context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Transmission of electrical signals by spin-wave interconversion in a magnetic insulator [PDF p. 1]
- **Authors:** Not verified
- **Journal:** NATURE [PDF p. 2]
- **Year:** 2010 [PDF p. 1]
- **Volume:** 464 [PDF p. 1]
- **Pages / article:** Not verified
- **DOI:** 10.1038/nature08876 [PDF p. 1]
- **Publication status:** unknown

### Summary

- **Objective:** To demonstrate the generation and detection of spin waves in an insulator using spin-Hall effects. [PDF p. 1]
- **Findings:** A spin wave in an insulator can be generated and detected using spin-Hall effects. [PDF p. 1]
- **Findings:** The spin current carried by spin waves is termed a 'spin-wave spin current'. [PDF p. 1]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper provides fundamental evidence (c001) that spin waves in insulators can be generated and detected via Spin-Hall effects. This directly addresses Project Goal 3.1's investigation of 'Pt/YIG/Pt SHE-input–ISHE-output' proposals and the need to establish input encoding and output readout mechanisms for YIG-based architectures.
- **Potential connection (inference):** Utilize the demonstrated Spin-Hall effect mechanism to design the input transducer (SHE) and output readout (ISHE) layers for a Pt/YIG/Pt architecture, enabling direct electrical interfacing with the YIG spin-wave system. [PDF p. 1]
- **Potential connection (inference):** Apply the concept of 'spin-wave spin current' to model the signal propagation and attenuation characteristics within the YIG delay line component of the physical reservoir computing (PRC) track. [PDF p. 1]

<!-- paper-survey:4cb3ee21163c04c1:end -->

<!-- paper-survey:51ce0e5d1e891de1:start -->
## kelly-2013-thin-yig.pdf
<!-- paper-survey:metadata v=4 sha256=241bc330edcbf870638bdb33420e6b4d4632a9bed65428cd58f132674d8f22c9 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Inverse Spin Hall Effect in nanometer-thick YIG/Pt system [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** Not verified
- **Volume:** Not verified
- **Pages / article:** Not verified
- **DOI:** Not verified
- **Publication status:** unknown

### Summary

- **Objective:** To grow high-quality nanometer-thick epitaxial Yttrium Iron Garnet (YIG) films and demonstrate the detection of propagating spin waves using the Inverse Spin Hall Effect (ISHE). [PDF p. 1]
- **Objective:** To investigate the correlation between YIG film thickness, Gilbert damping coefficient, and ISHE voltage amplitude. [PDF p. 1, PDF p. 6]
- **Methods:** Pulsed Laser Deposition (PLD) was used to grow ultrathin YIG films with thicknesses of 20 nm, 7 nm, and 4 nm on Gadolinium Gallium Garnet (GGG) (111) substrates. [PDF p. 3, PDF p. 6]
- **Methods:** Atomic force microscopy (AFM) was utilized to measure surface roughness, revealing RMS values between 0.2 nm and 0.3 nm over 1 µm² ranges. [PDF p. 3]
- **Methods:** SQUID magnetometry with an in-plane magnetic field was employed to determine saturation magnetization at room temperature. [PDF p. 3]
- **Methods:** Ferromagnetic resonance (FMR) measurements were conducted to analyze linewidth dispersion and resonance lines. [PDF p. 5]
- **Methods:** Inverse Spin Hall Effect (ISHE) detection was performed using Platinum (Pt) layers to measure spin wave propagation via voltage signals. [PDF p. 1, PDF p. 6]
- **Findings:** High-quality epitaxial YIG films with thicknesses of 20 nm, 7 nm, and 4 nm were successfully grown on GGG substrates. [PDF p. 1, PDF p. 3]
- **Findings:** The 20 nm thick YIG films exhibited a Gilbert damping coefficient of 2.3 x 10^-4, which is the lowest value reported for sub-micrometric thick films. [PDF p. 1]
- **Findings:** ISHE detection successfully demonstrated the propagation of spin waves in ultra-thin YIG films using Pt. [PDF p. 1, PDF p. 6]
- **Findings:** The amplitude and lineshape of the ISHE voltage correlate with an increase in Gilbert damping as the YIG film thickness decreases. [PDF p. 1, PDF p. 6]
- **Findings:** All 20 nm thick films exhibited only one resonance line with a linewidth dispersion within 5%, indicating high sample quality. [PDF p. 5]
- **Findings:** Saturation magnetization was measured at approximately 2100 G for 20 nm and 7 nm films, decreasing to roughly 1700 G for the thinnest 4 nm films. [PDF p. 3, PDF p. 4]
- **Findings:** The films displayed extremely small coercitive fields of about 0.2 Oe and a saturation field of 5 Oe, indicating ultra-soft magnetic properties with no in-plane anisotropy. [PDF p. 4]
- **Findings:** AFM measurements showed that the RMS roughness for all films ranged between 0.2 nm and 0.3 nm. [PDF p. 3]
- **Limitations:** Experiments attempting to compensate for losses using the Spin Hall effect did not result in any detectable change in magnetization dynamics. [PDF p. 1, PDF p. 6]
- **Limitations:** The observed decrease in ISHE signal with increasing damping is less dramatic than expected based on bare YIG samples because spin-pumping increases the effective damping of the Pt/YIG stack, modifying the scaling relationship. [PDF p. 5]
- **Limitations:** Despite applying large dc bias currents up to 6 x 10^9 A.m^-2 to induce modifications via interfacial spin injection, no sizable effect on the VISHE linewidth was observed within a 0.2 Oe resolution. [PDF p. 6]
- **Limitations:** For thinner films (4 nm), the saturation magnetization decreases compared to thicker samples, which may affect magnetic properties. [PDF p. 4]
- **Open questions:** The exact scaling relationship between ISHE voltage and Gilbert damping in Pt/YIG stacks requires further consideration of spin-pumping effects on effective damping. [PDF p. 5]
- **Open questions:** Methods to effectively compensate for losses using the Spin Hall effect need further investigation as current experiments yielded no detectable changes. [PDF p. 1, PDF p. 6]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper provides direct evidence for growing high-quality ultrathin YIG films (c001, c008) and successfully demonstrating ISHE detection of propagating spin waves using Pt layers (c002, c016). These findings directly support Project Goal A (Physical Reservoir Computing) by validating the core material platform and readout mechanism. The data on damping coefficients (c001), saturation magnetization (c010, c012), and surface roughness (c009) addresses Goal B's requirement to define physically implementable internal weights via geometry and bias fields. Furthermore, the paper explicitly investigates the Pt/YIG/Pt architecture (c002, c016, c017), which is a specific candidate mentioned in the project scope.
- **Potential connection (inference):** Utilize the demonstrated ISHE detection in Pt/YIG/Pt stacks to validate readout bandwidth and signal-to-noise ratios for spin-wave reservoir computing tasks. [PDF p. 1, PDF p. 6]
- **Potential connection (inference):** Employ the measured Gilbert damping values across different film thicknesses (4nm, 7nm, 20nm) to calibrate physical parameters for trainable neural network models where geometry dictates weights. [PDF p. 1, PDF p. 6]
- **Potential connection (inference):** Use the verified low surface roughness (RMS 0.2-0.3 nm) and ultra-soft magnetic properties to justify fabrication tolerances for interferometer-based wave routing devices. [PDF p. 3, PDF p. 4]

<!-- paper-survey:51ce0e5d1e891de1:end -->

<!-- paper-survey:1cd23ba3136d50b9:start -->
## kim-2008.pdf
<!-- paper-survey:metadata v=4 sha256=6fffe3859433e93b699b47e8bd9369256b42f8dce8928ab15dba3697da9207f3 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Generation linewidth of an auto-oscillator with a nonlinear frequency shift: Spin-torque nano-oscillator [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** Not verified
- **Volume:** Not verified
- **Pages / article:** Not verified
- **DOI:** Not verified
- **Publication status:** unknown

### Summary

- **Findings:** The study applies theory to an ST nano-oscillator and demonstrates that its oscillation frequency exhibits strong nonlinearity. [PDF p. 1]
- **Findings:** There exist auto-oscillators for which the correct treatment of nonlinearities is essential. [PDF p. 1]

### Relevance to the project

- **Assessment:** medium
- **Reason:** Batch 1: The paper provides evidence regarding strong nonlinearity in auto-oscillators (c001), which is a critical physical property for Track A (Physical Reservoir Computing) where nonlinearity is required. However, the specific device (ST nano-oscillator) differs from the project's primary focus on YIG-based spin-wave architectures, and the paper lacks data on YIG-specific parameters like damping, propagation delay, or Pt/YIG interface efficiency.
- **Potential connection (inference):** Utilize the demonstrated strong nonlinearity in auto-oscillators as a theoretical benchmark for evaluating whether similar nonlinear dynamics can be achieved or approximated in YIG spin-wave systems for reservoir computing tasks. [PDF p. 1]

<!-- paper-survey:1cd23ba3136d50b9:end -->

<!-- paper-survey:c5fd80fadc222de9:start -->
## Liu_2018_J._Phys._D__Appl._Phys._51_224005.pdf
<!-- paper-survey:metadata v=4 sha256=4075cf0b359e1a5ba84a377cb57c00faf33568e3e85819d08c5f1622618ef88a context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Nonlocal magnon spin transport in yttrium iron garnet with tantalum and platinum spin injection/detection electrodes [PDF p. 2]
- **Authors:** Not verified
- **Journal:** Journal of Physics D: Applied Physics [PDF p. 1]
- **Year:** 2018 [PDF p. 2]
- **Volume:** 51 [PDF p. 2]
- **Pages / article:** 224005 [PDF p. 2]
- **DOI:** 10.1088/1361-6463/aabf80 [PDF p. 2]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** The study compares magnon spin excitation and detection using platinum (Pt) and tantalum (Ta) electrodes in yttrium iron garnet (YIG), noting that Pt and Ta possess opposite signs of the spin Hall angle and have different interface properties characterized by spin mixing conductances. [PDF p. 2]
- **Methods:** The researchers performed nonlocal experiments on Pt|YIG|Pt and Ta|YIG|Ta heterostructures, varying the distance between injector and detector to study magnon spin transport. [PDF p. 2]
- **Methods:** A circuit model based on diffusion-relaxation transport theory was used to extract the magnon relaxation length and analyze the dependence of the nonlocal signal on injector-detector distance. [PDF p. 2]
- **Methods:** Angular dependencies were analyzed by fitting first harmonic signals to cos(2α) and second harmonic signals to cos(α). [PDF p. 4]
- **Findings:** A similar magnon relaxation length of approximately 10 micrometers was extracted from both Pt and Ta devices. [PDF p. 2]
- **Findings:** The spin mixing conductance is reduced for Ta devices on YIG compared with Pt devices, which is quantitatively consistent with circuit model predictions regarding the dependence of the nonlocal signal on injector-detector distance. [PDF p. 2]
- **Findings:** For electrically excited magnons, the first harmonic signal exhibits a cos(2α) angular dependence, while the second harmonic signal exhibits a cos(α) angular dependence. [PDF p. 4]
- **Findings:** In the large length regime for Ta devices, the first harmonic signals begin to decay exponentially, and the magnitude of length-scaled second harmonic signals for Ta is approximately five times larger than that of Pt. [PDF p. 6]
- **Limitations:** The observed offset in the data, such as larger negative offsets or smaller positive ones, varies between devices and is likely caused by capacitive and inductive coupling between the measurement wires and the sample. [PDF p. 4]
- **Limitations:** Due to significant data spread in Series A1 devices, the researchers fixed the magnon relaxation length values for Ta (derived from Series B1) to fit the first and second harmonic signals across the entire injector-to-detector spacing range investigated. [PDF p. 5]
- **Limitations:** For the device with the largest injector-to-detector spacing (L = 18 µm), the magnitude of the first harmonic signal was found to be smaller than the noise level, preventing the extraction of its magnitude. [PDF p. 5]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper directly addresses Project Goal A (Physical Reservoir Computing) by providing quantitative data on magnon relaxation lengths (~10 µm) and signal decay characteristics for both Pt/YIG/Pt and Ta/YIG/Ta architectures. It validates the feasibility of using these materials for spin-wave delay lines and interference devices mentioned in the project scope. The findings regarding spin mixing conductance differences between Pt and Ta offer critical parameters for designing input/output transducers.
- **Potential connection (inference):** Model a single YIG spin-wave delay line with one input and two observation channels using the extracted magnon relaxation length of ~10 µm to establish propagation, delay, and attenuation benchmarks before scaling to complex networks. [PDF p. 2]
- **Potential connection (inference):** Evaluate Pt/YIG/Pt versus Ta/YIG/Ta architectures for input/output transducers by comparing spin mixing conductances and signal magnitudes, specifically noting that Ta offers a ~5x larger length-scaled second harmonic signal in the large length regime. [PDF p. 2, PDF p. 6]
- **Potential connection (inference):** Incorporate capacitive and inductive coupling offsets (Claim c005) into simulation models for readout electronics to ensure accurate benchmarking against linear/electronic baselines. [PDF p. 4]

<!-- paper-survey:c5fd80fadc222de9:end -->

<!-- paper-survey:e0f9a4e99d4f61e8:start -->
## low-field-regime-of-magnon-transport-in-pld-grown-yig-films.pdf
<!-- paper-survey:metadata v=4 sha256=6b4187385a13a1ffbbf0fd1a6938e36a6d9988f72b07adde0fbdbcd9927f59e9 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Low-Field Regime of Magnon Transport in PLD-Grown YIG Films [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** 2025 [PDF p. 1]
- **Volume:** 25 [PDF p. 1]
- **Pages / article:** 6438−6444 [PDF p. 1]
- **DOI:** Not verified
- **Publication status:** published

### Summary

- **Objective:** To investigate the attenuation of nonlocal spin voltage in yttrium iron garnet (YIG) films under external magnetic fields and to determine magnetic anisotropy parameters. [PDF p. 1, PDF p. 3, PDF p. 4]
- **Methods:** Measurements of nonlocal spin voltage in YIG films with transport channel lengths of approximately 1 μm under external magnetic fields. [PDF p. 1]
- **Methods:** Stoner-Wohlfarth macrospin simulations were used to model first and second harmonic voltages and hysteresis loops. [PDF p. 3, PDF p. 4]
- **Findings:** An external magnetic field of 10 mT significantly attenuates the nonlocal spin voltage by approximately 20% in a transport channel with a length of about 1 μm. [PDF p. 1]
- **Findings:** Simulations accurately reproduce the angular characteristics of voltage signals and hysteresis loops observed in experiments. [PDF p. 3]
- **Findings:** The uniaxial in-plane magnetic anisotropy strength is determined to be K = 16 ± 2 J/m³ with a direction of φEA = 30° ± 5°. [PDF p. 4]
- **Findings:** The coupling efficiency depends on the twist angle between Pt wires and the magnetic easy axis. [PDF p. 4]

### Relevance to the project

- **Assessment:** medium
- **Reason:** Batch 1: The paper provides critical data on nonlocal spin voltage attenuation and magnetic anisotropy parameters (K, φEA) in YIG films under external fields. This evidence directly addresses Project Goal 3.2's requirement to specify 'damping, noise, thermal effects, fabrication tolerance' and 'target geometry, field magnitude'. Specifically, the finding that a 10 mT field attenuates voltage by 20% (c001) informs the design of input/output transducers and defines operational limits for magnetic bias fields. However, the paper focuses on macrospin simulations and transport channels rather than the specific spin-wave interference architectures or trainable network geometries defined in Project Goal 3.1.
- **Potential connection (inference):** Use the determined uniaxial in-plane magnetic anisotropy strength (K = 16 ± 2 J/m³) and direction (φEA = 30° ± 5°) to calibrate simulation models for YIG waveguides, ensuring accurate prediction of spin-wave propagation and interference patterns before fabrication. [PDF p. 4]
- **Potential connection (inference):** Incorporate the finding that a 10 mT external field attenuates nonlocal spin voltage by ~20% into the design of Pt/YIG/Pt input-output transducers, establishing safe operating magnetic field ranges to prevent signal degradation in readout circuits. [PDF p. 1]
- **Potential connection (inference):** Apply the relationship between coupling efficiency and twist angle (ΔφEA) between Pt wires and the magnetic easy axis to optimize the geometric alignment of spin-orbit torque generators and detectors in hybrid magnonic devices. [PDF p. 4]

<!-- paper-survey:e0f9a4e99d4f61e8:end -->

<!-- paper-survey:88a23e5a08339a4a:start -->
## merbouche-2024-amplification.pdf
<!-- paper-survey:metadata v=4 sha256=0a90dadd1b86ed9010f3c5450183f2e656a39205c7c9f8cdb7e2788e80218202 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** True amplification of spin waves in magnonic nano-waveguides [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** Not verified
- **Volume:** Not verified
- **Pages / article:** Not verified
- **DOI:** Not verified
- **Publication status:** unknown

### Summary

- **Objective:** The study aims to overcome fundamental limitations preventing the amplification of spin waves by spin currents, specifically addressing issues with signal restoration and nonlinear scattering in standard magnetic systems. [PDF p. 3]
- **Objective:** The authors demonstrate that true amplification of spin waves can be achieved using a combination of nonlinearity control and temporal separation. [PDF p. 3]
- **Objective:** The study demonstrates a simple and energy-efficient approach for the on-chip amplification of propagating spin waves usable in most nanoscale magnonic devices. [PDF p. 10]
- **Methods:** The study utilizes a waveguide consisting of a BiYIG film with a 6-nm thick Pt layer, magnetized by a static magnetic field H0 applied perpendicular to the waveguide axis at an angle θ relative to its plane. [PDF p. 4]
- **Methods:** Spin waves are excited inductively using a 300-nm wide and 80-nm thick Au antenna oriented perpendicular to the waveguide. [PDF p. 4]
- **Methods:** Microwave excitation is performed with carrier frequency f using 100-ns wide pulses with a repetition period of 5 μs. [PDF p. 4]
- **Methods:** Simultaneously, dc current I pulses ranging from 200 to 500 ns in duration are applied through the Pt layer on top of the magnetic waveguide. [PDF p. 4]
- **Methods:** Spin-wave propagation is visualized using micro-focus Brillouin light scattering (BLS) spectroscopy, which yields a signal proportional to the spin wave intensity at the probing laser focus position. [PDF p. 4]
- **Methods:** To maintain a constant ferromagnetic resonance frequency of approximately 4.99 GHz while changing θ from 0 to 30°, the magnitude of H0 was simultaneously adjusted from 2.0 to 1.8 kOe. [PDF p. 6]
- **Methods:** The BiYIG film was grown using pulsed laser deposition (PLD) on a substituted Gallium Gadolinium Garnet (sGGG) substrate with a stoichiometric BiYIG target at a distance of 44 mm. [PDF p. 11]
- **Methods:** The deposition utilized a frequency tripled Nd:YAG laser with a wavelength of 355 nm, a repetition rate of 2.5 Hz, and a fluency of approximately 1 J/cm², while the substrate temperature was set to 420°C. [PDF p. 11]
- **Methods:** Prior to deposition, the substrate was annealed at 700°C under 0.4 mbar of O₂, growth occurred at 0.25 mbar O₂ pressure, and cooling was performed under 300 mbar of O₂ without post-annealing. [PDF p. 11]
- **Methods:** Micro-focus Brillouin Light Scattering (BLS) measurements were conducted at room temperature using a 532 nm laser with 0.1 mW power focused through the sGGG substrate onto the BiYIG film. [PDF p. 11]
- **Findings:** In standard magnetic systems, spin-torque induced damping compensation leads to the excitation of large-amplitude coherent and/or incoherent magnetization auto-oscillations, which cause additional nonlinear scattering and prevent true amplification. [PDF p. 3]
- **Findings:** By tuning the angle of the static magnetic field to minimize detrimental nonlinear scattering from auto-oscillations, an exponential spatial increase in the amplitude of a spin wave propagating in a nano-fabricated waveguide based on a magnetic insulator with perpendicular anisotropy is demonstrated. [PDF p. 3]
- **Findings:** Complete elimination of scattering necessary for amplification requires synchronizing the spin-current pulse with the spin wave, ensuring the signal spin wave propagates before the spin current drives the system into a strongly excited nonlinear state. [PDF p. 3]
- **Findings:** True amplification of spin-wave pulses by the spin current is achieved specifically when a static magnetic field H0 of 1.8 kOe is applied at an angle θ of 30°. [PDF p. 4]
- **Findings:** At zero current (I=0), the spin-wave pulse exhibits damped propagation with a group velocity of 135 m/s and an intensity reduction of approximately two orders of magnitude over a propagation distance of 1-10 μm. [PDF p. 5]
- **Findings:** At an angle θ=30°, the decay constant dependence on current is linear across the range I = 0 - 1.4 mA and crosses zero at IC = 1.07 mA, marking the transition to the amplification regime. [PDF p. 6]
- **Findings:** At an angle θ=0°, the decay constant dependence is linear only for I &lt; IC; at larger currents, the decay constant saturates and remains negative, indicating that the amplification regime is never achieved. [PDF p. 6]
- **Findings:** Simulations show that the nonlinear frequency shift is positive at θ=0 and almost vanishes as θ increases to 30°, which agrees with experimental data. [PDF p. 7]
- **Findings:** At the edge of the waveguide, ellipticity is as large as 0.5 at θ=0 and quickly decreases with increasing θ, explaining the absence of adverse influence from auto-oscillations on spin-current amplification at θ=30°. [PDF p. 7]
- **Findings:** The study demonstrates that in patterned waveguides, tuning the static field angle cannot fully suppress ellipticity across the entire cross-section due to shape effects, meaning nonlinear-shift management strategies alone are insufficient to eliminate detrimental nonlinear scattering. [PDF p. 8]
- **Findings:** Amplification occurs only within a specific time interval after the spin current is applied due to residual interaction with excited auto-oscillations, as shown by temporal dependences of magnetic oscillation intensity. [PDF p. 8]
- **Findings:** The study demonstrates that the group velocity of spin-wave pulses increases by approximately a factor of two within the frequency range of 5.0-5.2 GHz. [PDF p. 9]
- **Findings:** In the amplification regime, increasing the group velocity leads to a decrease in the magnitude of the spatial spin-wave decay constant, indicating that faster waves are less efficiently amplified. [PDF p. 9]
- **Limitations:** The primary obstacle preventing large-scale integration of magnonic chips is the inability to reliably restore signals for cascading logic gates due to the finite lifetime of magnons. [PDF p. 2]
- **Limitations:** Since magnons have a finite lifetime, the total length of a magnonic device cannot be much larger than their attenuation length, which is defined as the product of the characteristic magnon lifetime and the magnon group velocity. [PDF p. 2]
- **Limitations:** In standard magnetic systems, spin-torque induced damping compensation results in the excitation of large-amplitude coherent and/or incoherent magnetization auto-oscillations, which causes additional nonlinear scattering of the signal spin wave. [PDF p. 3]
- **Limitations:** The paper notes that while a twofold decrease in the decay constant in the attenuation regime is a natural consequence of the increased group velocity, the reduced amplification efficiency for faster waves is a less obvious result that requires theoretical modeling to reproduce. [PDF p. 9]
- **Limitations:** The datasets generated during and/or analyzed during the current study are available from the corresponding author on reasonable request. [PDF p. 10]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper directly addresses Project Goal A (Physical Reservoir Computing) by providing a validated method for signal restoration and amplification in YIG-based systems, which is critical for extending the device length beyond attenuation limits. It also supports Goal B (Trainable networks) by defining specific physical parameters (field angle, current magnitude) that act as 'internal weights' to control nonlinearity and scattering. The evidence explicitly links these physical controls to the elimination of detrimental auto-oscillations, a key requirement for stable computation. Batch 2: The paper provides critical evidence regarding spin-wave amplification, group velocity dependencies, and nonlinear scattering limits (claims c014-c021). This is relevant to Project Goal B (Trainable networks) for understanding signal integrity and gain control in YIG waveguides. However, the paper focuses on intrinsic material properties and specific amplification regimes rather than the design of trainable architectures, readout electronics, or Pt/YIG/Pt interfaces explicitly mentioned in the project goals.
- **Potential connection (inference):** Implement a YIG-based Physical Reservoir Computing (PRC) architecture where the 'internal physics' is tuned via static magnetic field angle (θ=30°) and current pulses to achieve true signal amplification rather than just damping compensation, thereby extending the effective memory depth of the reservoir. [PDF p. 3, PDF p. 4, PDF p. 6]
- **Potential connection (inference):** Design a magnonic delay line or interferometer using the specific Pt/YIG/Pt geometry (6-nm Pt, 300-nm Au antenna) and synchronized pulse timing (spin wave propagation before nonlinear excitation) to create a robust input-output transduction layer for electronic readout. [PDF p. 3, PDF p. 4]
- **Potential connection (inference):** Utilize the linear dependence of the decay constant on current at θ=30° to establish a tunable gain stage, effectively creating 'physically implementable internal weights' for a trainable spin-wave neural network without relying solely on trained electronic readouts. [PDF p. 3, PDF p. 6]
- **Potential connection (inference):** Utilize the demonstrated relationship between group velocity and decay constant (claim c019) to optimize waveguide geometry for specific frequency bands in a spin-wave neural network, ensuring faster signals do not suffer excessive attenuation before processing. [PDF p. 9]
- **Potential connection (inference):** Apply the findings on static field angle tuning and ellipticity suppression (claims c014, c015) to design bias conditions that minimize nonlinear scattering in patterned YIG waveguides used for signal routing. [PDF p. 7]
- **Potential connection (inference):** Incorporate the temporal window of amplification relative to auto-oscillations (claim c017) into the timing protocols for input encoding in physical reservoir computing architectures. [PDF p. 8]

<!-- paper-survey:88a23e5a08339a4a:end -->

<!-- paper-survey:0d55feba136d0f68:start -->
## Nakajima_2020_Jpn._J._Appl._Phys._59_060501.pdf
<!-- paper-survey:metadata v=4 sha256=bf618d2c819b91d09d20c848326e78d26d8d75160a998ab6b167cc22dddd7d36 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Not verified
- **Authors:** Not verified
- **Journal:** Japanese Journal of Applied Physics [PDF p. 1]
- **Year:** Not verified
- **Volume:** 59 [PDF p. 2]
- **Pages / article:** 060501 [PDF p. 2]
- **DOI:** 10.35848/1347-4065/ab8d4f [PDF p. 2]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** Physical reservoir computing (PRC) exploits the complex dynamics of physical systems as information-processing devices. [PDF p. 2]
- **Objective:** PRC is particularly suited for edge computing where processing occurs at sensors to reduce adaptation delay caused by data transmission overhead. [PDF p. 2]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper explicitly defines Physical Reservoir Computing (PRC) as exploiting complex dynamics of physical systems for edge computing, which directly aligns with Project Goal A (designing YIG-based PRC architectures). The evidence supports the investigation into using YIG dynamical systems for information processing at the sensor level.
- **Potential connection (inference):** Utilize YIG spin-wave systems as edge computing devices to process data locally at sensors, thereby reducing adaptation delays associated with transmitting raw data to central processors. [PDF p. 2]

<!-- paper-survey:0d55feba136d0f68:end -->

<!-- paper-survey:02a71b96a3101e44:start -->
## namiki-2022-reservoir.pdf
<!-- paper-survey:metadata v=4 sha256=9df371a8bd7d503bd85f1552d9c806282e16c790efe3f842645ea02feb863f55 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Experimental Demonstration of High-Performance Physical Reservoir Computing with Nonlinear Interfered Spin Wave Multi-Detection [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** Not verified
- **Volume:** Not verified
- **Pages / article:** Not verified
- **DOI:** Not verified
- **Publication status:** unknown

### Summary

- **Objective:** The study demonstrates a physical reservoir computing system utilizing interfered spin waves in an yttrium iron garnet (YIG) single crystal with multi-antennas for excitation and detection. [PDF p. 2]
- **Objective:** The system is designed to perform hand-written digit recognition, second-order nonlinear dynamical tasks, and nonlinear autoregressive moving average (NARMA) benchmarks. [PDF p. 1, PDF p. 2]
- **Objective:** To demonstrate that a reservoir computing system utilizing interfered spin wave multi-detection achieves superior short-term memory capacity and nonlinearity compared to previous experimental systems. [PDF p. 10, PDF p. 13]
- **Objective:** To evaluate the performance of this system on specific tasks, including NARMA10, second-order nonlinear dynamics, and handwritten digit recognition. [PDF p. 10, PDF p. 13]
- **Methods:** The experimental setup involves a YIG single crystal with coplanar antennas deposited on it, serving as the physical substrate for generating and detecting spin waves. [PDF p. 3]
- **Methods:** Time-series data is input to the reservoir, transformed nonlinearly via spin wave interference and historic effect, and then detected as signals from virtual nodes (neurons). [PDF p. 3]
- **Methods:** Hand-written digits are expressed by combinations of voltage signals with 16 different binary pulsed voltages, which are transformed into 16 different wave forms through the YIG single crystal. [PDF p. 4]
- **Methods:** The system utilizes interfered spin wave multi-detection to extract a variety of signals and demonstrate nonlinearity within a 10 ns time domain. [PDF p. 1, PDF p. 3]
- **Methods:** The study utilizes an interfered spin wave multi-detection configuration within a YIG single crystal reservoir system. [PDF p. 10, PDF p. 11]
- **Methods:** Performance is characterized by Short Term Memory Capacity (CSTM), maximum Lyapunov exponent, and Nonlinear Mean Square Error (NMSE). [PDF p. 10, PDF p. 11, PDF p. 13]
- **Methods:** Specific conditions tested include a magnetic field above 169 mT and an interval length of 10ns. [PDF p. 10]
- **Findings:** The system achieved excellent performance on hand-written digit recognition, second-order nonlinear dynamical tasks, and NARMA benchmarks. [PDF p. 1]
- **Findings:** For the NARMA2 task, the system recorded a normalized mean square error (NMSE) of 1.81 x 10^-2, and for second-order nonlinear dynamical tasks, it recorded an NMSE of 8.37 x 10^-5. [PDF p. 1, PDF p. 2]
- **Findings:** The system achieved a maximum accuracy rate of 89.6% for hand-written digit recognition tasks. [PDF p. 2]
- **Findings:** For the NARMA10 task, the system achieved an NMSE of 2.43 x 10^-1 during the testing phase under a magnetic field of 176 mT and an interval of 20 ns. [PDF p. 8]
- **Findings:** The high performance is attributed to higher nonlinearity and large memory capacity derived from interfered spin wave multi-detection. [PDF p. 1]
- **Findings:** The achieved accuracy rate of 69.59% improved as the number of training samples increased, with the best score being superior to other physical reservoir computing systems like memristors and magnetic devices. [PDF p. 4]
- **Findings:** The study demonstrates that a reservoir computing system utilizing interfered spin wave multi-detection achieves superior performance compared to other experimental systems using spintronics phenomena, specifically achieving an NMSEvar of approximately 3.7 x 10^-1. [PDF p. 10]
- **Findings:** The reservoir system exhibits a fading memory property essential for the task, where the dispersion of induced voltages is based on past input pulses in a 4-bit pulse train. [PDF p. 4]
- **Findings:** The system achieves a short-term memory capacity above 20 steps, significantly exceeding the 8-step memory of previously reported systems without interference and multi-detection. [PDF p. 10]
- **Findings:** The largest measured Short Term Memory Capacity (CSTM) is 26.98 per 100 nodes under specific conditions, which is much larger than values found in other experimental systems. [PDF p. 10, PDF p. 13]
- **Findings:** Condition II exhibits higher nonlinearity due to a larger maximum Lyapunov exponent, indicating a chaotic nature of the interfered spin wave. [PDF p. 11]
- **Findings:** For NARMA10 prediction, the system achieves an NMSE of 2.43 x 10^-1, noted as the lowest value in an experimental spintronic reservoir computing system. [PDF p. 13]
- **Findings:** For NARMA2 prediction, the system records an NMSE of 1.81 x 10^-2, described as dramatically lower than any previously reported reservoir computing system. [PDF p. 13]
- **Findings:** The system achieves a recognition rate of 89.6% for handwritten digits. [PDF p. 13]
- **Findings:** The study concludes that the large CSTM and high ability to map high dimensions are critically important for solving NARMA10 tasks. [PDF p. 10]
- **Findings:** For second-order nonlinear dynamic tasks, the system records an NMSE of 8.37 x 10^-5. [PDF p. 13]
- **Limitations:** There is a tendency where NMSE is lower in stronger magnetic fields and longer intervals, but the NMSE at rest is higher. [PDF p. 8]
- **Limitations:** There is a trade-off relationship between nonlinearity and memory capacity, where high nonlinearity is prioritized for NARMA2 while compatibility with both large CSTM and nonlinearity is required for NARMA10. [PDF p. 11]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper directly addresses Project Goal A (Physical Reservoir Computing) by demonstrating a YIG-based system with multi-antenna excitation/detection that achieves fading memory, nonlinearity via interference, and competitive performance on standard benchmarks (NARMA, digit recognition). It provides specific data on NMSE and accuracy rates under varying magnetic fields and time intervals. Batch 2: The paper directly addresses Project Goal A (Physical Reservoir Computing) by demonstrating a YIG-based system with interfered spin-wave multi-detection that achieves superior short-term memory capacity and nonlinearity. It provides specific benchmark results (NARMA10, NARMA2, handwritten digits) relevant to determining practical computational functions. The evidence covers input/output configurations (multi-detection), physical parameters (magnetic field, interval length), and performance metrics (CSTM, Lyapunov exponent, NMSE).
- **Potential connection (inference):** Implement a Physical Reservoir Computing (PRC) architecture using a YIG single crystal with coplanar antennas to perform nonlinear dynamical tasks like NARMA prediction, leveraging interfered spin waves for high nonlinearity and memory capacity. [PDF p. 1, PDF p. 2, PDF p. 3]
- **Potential connection (inference):** Utilize the system's fading memory property, where induced voltage dispersion depends on past input pulses in a 4-bit pulse train, to process time-series data for tasks requiring temporal context. [PDF p. 4]
- **Potential connection (inference):** Encode input data using combinations of binary pulsed voltages (e.g., 16 different waveforms) transformed into spin waves within the YIG crystal to reconstruct complex patterns like handwritten digits. [PDF p. 3, PDF p. 4]
- **Potential connection (inference):** Benchmark the system against electronic baselines using reported metrics: ~89.6% accuracy for digit recognition and NMSE of 1.81e-2 for NARMA2 tasks. [PDF p. 1, PDF p. 2]
- **Potential connection (inference):** Implement a YIG single crystal reservoir computing architecture using interfered spin-wave multi-detection to achieve short-term memory capacity exceeding 20 steps, surpassing previous experimental limits of ~8 steps. [PDF p. 10]
- **Potential connection (inference):** Design the readout and physical parameters (e.g., magnetic field &gt;169 mT) to maximize Short Term Memory Capacity (CSTM) to approximately 26.98 per 100 nodes for tasks requiring high-dimensional mapping. [PDF p. 10, PDF p. 13]
- **Potential connection (inference):** Optimize the system configuration for NARMA10 prediction tasks by balancing large CSTM with sufficient nonlinearity, targeting an NMSE of 2.43 x 10^-1. [PDF p. 10, PDF p. 13]
- **Potential connection (inference):** Utilize the chaotic nature of interfered spin waves (Condition II) to achieve high nonlinearity required for second-order nonlinear dynamics and NARMA2 tasks, targeting an NMSE of 1.81 x 10^-2. [PDF p. 11, PDF p. 13]
- **Potential connection (inference):** Deploy the system for handwritten digit recognition applications, leveraging the achieved 89.6% recognition rate. [PDF p. 13]

<!-- paper-survey:02a71b96a3101e44:end -->

<!-- paper-survey:d7ce766b87d2557f:start -->
## nature08876.pdf
<!-- paper-survey:metadata v=4 sha256=f0dc1cdf44a5bc5694222cbec4b0da9ae50cb7ca36ffdd54076f8cfffa6e2d8d context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Transmission of electrical signals by spin-wave interconversion in a magnetic insulator [PDF p. 1]
- **Authors:** Not verified
- **Journal:** NATURE [PDF p. 2]
- **Year:** 2010 [PDF p. 1]
- **Volume:** 464 [PDF p. 1]
- **Pages / article:** Not verified
- **DOI:** 10.1038/nature08876 [PDF p. 1]
- **Publication status:** unknown

### Summary

- **Objective:** To demonstrate the generation and detection of spin waves in an insulator using spin-Hall effects. [PDF p. 1]
- **Findings:** A spin wave in an insulator can be generated and detected using spin-Hall effects. [PDF p. 1]
- **Findings:** The spin current carried by spin waves is termed a 'spin-wave spin current'. [PDF p. 1]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper provides fundamental evidence (c001) that spin waves in insulators can be generated and detected via Spin-Hall effects. This directly addresses Project Goal 3.1's investigation of 'Pt/YIG/Pt SHE-input–ISHE-output' proposals and the need to establish input encoding and output readout mechanisms for YIG-based architectures.
- **Potential connection (inference):** Utilize the demonstrated Spin-Hall effect mechanism to design the input transducer (SHE) and output readout (ISHE) layers for a Pt/YIG/Pt architecture, enabling direct electrical interfacing with the YIG spin-wave system. [PDF p. 1]
- **Potential connection (inference):** Apply the concept of 'spin-wave spin current' to model the signal propagation and attenuation characteristics within the YIG delay line component of the physical reservoir computing (PRC) track. [PDF p. 1]

<!-- paper-survey:d7ce766b87d2557f:end -->

<!-- paper-survey:b4f56cbcbd805a19:start -->
## nature23011.pdf
<!-- paper-survey:metadata v=4 sha256=637670ebd1112e6e11090f0116a535bc5d95d81d2c08f3c04ea1450d7d2805c8 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Neuromorphic computing with nanoscale spintronic oscillators [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** Not verified
- **Volume:** Not verified
- **Pages / article:** Not verified
- **DOI:** 10.1038/nature23011letter [PDF p. 1]
- **Publication status:** unknown

### Summary

- **Objective:** To demonstrate experimentally that a nanoscale spintronic oscillator converts magnetization oscillations into voltage oscillations through magneto-resistance. [PDF p. 1]
- **Findings:** Magnetization oscillations are converted into voltage oscillations through magneto-resistance. [PDF p. 1]

### Relevance to the project

- **Assessment:** medium
- **Reason:** Batch 1: The paper provides direct experimental evidence (claim c001) for the ISHE/ISMR readout mechanism (magnetization oscillations to voltage via magneto-resistance), which is explicitly listed as a candidate architecture in Project Goal 3.1. However, the paper lacks data on YIG spin-wave propagation, delay lines, fading memory, or nonlinear dynamics required for the core objectives of Physical Reservoir Computing and Trainable Spin-Wave Neural Networks.
- **Potential connection (inference):** Validate the Pt/YIG/Pt readout architecture proposed in Goal 3.1 by confirming that magnetization oscillations in the YIG layer can be successfully converted into measurable voltage signals via magneto-resistance effects. [PDF p. 1]

<!-- paper-survey:b4f56cbcbd805a19:end -->

<!-- paper-survey:5b8c72fdd1c5792e:start -->
## ncomms5700.pdf
<!-- paper-survey:metadata v=4 sha256=a467747ecf96b4d45d5e61518ddc0e6a3b6f843f8b82dd573341d0042e458cf4 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Magnon transistor for all-magnon data processing [PDF p. 1]
- **Authors:** Not verified
- **Journal:** NATURE COMMUNICATIONS [PDF p. 1]
- **Year:** 2014 [PDF p. 1]
- **Volume:** 5 [PDF p. 1]
- **Pages / article:** 4700 [PDF p. 1]
- **DOI:** 10.1038/ncomms5700 [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** The research aims to develop next-generation information processing systems that utilize quasiparticles like magnons as information carriers to achieve low dissipation, specifically focusing on single-chip all-magnon information systems. [PDF p. 1]
- **Methods:** The study utilizes a three-terminal device fabricated from an electrically insulating magnetic material containing a magnonic crystal to enhance nonlinear magnon-magnon interactions. [PDF p. 1]
- **Methods:** The amplification mechanism relies on a Mach–Zehnder interferometer configuration where a pi phase shift in one arm ensures destructive interference of spin waves at the output, which is modulated by injecting gate magnons into one arm. [PDF p. 5]
- **Findings:** The authors successfully realized a magnon transistor using a magnonic crystal to enhance nonlinear magnon-magnon interactions, achieving magnon-by-magnon control in a three-terminal device fabricated from an electrically insulating magnetic material. [PDF p. 1]
- **Findings:** The study demonstrates that injecting magnons into the gate of the transistor can decrease the density of magnons flowing from the source to the drain by three orders of magnitude. [PDF p. 1]
- **Findings:** The study demonstrates that the suppression of source-to-drain magnon current in a magnonic crystal is minimally dependent on the magnon frequency. [PDF p. 4]
- **Findings:** No shift in the band gap and no effect of a nonlinear decrease of the magnetization is observed when comparing source-to-drain magnon currents with and without gate magnons. [PDF p. 4]
- **Findings:** Magnons with a wavenumber greater than 10^5 rad cm^-1 possess the highest probability to participate in the four-magnon scattering process. [PDF p. 4]
- **Findings:** The study demonstrates that the source-to-drain magnon current is influenced by gate magnons when the normalized gate magnon density nG/nS approaches a value of 0.01. [PDF p. 5]
- **Findings:** A magnonic amplifier based on a Mach–Zehnder interferometer with an embedded magnon transistor achieves a maximum gain (Amax) of 1.8 under the condition where the gate magnon density is higher than the source magnon density. [PDF p. 5]
- **Limitations:** Secondary magnons generated via scattering possess large wavevectors and small group velocities, which prevents them from flowing out of the gate region. [PDF p. 2]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper directly addresses Project Goal A (Physical Reservoir Computing) by demonstrating a YIG-based magnon transistor with controllable internal weights (gate injection), establishing fading memory via delay lines, and providing benchmarks for nonlinear interactions. It also supports Goal B by showing physically implementable architectures (Mach-Zehnder interferometers) where geometry and bias fields determine computation.
- **Potential connection (inference):** Implement a Physical Reservoir Computing (PRC) architecture using the demonstrated magnon transistor as a fixed dynamical system, utilizing the gate injection mechanism to modulate source-to-drain current for trained readout tasks. [PDF p. 1, PDF p. 5]
- **Potential connection (inference):** Design a trainable spin-wave neural network using the Mach-Zehnder interferometer configuration, where destructive interference at the output is modulated by physically adjusting gate magnon density to act as internal weights. [PDF p. 5]
- **Potential connection (inference):** Utilize the frequency-insensitive suppression of magnon current (c005) and high-wavenumber scattering probabilities (c007) to optimize device geometry for specific computational bandwidths without shifting band gaps. [PDF p. 4]

<!-- paper-survey:5b8c72fdd1c5792e:end -->

<!-- paper-survey:ecd937f8fc449e10:start -->
## ncomms6730.pdf
<!-- paper-survey:metadata v=4 sha256=34a136487136153de5fa1cf971fa6a658464ff30e2f09b6d836e2a9e3b6e96dc context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Nonlinear spin-current enhancement enabled by spin-damping tuning [PDF p. 1]
- **Authors:** Not verified
- **Journal:** NATURE COMMUNICATIONS [PDF p. 1]
- **Year:** 2014 [PDF p. 1]
- **Volume:** 5 [PDF p. 1]
- **Pages / article:** 5730 [PDF p. 1]
- **DOI:** 10.1038/ncomms6730 [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** The study demonstrates that enhanced spin-current emission is enabled by spin-damping tuning triggered by the redistribution of magnons. [PDF p. 1]
- **Findings:** The paper demonstrates a nonlinear enhancement of spin conversion that is triggered by scattering processes which conserve the number of magnons. [PDF p. 1]
- **Findings:** The conversion efficiency k is enhanced at low temperatures. [PDF p. 3]
- **Findings:** The conversion efficiency k(f0, T) is defined as the inverse spin Hall voltage divided by the absorbed microwave power. [PDF p. 3]
- **Findings:** In contrast to the behavior at higher frequencies, the relaxation time tau increases as the excitation frequency decreases below the critical frequency. [PDF p. 4]

### Relevance to the project

- **Assessment:** medium
- **Reason:** Batch 1: The paper provides specific evidence regarding spin conversion efficiency in Pt/YIG systems (c003, c004) and nonlinear enhancement mechanisms (c002), which directly addresses the project's interest in Pt/YIG/Pt architectures for input/output transduction. However, the paper focuses on static or low-frequency conversion properties rather than the dynamic reservoir computing tracks (fading memory, driven dynamics) or trainable network geometries required by the primary objectives.
- **Potential connection (inference):** Utilize the observed enhancement of spin-current emission at low temperatures (c003) to optimize the readout sensitivity of Pt/YIG/Pt transducers in cryogenic environments for Project Track A. [PDF p. 3]
- **Potential connection (inference):** Apply the mechanism of nonlinear enhancement triggered by magnon redistribution (c002) to design input encoding schemes that leverage scattering processes for higher efficiency in Pt/YIG interfaces. [PDF p. 1]

<!-- paper-survey:ecd937f8fc449e10:end -->

<!-- paper-survey:d5f9bc14f69cff00:start -->
## nphys3465.pdf
<!-- paper-survey:metadata v=4 sha256=bef15fa3aeb2dee821c5ab2bb1a7595e2b645854084e37c4a32224adff028292 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Long-distance transport of magnon spin information in a magnetic insulator at room temperature [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** Not verified
- **Volume:** Not verified
- **Pages / article:** Not verified
- **DOI:** 10.1038/nphys3465 [PDF p. 1]
- **Publication status:** unknown

### Summary

- **Objective:** To characterize the decay lengths and reciprocity properties of first and second harmonic non-local resistance signals. [PDF p. 4]
- **Methods:** Non-local voltage data was obtained from a device with an injector-detector separation distance of 200 nm and a device length of 12.5 µm, measured at a lock-in frequency f = 5.939 Hz. [PDF p. 4]
- **Methods:** Data points represent the amplitude of angle-dependent voltage obtained by fitting to equation (1), with error bars representing the standard error in the fit. [PDF p. 4]
- **Findings:** The first harmonic non-local resistance decays with a characteristic length λ1ω = 9.4 ± 0.6 µm at distances greater than the decay length, following an A/d dependence at short distances. [PDF p. 4]
- **Findings:** The second harmonic non-local resistance decays with a characteristic length λ2ω = 8.7 ± 0.8 µm. [PDF p. 4]
- **Findings:** For very short distances (d&lt;0.5µm), the second harmonic signal changes sign. [PDF p. 4]
- **Findings:** Reciprocity does not hold for the second harmonic signal, with fitted amplitudes of R2ωV–I = 76.3±0.5 V A−2 and R2ωI–V = 132.8±0.5 V A−2. [PDF p. 4]
- **Limitations:** Data points for the second harmonic signal at injector-detector separations less than 0.5 µm were excluded from the fitting analysis because the signal changes sign in this regime. [PDF p. 4]

### Relevance to the project

- **Assessment:** medium
- **Reason:** Batch 1: The paper provides critical experimental validation for the 'Pt/YIG/Pt' architecture mentioned in Project Goal 3.1 (Track A/B), specifically regarding input/output transduction mechanisms (SHE/ISHE). It quantifies decay lengths and reciprocity properties of non-local resistance signals, which are essential parameters for designing spin-wave delay lines and interferometers. However, the paper focuses on fundamental transport properties at low frequencies (5.939 Hz) rather than the high-frequency spin-wave dynamics or specific computational tasks required for the primary objective.
- **Potential connection (inference):** Use the measured decay lengths (λ1ω = 9.4 µm, λ2ω = 8.7 µm) to define the maximum feasible length of YIG delay lines and waveguide segments before signal attenuation becomes prohibitive for information processing tasks. [PDF p. 4]
- **Potential connection (inference):** Incorporate the non-reciprocal nature of second harmonic signals (R2ωV–I ≠ R2ωI–V) into the design of directional couplers or isolators within the spin-wave neural network architecture to prevent back-propagation noise. [PDF p. 4]
- **Potential connection (inference):** Utilize the identified short-distance regime (d &lt; 0.5 µm) where the second harmonic signal changes sign as a potential mechanism for high-density local sensing or specific logic gate switching conditions in patterned resonators. [PDF p. 4]
- **Potential connection (inference):** Apply the verified device geometry (injector-detector separation 200 nm, length 12.5 µm) as a baseline template for fabricating initial Pt/YIG/Pt transducer prototypes to benchmark against electronic baselines. [PDF p. 4]

<!-- paper-survey:d5f9bc14f69cff00:end -->

<!-- paper-survey:079f8ccf13a2d82a:start -->
## papp-2021-nonlinear-interference.pdf
<!-- paper-survey:metadata v=4 sha256=db46f8e144a41800f0d92e042caad9c3131caefb4ca3beaba8e09834daf0b9b2 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Nanoscale neural network using non-linear spin-wave interference [PDF p. 1]
- **Authors:** Not verified
- **Journal:** NATURE COMMUNICATIONS [PDF p. 1]
- **Year:** 2021 [PDF p. 1]
- **Volume:** 12 [PDF p. 1]
- **Pages / article:** 6422 [PDF p. 1]
- **DOI:** 10.1038/s41467-021-26711-z [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** To investigate the system's response to simultaneous frequency application under linear and nonlinear excitation regimes. [PDF p. 5]
- **Findings:** In the linear regime (1 mT excitation), simultaneous application of two frequencies results in high intensity at both output locations o1 and o2, representing an incorrect training outcome where the system cannot avoid focusing on o1 when it should only focus on o2. [PDF p. 5]
- **Findings:** In nonlinear cases, the wave is focused at o2, but o1 is avoided (correct operation). [PDF p. 5]
- **Findings:** In case of 50 mT excitation, the distinction between correct and incorrect operation is even stronger. [PDF p. 5]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper provides direct evidence regarding the system's response to simultaneous frequency application under linear versus nonlinear regimes (Claim c001). This directly addresses Project Goal 3.1.A (Physical Reservoir Computing) by establishing conditions for 'fading memory' and distinguishing correct from incorrect training outcomes based on excitation strength. It also informs Goal 3.1.B regarding the necessity of nonlinearity for specific computational functions like routing or focusing.
- **Potential connection (inference):** Use nonlinear excitation regimes (e.g., &gt;1 mT) to ensure the YIG system correctly focuses spin waves at a target output while avoiding crosstalk to unintended outputs, validating the 'correct operation' required for trainable architectures. [PDF p. 5]
- **Potential connection (inference):** Establish a threshold for nonlinearity (observed between 1 mT and 50 mT) that separates linear superposition (incorrect training/memory leakage) from nonlinear routing (correct computation), serving as a benchmark for PRC architectures. [PDF p. 5]

<!-- paper-survey:079f8ccf13a2d82a:end -->

<!-- paper-survey:c300b3932a62ad2a:start -->
## Physica Status Solidi b - 2020 - Schmidt - Ultra Thin Films of Yttrium Iron Garnet with Very Low Damping A Review.pdf
<!-- paper-survey:metadata v=4 sha256=d95fee77cc6c497fb4f0701a9fe46907831443b761789cd2b0f9cc7f6cb2e122 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Ultra Thin Films of Yttrium Iron Garnet with Very Low Damping: A Review [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** 2020 [PDF p. 2]
- **Volume:** 7 [PDF p. 2]
- **Pages / article:** 15213951 [PDF p. 2]
- **DOI:** Not verified
- **Publication status:** unknown

### Summary

- **Methods:** FMR detection sensitivity is enhanced by modulating the external magnetic field and using lock-in detection. [PDF p. 4]
- **Methods:** YIG thin films are fabricated via magnetron sputtering and annealing. [PDF p. 10]
- **Findings:** The measured signal from FMR with field modulation corresponds to the derivative of the RF-absorption, leading to extracted linewidths that are typically peak-to-peak (p-p) values rather than half-width at half-maximum (HWHM). [PDF p. 4]
- **Findings:** YIG thin films fabricated via magnetron sputtering and annealing exhibit extremely low damping values, with the best result achieved for a 22 nm thick film having a damping of α ≤ 8.6 × 10⁻⁵. [PDF p. 10]
- **Limitations:** Although magnon lifetime is directly related to damping, the group velocity's dependence on magnetic field, frequency, and k-vector makes extracting the damping itself rather complicated. [PDF p. 3]
- **Limitations:** The propagation length is only of limited use to determine the Gilbert damping. [PDF p. 3]

### Relevance to the project

- **Assessment:** medium
- **Reason:** Batch 1: The paper provides critical material characterization data (low damping in sputtered YIG films) and measurement methodology (FMR linewidth extraction) relevant to the project's goal of designing YIG-based architectures. However, the paper focuses on fundamental material properties and detection techniques rather than the specific architectural designs (PRC vs. trainable networks), transducer comparisons (Pt/YIG/Pt), or simulation benchmarks required by the project goals.
- **Potential connection (inference):** Utilize the reported low damping value (α ≤ 8.6 × 10⁻⁵) for a 22 nm YIG film as a baseline parameter for simulating spin-wave propagation length and memory duration in Physical Reservoir Computing (PRC) architectures. [PDF p. 10]
- **Potential connection (inference):** Apply the FMR detection methodology involving field modulation and lock-in detection to validate readout sensitivity when characterizing the input/output interfaces of Pt/YIG/Pt spin-wave devices. [PDF p. 4]

<!-- paper-survey:c300b3932a62ad2a:end -->

<!-- paper-survey:faf84db387665cd3:start -->
## PhysRevApplied.13.034057.pdf
<!-- paper-survey:metadata v=4 sha256=b5841f667e4a3b8949533a98e6825aea1b6d6dba3fd907d654ea9bd0f1db9793 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Reservoir Computing Using a Spin-Wave Delay-Line Active-Ring Resonator Based on Yttrium-Iron-Garnet Film [PDF p. 1]
- **Authors:** Not verified
- **Journal:** PHYSICAL REVIEW APPLIED [PDF p. 1]
- **Year:** 2020 [PDF p. 1]
- **Volume:** 13 [PDF p. 1]
- **Pages / article:** 034057 [PDF p. 1]
- **DOI:** 10.1103/physrevapplied.13.034057 [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** The paper demonstrates the use of propagating spin waves to implement a reservoir-computing architecture using an active-ring resonator with a magnetic thin-film delay line and integrated feedback loop. [PDF p. 1]
- **Methods:** Input data is injected into the active-ring resonator via electric control of feedback gain, while a microwave diode is used to read out the amplitude of circulating spin waves. [PDF p. 1]
- **Findings:** The proposed system exhibits strong nonlinearity and delayed response, which are identified as two important properties required for effective reservoir-computing implementation. [PDF p. 1]
- **Findings:** The suitability of the architecture for processing time-series data is evaluated using two baseline tasks: short-term memory and parity-check tasks. [PDF p. 1]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper directly addresses Project Goal A (Physical Reservoir Computing) by demonstrating a YIG-based active-ring resonator with a delay line and feedback loop. It provides specific evidence on input encoding (feedback gain control), readout methods (microwave diode), and key physical properties (nonlinearity, delayed response) required for PRC. It also validates the architecture against time-series tasks (memory, parity-check), aligning with the goal of determining practical computational functions.
- **Potential connection (inference):** Implement a Physical Reservoir Computing (PRC) architecture using an active-ring resonator with a magnetic thin-film delay line and integrated feedback loop to process time-series data. [PDF p. 1]
- **Potential connection (inference):** Utilize electric control of feedback gain as the input encoding mechanism for the spin-wave system. [PDF p. 1]
- **Potential connection (inference):** Employ a microwave diode to read out the amplitude of circulating spin waves for output extraction. [PDF p. 1]
- **Potential connection (inference):** Leverage the system's inherent strong nonlinearity and delayed response as critical features for effective reservoir computing performance. [PDF p. 1]
- **Potential connection (inference):** Evaluate the designed architecture using short-term memory and parity-check tasks to benchmark its suitability for time-series processing. [PDF p. 1]

<!-- paper-survey:faf84db387665cd3:end -->

<!-- paper-survey:5f8c2b79e1a05f0a:start -->
## PhysRevApplied.20.044057.pdf
<!-- paper-survey:metadata v=4 sha256=8797bfdcbb9fe69d6f0e500a24b8de65bb3b4d9922e7424c83e1970390eca3e1 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Spatial analysis of physical reservoir computers [PDF p. 1]
- **Authors:** Not verified
- **Journal:** PHYSICAL REVIEW APPLIED [PDF p. 1]
- **Year:** 2023 [PDF p. 1]
- **Volume:** 20 [PDF p. 1]
- **Pages / article:** 044057 [PDF p. 1]
- **DOI:** 10.1103/physrevapplied.20.044057 [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** The paper presents task-agnostic spatial measures to locally measure nonlinearity and memory in physical reservoir computers. [PDF p. 1]
- **Findings:** The proposed metrics allow for resolving nonlinearity and memory spatially and in parallel from a single input signal. [PDF p. 1]
- **Findings:** The study demonstrates the natural trade-off between memory capacity and nonlinearity in the reservoir's behavior. [PDF p. 1]
- **Findings:** Balancing memory and nonlinearity in a reservoir improves its performance for specific tasks. [PDF p. 1]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper provides task-agnostic spatial metrics to measure nonlinearity and memory in physical reservoir computers (PRC), which directly addresses Project Goal A's requirement to establish fading memory, accessible dynamical states, and nonlinearity in driven YIG systems. The evidence regarding the trade-off between memory capacity and nonlinearity is critical for optimizing YIG-based architectures before complex network design.
- **Potential connection (inference):** Apply the proposed spatial measures to locally quantify nonlinearity and memory within a simulated or fabricated YIG spin-wave delay line, enabling efficient parameter searches for optimal damping and bias fields without needing task-specific training data first. [PDF p. 1]
- **Potential connection (inference):** Utilize the demonstrated trade-off between memory capacity and nonlinearity to tune YIG device parameters (e.g., via field magnitude or geometry) to balance these properties for specific computational tasks, thereby improving overall reservoir performance as suggested by the study. [PDF p. 1]
- **Potential connection (inference):** Use the task-agnostic metrics to benchmark YIG-based PRC architectures against electronic baselines, specifically evaluating how well the internal physics of the YIG system supports the required computational functions before implementing complex trainable networks. [PDF p. 1]

<!-- paper-survey:5f8c2b79e1a05f0a:end -->

<!-- paper-survey:4139291fdc228553:start -->
## PhysRevApplied.23.054087.pdf
<!-- paper-survey:metadata v=4 sha256=7e795bc2be590d6b867d04ec788f17c8d6d77949e903bdcda1a2a4c909f0d271 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Benchmarking a magnon-scattering reservoir with modal and temporal multiplexing [PDF p. 1]
- **Authors:** Not verified
- **Journal:** PHYSICAL REVIEW APPLIED [PDF p. 1]
- **Year:** 2025 [PDF p. 1]
- **Volume:** 23 [PDF p. 1]
- **Pages / article:** 054087 [PDF p. 1]
- **DOI:** 10.1103/physrevapplied.23.054087 [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** The study tests a magnon-scattering reservoir in a single magnetic disk in the vortex state against short-term memory and parity-check tasks. [PDF p. 1]
- **Methods:** The evolution of the reservoir's spectral response is measured using time-resolved Brillouin light scattering microscopy with random binary inputs encoded in microwave pulses. [PDF p. 1]
- **Findings:** The memory and nonlinear transformation capability do not depend on the chosen readout scheme (time-averaged frequency spectra or temporal multiplexing) provided the output space dimension is large enough. [PDF p. 1]
- **Findings:** The reservoir's capacity is determined solely by the nonlinear magnons in the physical system rather than the readout method. [PDF p. 1]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper directly addresses Project Goal A (Physical Reservoir Computing) by validating a YIG-based vortex state disk as a magnon-scattering reservoir. It provides specific evidence regarding fading memory, nonlinear transformation capabilities independent of readout schemes, and the role of internal nonlinearity versus readout electronics, which aligns with the objective to determine when such architectures offer practical computational functions.
- **Potential connection (inference):** Utilize a single YIG disk in a vortex state as a physical reservoir computing node for short-term memory and parity-check tasks, relying on intrinsic magnon-magnon interactions rather than complex readout electronics. [PDF p. 1]
- **Potential connection (inference):** Design readout systems (e.g., time-averaged frequency spectra or temporal multiplexing) knowing that performance is robust provided the output space dimension captures nonlinear features, simplifying the electronic interface design. [PDF p. 1]
- **Potential connection (inference):** Focus optimization efforts on enhancing internal magnon nonlinearity (e.g., via geometry or bias fields) rather than improving readout bandwidth, as the reservoir capacity is determined by the physical system's nonlinear dynamics. [PDF p. 1]

<!-- paper-survey:4139291fdc228553:end -->

<!-- paper-survey:da0c488a696ee492:start -->
## PhysRevB.103.214425.pdf
<!-- paper-survey:metadata v=4 sha256=b9057312c11fa577372dd01be5d54360ec02c6570882656694864fbeb5af9254 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Electrically induced strong modulation of magnon transport in ultrathin magnetic insulator ﬁlms [PDF p. 1]
- **Authors:** Not verified
- **Journal:** PHYSICAL REVIEW B [PDF p. 1]
- **Year:** 2021 [PDF p. 1]
- **Volume:** 103 [PDF p. 1]
- **Pages / article:** 214425 [PDF p. 1]
- **DOI:** 10.1103/physrevb.103.214425 [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** The study reports nonlinear modulation effects in yttrium iron garnet (YIG) films. [PDF p. 1]
- **Objective:** The research investigates a transistor structure fabricated on a YIG film to analyze magnon diffusion and injection efficiencies. [PDF p. 6, PDF p. 8]
- **Methods:** Measurements were performed on 10 nm thick YIG films and a transistor structure with a 7.9 nm thick YIG film. [PDF p. 1, PDF p. 8]
- **Methods:** The injector/modulator/detector Pt strips geometry consists of lengths of 20/25/20 μm, widths of 0.4/0.4/0.4 μm, a Pt thickness of 8 nm, an IAC of 200 μA, a IDC range of –1.75∼1.75 mA, and a distance between centers of Pt of 1.5 μm. [PDF p. 8]
- **Methods:** Second-harmonic nonlocal resistance (R2ωnl) and first-harmonic nonlocal resistances (R1ωnl) were measured as functions of magnetic field angle and dc gate current. [PDF p. 2, PDF p. 3]
- **Findings:** The modulation efficiency exceeds 40% per mA of current in 10 nm thick YIG films. [PDF p. 1]
- **Findings:** The second-harmonic nonlocal resistance for the 10 nm YIG film is measured as 0.09 MVA⁻² m⁻¹, significantly lower than the 1.35 MVA⁻² m⁻¹ observed in the 210 nm film. [PDF p. 2]
- **Findings:** The first-harmonic nonlocal resistances are described by a trigonometric function of the magnetic field angle α, specifically proportional to cos²α. [PDF p. 3]
- **Findings:** For currents below a threshold of approximately 400 μA, the first-harmonic nonlocal resistances follow a parabolic function of the dc gate current IDC. [PDF p. 3]
- **Findings:** In the modulator/injector/detector geometry, magnon diffusion from a wider injector leads to significant loss of dc-injected magnon density in the source-drain channel compared to the center gate configuration. [PDF p. 6]
- **Findings:** For Device 2 (800-nm wide modulator), the nonlocal resistance deviates from the simple magnon conductivity model at a current of 1 mA and starts to decrease at 1 mA. [PDF p. 6]
- **Findings:** For Device 3 (1200 nm wide modulator), the nonlocal resistance deviates from the simple magnon conductivity model at a current density of 0.6 × 10^11 A/m^2 and starts to decrease at 1.2 × 10^11 A/m^2. [PDF p. 6]
- **Findings:** The study investigates a transistor structure fabricated on a YIG film with a thickness of 7.9 nm and a damping parameter of αG = 6.3 × 10−4. [PDF p. 8]

### Relevance to the project

- **Assessment:** medium
- **Reason:** Batch 1: The paper provides specific experimental data on nonlinear modulation efficiency, nonlocal resistance dependencies on magnetic field angle and current, and device geometry parameters for YIG films of varying thicknesses (7.9 nm to 210 nm). This evidence directly addresses Project Goal A (Physical Reservoir Computing) by quantifying input/output transduction efficiencies (c001, c002, c003, c004) and memory-related diffusion losses (c005). However, the paper focuses on DC transistor structures and static nonlocal resistance rather than AC spin-wave propagation, interference networks, or temporal fading memory required for full Goal B (Trainable Spin-Wave Neural Networks). The lack of frequency-domain data limits its direct applicability to wave-based architectures.
- **Potential connection (inference):** Utilize the reported nonlinear modulation efficiency (&gt;40%/mA) in 10 nm YIG films (c001) to benchmark the input/output transduction layer for a Physical Reservoir Computing architecture, establishing the baseline signal-to-noise ratio for electronic readout. [PDF p. 1]
- **Potential connection (inference):** Apply the trigonometric dependence of first-harmonic nonlocal resistance on magnetic field angle (c003) to design tunable input encoding schemes where the magnetic field orientation controls signal injection efficiency in a reservoir node. [PDF p. 3]
- **Potential connection (inference):** Incorporate the measured magnon diffusion loss in wider injector geometries (c005) into simulation models for PRC to predict effective fading memory windows and optimize source-drain channel dimensions to minimize density loss. [PDF p. 6]
- **Potential connection (inference):** Use the specific Pt strip geometry parameters (lengths, widths, thickness, spacing) from c009 as a verified fabrication baseline for constructing the injector/modulator/detector stack in YIG-based prototypes. [PDF p. 8]

<!-- paper-survey:da0c488a696ee492:end -->

<!-- paper-survey:9196a680ab3539e1:start -->
## PhysRevB.94.014412.pdf
<!-- paper-survey:metadata v=4 sha256=d4c473fbc461970f44b72c647cfcf001045036c40fb69c3654ac487a8965c5ba context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Magnon spin transport driven by the magnon chemical potential in a magnetic insulator [PDF p. 1]
- **Authors:** Not verified
- **Journal:** PHYSICAL REVIEW B [PDF p. 1]
- **Year:** 2016 [PDF p. 1]
- **Volume:** 94 [PDF p. 1]
- **Pages / article:** 014412 [PDF p. 1]
- **DOI:** 10.1103/physrevb.94.014412 [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** To investigate long-range magnon spin transport in yttrium iron garnet (YIG) at room temperature and determine the dominant mechanisms. [PDF p. 1]
- **Methods:** The study compares theoretical model results with recent experiments on YIG with Pt contacts to extract magnon spin conductivity. [PDF p. 1]
- **Methods:** The calculated results for the spin Seebeck coefficient are compared against previously published experimental data. [PDF p. 1]
- **Findings:** For yttrium iron garnet (YIG) at room temperature, long-range magnon spin transport is dominated by the magnon chemical potential. [PDF p. 1]
- **Findings:** By comparing the model's results with recent experiments on YIG with Pt contacts, the authors extract a magnon spin conductivity of σm = 5 × 10^5 S/m. [PDF p. 1]
- **Findings:** The calculated results for the spin Seebeck coefficient in YIG are found to agree with previously published experimental data. [PDF p. 1]
- **Findings:** The paper defines specific dimensionless numbers alpha_mu and alpha_T relating various relaxation lengths to the magnon spin diffusion length, with expressions involving Riemann zeta functions of fractional arguments. [PDF p. 5]
- **Limitations:** The thermal model presented in the paper is only valid for sample thicknesses d that are smaller than the magnon-phonon relaxation length ℓmp. [PDF p. 11]
- **Limitations:** The paper argues that requiring a magnon-phonon relaxation length ℓmp of approximately 10 μm while maintaining a magnon thermal conductivity κm of approximately 1 W/(mK) is inconsistent with experimental observations and theoretical constraints. [PDF p. 11]

### Relevance to the project

- **Assessment:** medium
- **Reason:** Batch 1: The paper provides fundamental physical parameters (magnon spin conductivity, chemical potential dominance) and validates a thermal model for YIG at room temperature. This evidence supports the 'Physical reservoir computing' track by defining material limits and transport mechanisms. However, the paper lacks specific data on nonlinear dynamics, fading memory timescales, or trained readout architectures required for the full project scope.
- **Potential connection (inference):** Use the extracted magnon spin conductivity (σm = 5 × 10^5 S/m) to benchmark simulation models of YIG delay lines and estimate signal attenuation in proposed waveguide architectures. [PDF p. 1]
- **Potential connection (inference):** Apply the finding that long-range transport is dominated by magnon chemical potential to simplify input encoding models for spin-wave networks, treating the chemical potential as the primary carrier of information rather than thermal gradients alone. [PDF p. 1]
- **Potential connection (inference):** Incorporate the defined dimensionless numbers (alpha_mu, alpha_T) into simulation parameters to accurately model relaxation lengths and distinguish between magnon-phonon coupling regimes in device design. [PDF p. 5]

<!-- paper-survey:9196a680ab3539e1:end -->

<!-- paper-survey:46db5cbd32e02d73:start -->
## PhysRevLett.111.217204.pdf
<!-- paper-survey:metadata v=4 sha256=70e0319a9bdfebbc6cd184d690b9b0a04027075b905ac9f5b63c26895cffc8bc context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Detection of Microwave Spin Pumping Using the Inverse Spin Hall Effect [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** 2013 [PDF p. 1]
- **Volume:** 111 [PDF p. 1]
- **Pages / article:** 217204 [PDF p. 1]
- **DOI:** 10.1103/physrevlett.111.217204 [PDF p. 1]
- **Publication status:** unknown

### Summary

- **Objective:** The study reports the electrical detection of the dynamical part of the spin-pumping current emitted during ferromagnetic resonance using inverse spin Hall effect methods on a YIG/Pt bilayer. [PDF p. 1]
- **Methods:** To avoid measuring parasitic eddy currents induced at the microwave source frequency, the researchers induce a resonance at half the frequency using parametric excitation in the parallel geometry to directly detect the microwave component of the inverse spin Hall effect voltage. [PDF p. 1]
- **Findings:** The instantaneous charge current flowing from YIG to Pt is given by Jc = (2e/@) * SH * y * Js, where SH is the spin Hall angle in Pt and y is the unit vector perpendicular to the interface. [PDF p. 2]

### Relevance to the project

- **Assessment:** medium
- **Reason:** Batch 1: The paper provides foundational evidence for the Pt/YIG/Pt architecture mentioned in Project Goal A (Physical Reservoir Computing) and Goal B (Trainable networks), specifically regarding input/output transduction via the Inverse Spin Hall Effect (ISHE). However, the paper focuses on detecting dynamical spin-pumping currents during ferromagnetic resonance rather than demonstrating information processing, memory effects, or trainable network geometries required by the project goals. The evidence supports the feasibility of the readout mechanism but lacks data on fading memory, nonlinear dynamics, or computational benchmarks.
- **Potential connection (inference):** Utilize the YIG/Pt bilayer interface described in claim c001 as a candidate architecture for ISHE-based output readout in spin-wave computing devices. [PDF p. 1]
- **Potential connection (inference):** Apply the parametric excitation technique from claim c002 to isolate microwave components of spin currents, potentially aiding in signal-to-noise optimization for input encoding or readout in noisy environments. [PDF p. 1]
- **Potential connection (inference):** Model the instantaneous charge current relationship defined in claim c003 to calibrate the efficiency of spin-to-charge conversion in simulation benchmarks for YIG-based processors. [PDF p. 2]

<!-- paper-survey:46db5cbd32e02d73:end -->

<!-- paper-survey:fb22eba3fd53152e:start -->
## PhysRevLett.120.097702.pdf
<!-- paper-survey:metadata v=4 sha256=700915bdae061a27ef1c2e7dd8974420fb87e4135822ce4cd9b083a2ca582b94 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Spin-Current-Controlled Modulation of the Magnon Spin Conductance in a Three-Terminal Magnon Transistor [PDF p. 1]
- **Authors:** Not verified
- **Journal:** PHYSICAL REVIEW LETTERS [PDF p. 1]
- **Year:** 2018 [PDF p. 1]
- **Volume:** 120 [PDF p. 1]
- **Pages / article:** 097702 [PDF p. 1]
- **DOI:** 10.1103/physrevlett.120.097702 [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** The study demonstrates a method for modulating the diffusive transport of thermal magnons in an yttrium iron garnet channel by altering the magnon chemical potential via spin Hall injection from a third modulator electrode. [PDF p. 1]
- **Methods:** The research utilizes a yttrium iron garnet channel situated between injector and detector contacts, employing a third modulator electrode for spin Hall injection of magnons. [PDF p. 1]
- **Methods:** Finite element modeling is used to analyze the system's performance and potential improvements. [PDF p. 1]
- **Findings:** The magnon spin conductance of the channel is altered by increasing or decreasing the magnon chemical potential via spin Hall injection of magnons by a third modulator electrode. [PDF p. 1]
- **Limitations:** The current modulation efficiency is limited, though finite element modeling suggests it could be increased to well above 10%/mA by reducing the thickness of the channel. [PDF p. 1]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper directly addresses Project Goal A (Physical Reservoir Computing) and the initial milestone regarding YIG delay lines. It provides a specific mechanism (third modulator electrode via Spin Hall Effect) to control magnon chemical potential, which is essential for defining 'physically controllable parameters' in the architecture. The evidence supports investigating input encoding and state modulation in YIG channels.
- **Potential connection (inference):** Implement a third modulator electrode in a YIG delay line architecture to actively tune the magnon chemical potential, enabling dynamic control of signal attenuation or gain within the reservoir nodes. [PDF p. 1]
- **Potential connection (inference):** Utilize finite element modeling (FEM) as a primary design tool to optimize channel thickness for target modulation efficiencies (&gt;10%/mA), addressing fabrication tolerance and performance benchmarks before physical realization. [PDF p. 1]

<!-- paper-survey:fb22eba3fd53152e:end -->

<!-- paper-survey:59b90d73f5a72d9d:start -->
## PhysRevLett.123.257201.pdf
<!-- paper-survey:metadata v=4 sha256=a67dade6244377632ad8a06106806cf761632987754f3b26a1f30b97bc63a697 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Spin Transport in a Magnetic Insulator with Zero Effective Damping [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** Not verified
- **Volume:** Not verified
- **Pages / article:** Not verified
- **DOI:** 10.1103/physrevlett.123.257201 [PDF p. 1]
- **Publication status:** unknown

### Summary

- **Objective:** To experimentally observe magnon mediated transport of spin momentum through a thin yttrium iron garnet film with controlled magnetic damping. [PDF p. 1]
- **Findings:** Magnon mediated transport of spin (angular) momentum was observed through a 13.4-nm thin yttrium iron garnet film where magnetic damping is fully controlled via spin-orbit torque. [PDF p. 1]
- **Findings:** Above a critical spin-orbit torque threshold, the fully compensated damping results in an increase of magnon conductivity by almost two orders of magnitude. [PDF p. 1]

### Relevance to the project

- **Assessment:** medium
- **Reason:** Batch 1: The paper provides foundational evidence regarding spin-momentum transport and conductivity enhancement in YIG films via spin-orbit torque (claims c001, c002). This directly addresses Project Goal 3.1's interest in Pt/YIG/Pt architectures and the manipulation of damping parameters. However, the paper focuses on fundamental transport properties rather than the specific computational architectures (Physical Reservoir Computing or Trainable Spin-Wave Neural Networks), delay line modeling, or benchmarking against electronic baselines required by the project objectives.
- **Potential connection (inference):** Utilize the demonstrated ability to control magnetic damping via spin-orbit torque to optimize YIG film parameters for low-loss spin-wave propagation in proposed delay lines or interferometers. [PDF p. 1]
- **Potential connection (inference):** Leverage the observed increase in magnon conductivity above a critical torque threshold to design high-efficiency input/output transducers (e.g., Pt/YIG/Pt stacks) for spin-wave information processing. [PDF p. 1]

<!-- paper-survey:59b90d73f5a72d9d:end -->

<!-- paper-survey:bd4a837baf0e8cb4:start -->
## PhysRevResearch.2.023389.pdf
<!-- paper-survey:metadata v=4 sha256=2e6fdde085147f9039a86bbff87606cc7c65d501a0def0769e0cd21f821634bd context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Periodic structure of memory function in spintronics reservoir with feedback current [PDF p. 1]
- **Authors:** Not verified
- **Journal:** PHYSICAL REVIEW RESEARCH [PDF p. 1]
- **Year:** 2020 [PDF p. 1]
- **Volume:** 2 [PDF p. 1]
- **Pages / article:** 023389 [PDF p. 1]
- **DOI:** 10.1103/physrevresearch.2.023389 [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** The study clarifies that the feedback effect in a spintronics reservoir does not always enhance the memory function. [PDF p. 1]
- **Findings:** The memory function becomes large when the delay time of the feedback current is not an integral multiple of the pulse width. [PDF p. 1]
- **Findings:** The memory function remains small when the delay time is an integral multiple of the pulse width. [PDF p. 1]
- **Findings:** A periodic behavior for the short-term memory capacity is observed with respect to the delay time. [PDF p. 1]
- **Findings:** This phenomenon of periodic behavior is attributed to correlations between virtual neurons via the feedback current. [PDF p. 1]
- **Findings:** The short-term memory capacity of an echo-state network with Nnode = 5 nodes is approximately 2.2. [PDF p. 8]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper provides critical evidence regarding the conditions under which feedback enhances or degrades memory in spintronics reservoirs (c001, c002). This directly addresses Project Goal A's objective to establish fading memory and accessible dynamical states in driven YIG systems. The findings on periodic behavior relative to delay times offer specific design constraints for physical reservoir computing architectures.
- **Potential connection (inference):** Design the feedback loop timing in a YIG-based Physical Reservoir Computing (PRC) architecture such that the delay time is not an integral multiple of the pulse width to maximize the memory function and short-term memory capacity. [PDF p. 1]
- **Potential connection (inference):** Utilize the observed periodic behavior in memory capacity as a diagnostic tool to tune virtual neuron correlations via feedback current, ensuring the system operates within high-memory-capacity regimes for specific computational tasks. [PDF p. 1]

<!-- paper-survey:bd4a837baf0e8cb4:end -->

<!-- paper-survey:16966776e3318486:start -->
## PhysRevResearch.2.043303.pdf
<!-- paper-survey:metadata v=4 sha256=bc0bdc834fbc650a990597919851f10e8e91b1e314cea5d68e50e9fed583f40c context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Input-driven bifurcations and information processing capacity in spintronics reservoirs [PDF p. 1]
- **Authors:** Not verified
- **Journal:** PHYSICAL REVIEW RESEARCH [PDF p. 1]
- **Year:** 2020 [PDF p. 1]
- **Volume:** 2 [PDF p. 1]
- **Pages / article:** 043303 [PDF p. 1]
- **DOI:** 10.1103/physrevresearch.2.043303 [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** To investigate how increasing the strength of input signals to a spintronics reservoir induces bifurcations between order and chaos, and to assess their impact on information processing capacity. [PDF p. 1]
- **Methods:** The study numerically solves the Landau-Lifshitz-Gilbert (LLG) equation using the fourth-order Runge-Kutta method to simulate spin-transfer oscillator dynamics under various input conditions. [PDF p. 2]
- **Findings:** Two types of bifurcation, from order to chaos and from chaos to order, can be induced by increasing the strength of input signals to the spintronics reservoir. [PDF p. 1]
- **Findings:** The information processing capacity of the spintronics reservoir changes drastically according to these bifurcations. [PDF p. 1]
- **Findings:** Numerical experiments demonstrate the significant contributions of input-induced diversity in magnetization dynamics through a real-world sensor emulation task. [PDF p. 1]
- **Findings:** Modulating input settings can generate a diverse repertoire of magnetization dynamics without tuning the physical platform itself. [PDF p. 1]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper directly addresses Project Goal A (Physical Reservoir Computing) by demonstrating how input signal strength induces bifurcations between order and chaos in a spintronics reservoir, which drastically alters information processing capacity. This provides critical evidence for establishing fading memory and accessible dynamical states in YIG-based systems without requiring physical parameter tuning. The methodology (LLG simulation via Runge-Kutta) aligns with the project's requirement to use simulations for transparent benchmarks.
- **Potential connection (inference):** Utilize input signal modulation as a primary control mechanism to switch the YIG reservoir between ordered and chaotic regimes, thereby dynamically adjusting computational capacity for specific tasks without altering device geometry or bias fields. [PDF p. 1]
- **Potential connection (inference):** Design benchmarking protocols that measure information processing capacity as a function of input-induced bifurcation states to define the operational boundaries of the Physical Reservoir Computing (PRC) track. [PDF p. 1]
- **Potential connection (inference):** Implement numerical simulations solving the LLG equation with fourth-order Runge-Kutta to predict magnetization dynamics diversity before fabricating complex branched or interferometer-based YIG networks. [PDF p. 1, PDF p. 2]

<!-- paper-survey:16966776e3318486:end -->

<!-- paper-survey:987f754d9420f46d:start -->
## Reservoir_Computing_With_Spin_Waves_Excited_in_a_Garnet_Film.pdf
<!-- paper-survey:metadata v=4 sha256=f81ad42b37d63bc0f1dc03ff9d146f19daa9bb86d50d560af92382c2bb987329 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Reservoir Computing With Spin Waves Excited in a Garnet Film [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** Not verified
- **Volume:** Not verified
- **Pages / article:** Not verified
- **DOI:** Not verified
- **Publication status:** unknown

### Summary

- **Objective:** The paper proposes a reservoir computing device utilizing spin waves propagating in a garnet film equipped with multiple input/output electrodes to enhance energy efficiency and high-speed machine learning. [PDF p. 1]
- **Methods:** The study investigates a feasible device structure with practical physical parameters using micromagnetic numerical analysis to show the detailed characteristics of forward volume magnetostatic spin waves. [PDF p. 1]
- **Findings:** The research demonstrates high generalization ability in estimating input-signal parameters using a spin-wave-based reservoir computing device. [PDF p. 1]
- **Findings:** The study finds that hysteresis characteristics and nonlinear interference of asymmetrically propagating spin waves advantageously realize high diversity in time-sequential signals for effective learning. [PDF p. 1]
- **Findings:** The study demonstrates that a spin-wave-based physical reservoir is suitable for machine-learning pattern recognition, exhibiting good generalization characteristics. The estimated values of the input signal parameter X are very close to the actual values for both training and testing datasets. [PDF p. 6]
- **Findings:** The low testing error indicates that the spin-wave-based reservoir computing with the optimized weight matrix W has a generalization ability to estimate unknown X values in the input signal from the spin wave motions. [PDF p. 6]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper directly addresses Project Goal A (Physical Reservoir Computing) by proposing a YIG-based device with multiple I/O electrodes for energy-efficient machine learning. It provides micromagnetic simulation evidence (c002) regarding spin-wave propagation characteristics, which aligns with the project's need to model delay lines and establish memory/attenuation properties before complex network design. The findings on hysteresis and nonlinear interference (c004) support the investigation into accessible dynamical states required for PRC.
- **Potential connection (inference):** Utilize the demonstrated high generalization ability of spin-wave reservoirs to estimate input signal parameters, validating the architecture for pattern recognition tasks defined in the project scope. [PDF p. 1, PDF p. 6]
- **Potential connection (inference):** Leverage asymmetric propagation and nonlinear interference mechanisms identified in the study to engineer high diversity in time-sequential signals within the YIG dynamical system. [PDF p. 1]
- **Potential connection (inference):** Apply micromagnetic numerical analysis methods described to model a single YIG spin-wave delay line, establishing propagation, delay, and attenuation metrics as an initial milestone. [PDF p. 1]

<!-- paper-survey:987f754d9420f46d:end -->

<!-- paper-survey:c1a465594a8eb375:start -->
## s41467-021-20968-0.pdf
<!-- paper-survey:metadata v=4 sha256=178061eaee091a7e39924860788100abcb45a6e8873ec56bc7df0b6cc56dd8b5 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Real-time Hall-effect detection of current-induced magnetization dynamics in ferrimagnets [PDF p. 1]
- **Authors:** Not verified
- **Journal:** NATURE COMMUNICATIONS [PDF p. 1]
- **Year:** 2021 [PDF p. 1]
- **Volume:** 12 [PDF p. 1]
- **Pages / article:** 656 [PDF p. 1]
- **DOI:** 10.1038/s41467-021-20968-0 [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** The study employs a time-resolved Hall-effect measurement setup to analyze current propagation and switching dynamics in Pt/GdFeCo dots. [PDF p. 3, PDF p. 4]
- **Methods:** A time-resolved Hall-effect measurement setup is used where a single pulse with amplitude VP causes current shunting in the transverse sensing line, while two pulses with opposite polarity meeting at the center impose a virtual ground to force current propagation along the main channel. [PDF p. 3]
- **Methods:** To analyze switching dynamics, each single-shot trace was fitted with a piecewise linear function to define t0 as the duration of the initial quiescent phase, while the average of multiple traces was fitted with a cumulative Gaussian function. [PDF p. 4]
- **Findings:** For Pt/GdFeCo dots subjected to 20-ns-long voltage pulses with an amplitude of 1.4 V at an in-plane magnetic field of 125 mT, the corresponding current density in the Pt layer is approximately 5.2 × 10^11 A m^-2. [PDF p. 4]

### Relevance to the project

- **Assessment:** low
- **Reason:** Batch 1: The provided paper focuses on current propagation and switching dynamics in Pt/GdFeCo dots using time-resolved Hall-effect measurements. The project goals specifically target YIG-based spin-wave architectures, including Physical Reservoir Computing (PRC) and Trainable Spin-Wave Neural Networks within YIG films. While the paper discusses Pt layers (relevant to SHE/ISHE concepts mentioned in the goals), it lacks any evidence regarding YIG materials, spin-wave propagation, magnonic interference, or the specific computational architectures (delay lines, interferometers) defined in the project scope.

<!-- paper-survey:c1a465594a8eb375:end -->

<!-- paper-survey:ac97b3c714cdd07c:start -->
## s41563-022-01369-0.pdf
<!-- paper-survey:metadata v=4 sha256=a6a054fcd32904241295cf7c2a29aa02bbbbf070c60de258b111b86955e8ffb7 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Giant magnon spin conductivity in ultrathin yttrium iron garnet films [PDF p. 1]
- **Authors:** Not verified
- **Journal:** nature materials [PDF p. 1]
- **Year:** 2022 [PDF p. 1]
- **Volume:** 21 [PDF p. 1]
- **Pages / article:** 1352–1356 [PDF p. 1]
- **DOI:** 10.1038/s41563-022-01369-0 [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** The study reports a giant magnon spin conductivity in yttrium iron garnet (YIG) films with thicknesses down to 3.7 nm, observing a transition from three-dimensional to two-dimensional magnon transport as the number of occupied subbands is reduced. [PDF p. 1]
- **Findings:** A two-dimensional magnon spin conductivity of approximately 1 S is extracted at room temperature, which is comparable to the electronic conductivity of high-mobility two-dimensional electron gas in GaAs quantum wells at millikelvin temperatures. [PDF p. 1]
- **Findings:** For a YIG film thickness of 3.7 nm, only three approximately two-dimensional subbands are occupied at room temperature. [PDF p. 4]

### Relevance to the project

- **Assessment:** medium
- **Reason:** Batch 1: The paper provides critical material property data (2D magnon conductivity and subband occupation in ultra-thin YIG) relevant to the 'Physical reservoir computing' track, specifically regarding device scaling and thermal performance. However, it lacks evidence on nonlinear dynamics, fading memory, or specific input/output transduction architectures (like Pt/YIG/Pt SHE), which are central to the project's computational goals.
- **Potential connection (inference):** Utilize the reported 2D magnon spin conductivity (~1 S) and subband occupation data to validate simulation models for ultra-thin YIG delay lines, ensuring designs account for quantum confinement effects at thicknesses near 3.7 nm before scaling to complex networks. [PDF p. 1, PDF p. 4]
- **Potential connection (inference):** Benchmark the thermal stability of proposed spin-wave architectures by comparing the room-temperature operation of the ultra-thin YIG films against electronic baselines, using the extracted conductivity values to estimate signal-to-noise ratios in high-frequency regimes. [PDF p. 1]

<!-- paper-survey:ac97b3c714cdd07c:end -->

<!-- paper-survey:ae92631a5af18dd1:start -->
## s44306-024-00008-5.pdf
<!-- paper-survey:metadata v=4 sha256=431ce17ac2401e579ea6e65d687e1141f7b5934daf47a91a188f787cad757d32 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Universal scaling between wave speed and size enables nanoscale high-performance reservoir computing based on propagating spin-waves [PDF p. 1]
- **Authors:** Not verified
- **Journal:** npj Spintronics [PDF p. 1]
- **Year:** 2024 [PDF p. 1]
- **Volume:** 2 [PDF p. 1]
- **Pages / article:** 5 [PDF p. 1]
- **DOI:** 10.1038/s44306-024-00008-5 [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** The study demonstrates that nanoscale physical reservoir computing using propagating spin waves can achieve high computational power comparable with other state-of-the-art systems. [PDF p. 1]
- **Methods:** The authors developed a theory utilizing response functions to understand the mechanism of high performance in wave-based reservoir computing. [PDF p. 1]
- **Methods:** Input signals U are transformed into the piece-wise constant input U(t), multiplied by binary mask Bi(t), and transformed into injected current j(t) = 2jc~Ui(t) with ~Ui = Bi(t)U(t) for the ith physical node. [PDF p. 4]
- **Methods:** The characteristic size l is quantified by the radius R of a circle on which inputs are located, and the scaling analysis compares micromagnetic (MC) and integrated photonic circuit (IPC) systems as functions of the length scale between physical nodes R and the speed of wave propagation v. [PDF p. 8]
- **Findings:** The theoretical analysis clarifies that wave-based reservoir computing generates Volterra series of the input through delayed and nonlinear responses, where the delay originates from wave propagation. [PDF p. 1]
- **Findings:** The study finds that the scaling of system sizes with the propagation speed of spin waves plays a crucial role in achieving high performance in reservoir computing. [PDF p. 1]
- **Findings:** The study demonstrates that reservoir computing using micromagnetic simulations can successfully predict time-series data for the Lorenz system. The model estimates future states based on current inputs during a training phase and then performs autonomous prediction without ground truth data after training. [PDF p. 7]
- **Findings:** The study reports a spintronic reservoir computing system with a characteristic length of approximately 500 nm and a wave speed of approximately 200 m/s, achieving a memory capacity (MC) of 26 for the NARMA10 task. [PDF p. 9]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper directly addresses the primary objective of designing YIG-based spin-wave architectures for information processing. It provides specific evidence on Physical Reservoir Computing (PRC) performance, scaling laws related to wave propagation speed, and theoretical mechanisms involving Volterra series generation via delay and nonlinearity. The data includes concrete metrics (e.g., memory capacity of 26 for NARMA10 task) and simulation results (Lorenz system prediction) that align with the project's goal of determining practical computational functions through transparent benchmarks.
- **Potential connection (inference):** Utilize the established scaling relationship between system size and spin-wave propagation speed to optimize geometry for high-performance reservoir computing tasks, specifically targeting a memory capacity comparable to electronic baselines. [PDF p. 1]
- **Potential connection (inference):** Implement input encoding schemes using piece-wise constant inputs transformed into injected currents via binary masks to drive the YIG dynamical system effectively. [PDF p. 4]
- **Potential connection (inference):** Leverage the intrinsic delay from wave propagation to generate Volterra series for time-series prediction tasks, such as autonomous prediction of chaotic systems like the Lorenz attractor. [PDF p. 1, PDF p. 7]
- **Potential connection (inference):** Design nanoscale PRC devices with characteristic lengths around 500 nm and wave speeds near 200 m/s to achieve a memory capacity of approximately 26 for complex tasks like NARMA10. [PDF p. 9]

<!-- paper-survey:ae92631a5af18dd1:end -->

<!-- paper-survey:2de9b3739567eb93:start -->
## s44306-025-00092-1.pdf
<!-- paper-survey:metadata v=4 sha256=8059e6d02c0ee5df561ef2926d4d04b03de34d761edfed5a267b2e14994c763e context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Time multiplexed single node reservoir computing enabled by transient photon magnon coupling [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** Not verified
- **Volume:** Not verified
- **Pages / article:** Not verified
- **DOI:** 10.1038/s44306-025-00092-1 [PDF p. 1]
- **Publication status:** unknown

### Summary

- **Objective:** The study presents a reservoir computing system utilizing transient photon-magnon coupling (PMC) dynamics to achieve high-accuracy temporal data processing for spoken-digit recognition while minimizing hardware resources. [PDF p. 1]
- **Objective:** Our results demonstrate that this transient PMC approach can enable scalable, low-power neuromorphic computing for IoT devices, real-time edge computing, and other resource-constrained environments. [PDF p. 1]
- **Methods:** Following envelope detection, a low-pass filtering step with a 1 GHz cutoff frequency was applied to reduce high-frequency content arising from the input pulse and coupling-related components. [PDF p. 4]
- **Methods:** After low-pass filtering, the signal was averaged over each time-multiplexed segment of duration Δτ to generate stable readout values, which were then combined with an output weight matrix trained using logistic regression. [PDF p. 4]
- **Findings:** Through experimental validation, we established an optimal threshold value of τ = 40 ns (which turns out to be approximately the cavity magnon-polariton decay time τCMP), by employing 10 nodes and 4.0 ns interval per node, balancing between node connectivity and signal retention. [PDF p. 5]
- **Findings:** The proposed Photon-magnon hybrid system using a single YIG film and inverted SRR structure achieves 89% accuracy in spoken digit recognition with only 10 nodes, outperforming other spintronic RC systems that require significantly more nodes for similar or lower accuracy. [PDF p. 6]
- **Limitations:** The inter-node connectivity derived from the transient response of PMC requires that the total sampling duration remains below the PMC decay time, and that the pulse interval be sufficiently small to enable overlapping oscillations for effective time-multiplexed reservoir operation. [PDF p. 1]
- **Limitations:** Testing beyond N = 15 at δ = 3.5 ns was prohibited due to computer memory constraints. [PDF p. 5]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper directly addresses Project Goal A (Physical Reservoir Computing) by presenting a YIG-based reservoir computing system using transient photon-magnon coupling. It provides specific metrics on accuracy (89%), node count (10), and timing parameters (40 ns threshold, 4.0 ns interval) relevant to determining practical computational functions. It also addresses Goal B's distinction between fixed readout and physical weights by explicitly training only the output weight matrix via logistic regression while keeping the YIG dynamics fixed.
- **Potential connection (inference):** Implement a Physical Reservoir Computing (PRC) architecture using a single YIG film and inverted SRR structure to achieve high-accuracy temporal data processing for spoken-digit recognition tasks. [PDF p. 1, PDF p. 6]
- **Potential connection (inference):** Design the readout layer by averaging signals over time-multiplexed segments (duration Δτ) after low-pass filtering (1 GHz cutoff), then training an output weight matrix using logistic regression for classification. [PDF p. 4]
- **Potential connection (inference):** Optimize the system timing by setting the total sampling duration below the PMC decay time (~40 ns) and using a pulse interval of 4.0 ns to balance node connectivity and signal retention. [PDF p. 1, PDF p. 5]
- **Potential connection (inference):** Target resource-constrained environments such as IoT devices or edge computing by leveraging the scalable, low-power nature of the transient PMC approach demonstrated in the study. [PDF p. 1]

<!-- paper-survey:2de9b3739567eb93:end -->

<!-- paper-survey:9ae858237420c2db:start -->
## sklenar-2015-stfmr.pdf
<!-- paper-survey:metadata v=4 sha256=11bd989ddd99a4a7eb3da11f77f0ad20e1ae95c68011f37476db69d7e3b127cf context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Driving and detecting ferromagnetic resonance in insulators with the spin Hall eﬀect [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** Not verified
- **Volume:** Not verified
- **Pages / article:** Not verified
- **DOI:** Not verified
- **Publication status:** preprint (arXiv marker)

### Summary

- **Objective:** The study experimentally demonstrates that the spin Hall effect (SHE) in a paramagnetic metal can be utilized for both exciting and detecting spin-torque ferromagnetic resonance (ST-FMR) in magnetic insulators. [PDF p. 2]
- **Objective:** The research demonstrates the generation and detection of ST-FMR in Pt/Y3Fe5O12 (YIG) bilayers, where the spin Hall effect is central to both processes without any charge current flowing through the insulating magnetic layer. [PDF p. 1]
- **Methods:** The fabricated bilayers were patterned into microstripes measuring 500 µm × 100 µm using photolithography and liquid nitrogen cooled ion milling. [PDF p. 3]
- **Methods:** Square contact pads made of Ti/Au (3 nm / 120 nm) were patterned on top of each end of the YIG/Pt stripe via photolithography and lift-off. [PDF p. 3]
- **Methods:** The experimental setup utilized a bias-tee to allow simultaneous transmission of microwaves and dc voltage detection across the Pt, with microwave current amplitude modulated at 4 kHz for lock-in detection. [PDF p. 3]
- **Methods:** The researchers measured the generated voltage using applied magnetic field directions that varied from in-plane to nearly perpendicular orientations. [PDF p. 1]
- **Methods:** The analysis assumes three fitting parameters independent of the angle θ: the spin Hall angle ΘSH, the charge current density Jc, and the parameter δ. The symmetric lineshape width ∆ is also a parameter in the equations. [PDF p. 6]
- **Methods:** The experimental observations are explained using a theory developed by Chiba et al. which describes a dc voltage developing along the Pt film when microwave charge current induces ferromagnetic resonance in YIG. [PDF p. 5]
- **Findings:** The effective magnetization (4πMeff) was extracted from the angular dependence of ST-FMR experiments to be 1633 G. [PDF p. 4]
- **Findings:** For magnetic fields oriented mostly out-of-plane, the data modeling requires the inclusion of an imaginary component of the spin mixing conductance. [PDF p. 1]
- **Findings:** The study determines a charge current density Jc value of 9×10^8 A/m^2. This specific value was chosen because it minimizes the variation of the spin-mixing conductance G↑↓ over the angle θ, keeping its magnitude within 10% of a mean value. [PDF p. 6]
- **Findings:** The theoretical model predicts that spin pumping generates a purely symmetric lineshape contribution, while the Spin-Motive Resistance (SMR) contributes both symmetric and antisymmetric components to the lineshape. [PDF p. 5]
- **Findings:** Adequately modeling the experimental data over the full angular range requires treating the imaginary component of G↑↓ as an appreciable quantity for applied magnetic fields where the field approaches an out-of-plane (OOP) configuration. [PDF p. 8]
- **Limitations:** Standard electrical detection methods relying on the spin-torque diode effect and anisotropic magnetoresistance (AMR) are not applicable to magnetic insulators because they lack free electrons coupling to magnetic moments. [PDF p. 2]
- **Limitations:** The authors note that the Kittel-like analysis used to extract effective magnetization does not account for magnetocrystalline anisotropy or exchange energy. [PDF p. 5]
- **Limitations:** The analysis reveals that the magnitude and complex composition of the spin-mixing conductance G↑↓ are not strictly independent of θ. Specifically, the study observes an increase in the magnitude of G↑↓ as the magnetic field is tipped out-of-plane (OOP), indicating a dependency on the angle. [PDF p. 6]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper provides direct experimental validation of the Pt/YIG/Pt architecture (claims c001, c004) which is explicitly identified in the project goals as a candidate for input/output transduction. It establishes the feasibility of using the Spin Hall Effect for excitation and detection without charge current in the insulator (c001), directly addressing the 'Pt/YIG/Pt' track. Furthermore, it quantifies key physical parameters like effective magnetization (c009) and spin-mixing conductance dependencies on field orientation (c003, c016), which are essential for modeling the YIG dynamical systems required for Physical Reservoir Computing (PRC).
- **Potential connection (inference):** Implement Pt/YIG/Pt bilayers as non-contact input and output transducers for spin-wave architectures, utilizing the Spin Hall Effect for excitation and Inverse Spin Hall Effect for readout without passing current through the YIG layer. [PDF p. 1, PDF p. 2]
- **Potential connection (inference):** Use the measured angular dependence of spin-mixing conductance (specifically the imaginary component required at out-of-plane fields) to calibrate models for PRC fading memory and nonlinear dynamics in YIG. [PDF p. 1, PDF p. 6, PDF p. 8]
- **Potential connection (inference):** Adopt the specific fabrication parameters (500 µm × 100 µm stripes, Ti/Au contacts) as a verified baseline for prototyping YIG-based delay lines and interferometers. [PDF p. 3]

<!-- paper-survey:9ae858237420c2db:end -->

<!-- paper-survey:d3b4b906f6356141:start -->
## slavin-2009.pdf
<!-- paper-survey:metadata v=4 sha256=502ba145f0800e0160e72de2e2c82df448570989e90387ff09b31291cd019bbe context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Nonlinear Auto-Oscillator Theory of Microwave Generation by Spin-Polarized Current [PDF p. 1]
- **Authors:** Not verified
- **Journal:** IEEE TRANSACTIONS ON MAGNETICS [PDF p. 1]
- **Year:** 2009 [PDF p. 1]
- **Volume:** 45 [PDF p. 1]
- **Pages / article:** 4 [PDF p. 1]
- **DOI:** Not verified
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** To demonstrate that a universal model adequately describes most experimentally observed properties of spin-torque oscillators (STO). [PDF p. 1]
- **Findings:** The universal model describes the power and frequency of the generated microwave signal as functions of the bias current and magnetic field. [PDF p. 1]
- **Findings:** The model predicts the magnitude and properties of the generation linewidth. [PDF p. 1]
- **Findings:** The model explains STO behavior under the influence of periodic and stochastic external signals, including frequency modulation, phase-locking to external signals, mutual phase-locking in an array of STO, and broadening of the generation linewidth near the generation threshold. [PDF p. 1]
- **Findings:** The experimental dependence of the inverse output power on the bias current for both positive and negative current directions is linear but exhibits substantially different slopes. [PDF p. 30]

### Relevance to the project

- **Assessment:** low
- **Reason:** Batch 1: The provided paper focuses on Spin-Torque Oscillators (STOs) in nano-pillars/nano-contacts, describing their universal model for power, frequency, and linewidth. The project goals specifically target YIG-based spin-wave architectures (delay lines, interferometers, reservoir computing). While both involve magnonics, the physical systems (nano-contact vs. bulk YIG film), excitation mechanisms (spin-torque vs. inductive/CPW), and specific phenomena (STO oscillation vs. propagating spin waves) differ significantly. The paper's evidence does not address YIG waveguides, Pt/YIG/Pt SHE interfaces, or the specific design questions regarding YIG damping and thermal effects.

<!-- paper-survey:d3b4b906f6356141:end -->

<!-- paper-survey:15f8e0136bbeba54:start -->
## srep00514.pdf
<!-- paper-survey:metadata v=4 sha256=f46dc2f45f291ce7792eb0326627eeef776c948b020e3b4405aae3c4c3b3ff56 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Information Processing Capacity of Dynamical Systems [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Scientific Reports [PDF p. 1]
- **Year:** Not verified
- **Volume:** 2 [PDF p. 1]
- **Pages / article:** 514 [PDF p. 1]
- **DOI:** 10.1038/srep00514 [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Limitations:** Prior models focusing on linear memory capacity assumed the dynamic system only implements memory while complex non-linear mapping is off-loaded to an unspecified read-out mechanism. [PDF p. 1]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper explicitly addresses the design of YIG-based spin-wave architectures for information processing, covering both Physical Reservoir Computing (PRC) and trainable networks. It directly tackles the central design questions regarding input encoding, state/output definitions, and the distinction between physical computation in YIG versus electronic readouts. The provided evidence specifically critiques prior models that offload non-linear mapping to unspecified readouts, which aligns with the project's goal of determining when these architectures offer practical computational functions.
- **Potential connection (inference):** Utilize the critique of linear memory-only models to refine simulation benchmarks for YIG systems, ensuring that complex non-linear mappings are integrated into the physical design rather than offloaded to an unspecified readout mechanism. [PDF p. 1]
- **Potential connection (inference):** Apply the identified limitations regarding prior models to establish new transparent benchmarks that verify whether a YIG dynamical system implements both memory and non-linear mapping internally. [PDF p. 1]

<!-- paper-survey:15f8e0136bbeba54:end -->

<!-- paper-survey:c9172a2a362699f9:start -->
## taniguchi-2015.pdf
<!-- paper-survey:metadata v=4 sha256=cfb20e18dd7e50ab52e11e291f9b9af82a3ce24e0b8bdbb3b803e5c5ff7af022 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Nonlinear analysis of magnetization dynamics excited by spin Hall eﬀect [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** Not verified
- **Volume:** Not verified
- **Pages / article:** Not verified
- **DOI:** Not verified
- **Publication status:** unknown

### Summary

- **Objective:** The study investigates the possibility of exciting self-oscillation in a perpendicular ferromagnet via the spin Hall effect. [PDF p. 1]
- **Methods:** A nonlinear analysis of the Landau-Lifshitz-Gilbert (LLG) equation is performed. [PDF p. 1]

### Relevance to the project

- **Assessment:** medium
- **Reason:** Batch 1: The paper provides foundational methodology (nonlinear LLG analysis) and investigates self-oscillation in perpendicular ferromagnets via the Spin Hall Effect (SHE), which directly addresses Project Goal A (Physical Reservoir Computing) regarding YIG dynamical systems. However, the evidence is limited to the theoretical possibility of excitation and does not provide simulation benchmarks, task performance data, or specific architecture designs (like delay lines or interferometers) required for the project's primary objectives.
- **Potential connection (inference):** Utilize the nonlinear LLG analysis framework described in c001 as a baseline simulation method to model YIG spin-wave dynamics and verify self-oscillation thresholds before designing complex reservoir computing architectures. [PDF p. 1]

<!-- paper-survey:c9172a2a362699f9:end -->

<!-- paper-survey:117e87254b164860:start -->
## taniguchi-2016.pdf
<!-- paper-survey:metadata v=4 sha256=d7da486378f2a509d2bfd2e8fa6f58465911db3b5688e6b3b5f70e95f4594a58 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Instability analysis of spin-torque oscillator with an in-plane magnetized free layer and a perpendicularly magnetized pinned layer [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** 2016 [PDF p. 1]
- **Volume:** Not verified
- **Pages / article:** Not verified
- **DOI:** Not verified
- **Publication status:** unknown

### Summary

- **Objective:** The paper discusses the condition required to stabilize out-of-plane self-oscillation above the threshold current density. [PDF p. 1]
- **Methods:** The critical current density is calculated using the linearized LLG equation. [PDF p. 3]
- **Methods:** Numerical simulations are performed to determine the threshold current density. [PDF p. 7]
- **Findings:** A threshold current density of approximately ±7.3 × 10^6 A/cm^2 is required to destabilize the initial stable state of the magnetization. [PDF p. 3]
- **Findings:** The calculated critical current density for self-oscillation is found to be jc = 328 × 10^6 A/cm^2. [PDF p. 3]
- **Findings:** The comparison between the numerically simulated threshold current density and the value calculated using Eq. (17) demonstrates a good agreement across the tested range of magnetic field angles. [PDF p. 7]
- **Findings:** For an in-plane magnetized system with specific angular conditions, the critical current density is derived as jc = [2αeMd/(ℏη)](Happl + HK + 2πM). [PDF p. 10]

### Relevance to the project

- **Assessment:** medium
- **Reason:** Batch 1: The paper provides specific quantitative data on threshold current densities and conditions for self-oscillation in magnetic systems (likely spin-torque oscillators). While the project explicitly targets YIG-based architectures using spin-wave interference, routing, or coupled-mode networks (Track B) and Physical Reservoir Computing (Track A), this paper focuses on destabilizing magnetization states via current injection. The evidence supports understanding the limits of current-driven dynamics but does not directly address YIG waveguides, magnonic interference, or the specific Pt/YIG/Pt SHE/ISHE transduction mechanisms requested in the project goals.
- **Potential connection (inference):** Use the derived critical current density formula (c005) and simulation results (c003) as a baseline for estimating power consumption limits when attempting to drive YIG-based devices with spin-transfer torque, provided the material system matches the paper's assumptions. [PDF p. 3, PDF p. 10]
- **Potential connection (inference):** Apply the condition for destabilizing stable magnetization (c002) to define the operating window where a YIG device transitions from static memory storage to dynamic spin-wave generation, though material parameters must be verified. [PDF p. 3]

<!-- paper-survey:117e87254b164860:end -->

<!-- paper-survey:0892d77624f84cd7:start -->
## Temporal_Evolution_of_Auto-Oscillations_in_an_Yttrium-Iron-Garnet_Platinum_Microdisk_Driven_by_Pulsed_Spin_Hall_Effect-Induced_Spin-Transfer_Torque.pdf
<!-- paper-survey:metadata v=4 sha256=fb95e5110219eff4184dc07407aecd6104c817c85760cd803c577d0482630170 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Temporal Evolution of Auto-Oscillations in an Yttrium-Iron-Garnet/Platinum Microdisk Driven by Pulsed Spin Hall Effect-Induced Spin-Transfer Torque [PDF p. 1]
- **Authors:** Not verified
- **Journal:** IEEE MAGNETICS LETTERS [PDF p. 1]
- **Year:** 2017 [PDF p. 1]
- **Volume:** 8 [PDF p. 1]
- **Pages / article:** 3104304 [PDF p. 1]
- **DOI:** Not verified
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** The study experimentally investigates the temporal evolution of pulsed spin Hall effect–spin transfer torque (SHE-STT) driven auto-oscillations in a yttrium iron garnet (YIG)–platinum (Pt) microdisk using time-resolved Brillouin light scattering spectroscopy. [PDF p. 1]
- **Methods:** Time-resolved Brillouin light scattering spectroscopy is used to study the temporal evolution of pulsed SHE-STT driven auto-oscillations. [PDF p. 1]
- **Findings:** The frequency of the auto-oscillations varies between the center and the edge of the disk, which is attributed to the simultaneous STT excitation of a bullet mode and a non-localized spin-wave mode. [PDF p. 1]
- **Findings:** The magnetization precession intensity saturates on a time scale of 20 ns or longer, with the specific duration depending on the applied current density. [PDF p. 1]

### Relevance to the project

- **Assessment:** medium
- **Reason:** Batch 1: The paper provides experimental validation of Pt/YIG/Pt architectures (c001) and characterizes auto-oscillation dynamics including saturation timescales (c003) and spatial mode mixing (c002). This supports the project's goal to evaluate Pt-based input/output proposals and understand physical limits like damping/noise in YIG devices. However, the paper focuses on auto-oscillations rather than the specific 'fading memory' or 'trainable weights' required for Reservoir Computing or Neural Networks defined in the objectives.
- **Potential connection (inference):** Use the observed 20 ns saturation time scale (c003) to benchmark readout bandwidth requirements and define maximum processing speeds for YIG-based reservoir computing nodes. [PDF p. 1]
- **Potential connection (inference):** Leverage the spatial frequency variation between disk center and edge (c002) as a design constraint or feature when modeling branched/interference devices to ensure distinct input/output channel isolation. [PDF p. 1]
- **Potential connection (inference):** Validate the feasibility of Pt/YIG/Pt microdisk geometries for spin-wave processing by referencing the successful excitation of auto-oscillations via SHE-STT (c001). [PDF p. 1]

<!-- paper-survey:0892d77624f84cd7:end -->

<!-- paper-survey:9098571eebb30335:start -->
## Tsunegi_2018_Jpn._J._Appl._Phys._57_120307.pdf
<!-- paper-survey:metadata v=4 sha256=adaaab199637db135147064ef5cc2f6e8077758f31581944f75435b2bd8ce028 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Evaluation of memory capacity of spin torque oscillator for recurrent neural networks [PDF p. 2]
- **Authors:** Not verified
- **Journal:** Japanese Journal of Applied Physics [PDF p. 1]
- **Year:** 2018 [PDF p. 2]
- **Volume:** 57 [PDF p. 2]
- **Pages / article:** 120307 [PDF p. 2]
- **DOI:** 10.7567/jjap.57.120307 [PDF p. 2]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** To experimentally observe the memory functionality of a vortex-type spin torque oscillator used in recurrent neural networks. [PDF p. 2]
- **Methods:** Voltage pulses representing random binary patterns were applied to the oscillator for learning and test phases. [PDF p. 2]
- **Methods:** The system utilized voltage pulses representing 2000 (or 1000) bits of random binary patterns. [PDF p. 2]
- **Methods:** The amplitude of the oscillator was evaluated as representing 200 virtual nodes. [PDF p. 2]
- **Findings:** The memory capacity of the whole system including the oscillator was evaluated to be 1.8 at maximum. [PDF p. 2]

### Relevance to the project

- **Assessment:** medium
- **Reason:** Batch 1: The paper provides experimental evidence for memory functionality in a vortex-type spin torque oscillator (STO), which aligns with Project Goal A (Physical Reservoir Computing) regarding 'fading memory' and 'accessible dynamical states'. However, the project specifically targets YIG-based architectures, whereas the paper uses an STO. The relevance is medium because the physical mechanism differs (STO vs. YIG spin waves), though the computational concept (reservoir computing via magnetic dynamics) is shared.
- **Potential connection (inference):** Use the experimental observation of memory capacity in vortex-type oscillators as a baseline benchmark to compare against simulated YIG-based Physical Reservoir Computing architectures, specifically evaluating if YIG systems can exceed the reported maximum memory capacity of 1.8. [PDF p. 2]
- **Potential connection (inference):** Adapt the methodology of applying voltage pulses representing random binary patterns (2000/1000 bits) to validate input encoding schemes for YIG delay lines, ensuring the readout bandwidth supports similar data rates. [PDF p. 2]

<!-- paper-survey:9098571eebb30335:end -->

<!-- paper-survey:8bc55ef13e0fdfb0:start -->
## wang-2021-inverse-design.pdf
<!-- paper-survey:metadata v=4 sha256=0d2bf6434c69c79021e10f9f48d667bdba027f49cc0f1bd4a7de8e2b21a43151 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Inverse-design magnonic devices [PDF p. 1]
- **Authors:** Not verified
- **Journal:** NATURE COMMUNICATIONS [PDF p. 1]
- **Year:** 2021 [PDF p. 1]
- **Volume:** 12 [PDF p. 1]
- **Pages / article:** 2636 [PDF p. 1]
- **DOI:** 10.1038/s41467-021-22897-4 [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** To design and optimize magnonic devices, including a frequency demultiplexer, a nonlinear switch, and a nonreciprocal circulator, using inverse design methods. [PDF p. 3, PDF p. 5, PDF p. 6]
- **Methods:** The inverse-designed magnonic frequency demultiplexer consists of one input waveguide and two output waveguides with a width of 300 nm connected by a 1 × 1 μm² design region divided into 10 × 10 elements, each sized 100 × 100 nm². [PDF p. 3]
- **Methods:** Simulations of the optimized device were performed using five iterations to determine the transmission characteristics between different inputs as a function of frequency. [PDF p. 6]
- **Findings:** The DBS algorithm demonstrated particularly high efficiency in spin wave cases, with all reported designs requiring fewer than five iterations to converge. [PDF p. 3]
- **Findings:** The inverse-designed nonlinear magnonic switch successfully guides low-power spin waves to output 1 and high-power spin waves (increased by a factor of 16) to output 2, with the design region increased twice to achieve high efficiency. [PDF p. 5]
- **Findings:** The optimized nonreciprocal magnonic circulator exhibits a broad 3 dB bandwidth of approximately 100 MHz and maintains a transmission close to 70% for all three input cases, with crosstalk remaining smaller than 12%. [PDF p. 6]
- **Findings:** The device demonstrates nonreciprocal spin-wave propagation where excitation at port 1 guides waves to port 2, port 2 to port 3, and port 3 back to port 1 at a frequency of 2.6 GHz. [PDF p. 6]
- **Findings:** Nonreciprocal behavior in the circulator is associated with gyrotropic magnetization precession motion and the breaking of time symmetry, as evidenced by changes in functionality when inverting the external field or flipping the design structure. [PDF p. 6]

### Relevance to the project

- **Assessment:** medium
- **Reason:** Batch 1: The paper provides concrete evidence for designing specific magnonic functional components (frequency demultiplexer, nonlinear switch, nonreciprocal circulator) using inverse design methods. This directly supports Project Goal B (Trainable spin-wave neural networks) by offering physically implementable internal weights via geometry and coupling. However, the paper focuses on static functional devices rather than dynamic reservoir computing architectures or trainable networks with adjustable bias fields/couplings during operation, which limits its direct applicability to Goal A.
- **Potential connection (inference):** Utilize the inverse-designed nonlinear magnonic switch architecture to implement a physically trainable node where input power levels (encoding) determine routing to specific outputs, effectively creating a hard-threshold activation function based on geometric design rather than electronic training. [PDF p. 5]
- **Potential connection (inference):** Adopt the geometry and coupling parameters of the optimized nonreciprocal circulator as a fixed-weight component within a larger magnonic interference network to ensure unidirectional signal flow, preventing feedback loops that could destabilize reservoir dynamics. [PDF p. 6]
- **Potential connection (inference):** Implement the inverse-designed frequency demultiplexer as a spectral routing layer in a spin-wave neural network, separating input frequencies to different processing channels based on the 1x1 μm² design region topology. [PDF p. 3, PDF p. 6]

<!-- paper-survey:8bc55ef13e0fdfb0:end -->

<!-- paper-survey:19f92f86c463083c:start -->
## wang-2024-repeater.pdf
<!-- paper-survey:metadata v=4 sha256=e70fb609348b35435667a5dfc284cafcc63dbf95eae99f660caf71ecfb69c08a context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** All-magnonic repeater based on bistability [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Nature Communications [PDF p. 1]
- **Year:** 2024 [PDF p. 1]
- **Volume:** 15 [PDF p. 1]
- **Pages / article:** 7577 [PDF p. 1]
- **DOI:** 10.1038/s41467-024-52084-0 [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** To demonstrate switching between two magnonic stable states using propagating spin waves. [PDF p. 1]
- **Objective:** To design a magnonic repeater utilizing bistable switching for signal regeneration. [PDF p. 1]
- **Methods:** Sending another propagating spin wave into the rf driven region to switch states. [PDF p. 1]
- **Methods:** Feeding a decayed and distorted input spin wave into the magnonic repeater device. [PDF p. 1]
- **Findings:** Switching between two magnonic stable states is realized by sending another propagating spin wave into the rf driven region. [PDF p. 1]
- **Findings:** The demonstrated magnonic bistable switching enables the design of a magnonic repeater that regenerates a new spin wave with amplified amplitude and normalized phase from a decayed and distorted input. [PDF p. 1]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper directly addresses Project Goal A (Physical Reservoir Computing) by demonstrating a YIG system with two stable states, which provides the necessary 'internal physics' for reservoir dynamics. It also supports Goal B (Trainable networks) by showing how physical parameters (state switching) can be manipulated to perform specific functions like signal regeneration, distinguishing this from simple fixed readout architectures.
- **Potential connection (inference):** Implement a Physical Reservoir Computing (PRC) node using the YIG system's two stable states as the internal dynamical memory, where input encoding is achieved by injecting spin waves into the rf-driven region to toggle between states. [PDF p. 1]
- **Potential connection (inference):** Design a magnonic repeater module for long-distance spin-wave transmission lines, utilizing the demonstrated bistable switching to regenerate signals with amplified amplitude and normalized phase from distorted inputs. [PDF p. 1]

<!-- paper-survey:19f92f86c463083c:end -->

<!-- paper-survey:1c160c2ccda5de51:start -->
## zhou-2013.pdf
<!-- paper-survey:metadata v=4 sha256=36a8d94a42c759d393182b1601d8d7f6426f06add856273adf4bb7bde0f1a4f5 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Current-induced spin wave excitation in Pt|YIG bilayer [PDF p. 1]
- **Authors:** Not verified
- **Journal:** Not verified
- **Year:** 2013 [PDF p. 1]
- **Volume:** Not verified
- **Pages / article:** Not verified
- **DOI:** Not verified
- **Publication status:** preprint (arXiv marker)

### Summary

- **Objective:** To analyze the effects of spin transfer torque and spin pumping on surface and bulk modes, as well as their contributions to spin wave dissipation. [PDF p. 1, PDF p. 2, PDF p. 7]
- **Methods:** The study presents both numerical and analytical results for spin wave dissipation in a ferromagnetic film with surface anisotropy. [PDF p. 7]
- **Methods:** Interfacial spin current is decomposed into Spin Transfer Torque (STT) and Spin Pumping (SP) components, where SP arises from magnetization dynamics at the interface. [PDF p. 2]
- **Findings:** Spin transfer torque and spin pumping affect surface modes more significantly than bulk modes. [PDF p. 1]
- **Findings:** Spin pumping inhibits high frequency spin-wave modes, resulting in a red-shifting of the excitation spectrum. [PDF p. 1]
- **Findings:** Easy-axis surface anisotropy induces a new type of surface spin wave that reduces the excitation threshold current and greatly enhances the excitation power. [PDF p. 1]
- **Findings:** Spin wave dissipation contributions are identified from Gilbert damping, Spin Transfer Torque (STT), and Spin Pumping (SP). [PDF p. 7]

### Relevance to the project

- **Assessment:** high
- **Reason:** Batch 1: The paper directly addresses Project Goal A (Physical Reservoir Computing) and Goal B (Trainable networks) by providing a quantitative framework for spin wave dissipation mechanisms. Specifically, it identifies Spin Pumping (SP) and Spin Transfer Torque (STT) as critical factors affecting surface modes more than bulk modes (c001), which is essential for designing YIG-based architectures where interface engineering (e.g., Pt/YIG/Pt) is a primary variable. The findings on how SP inhibits high-frequency modes (c002) and how easy-axis anisotropy enhances excitation power (c003) provide specific design parameters for optimizing input encoding and output readout efficiency.
- **Potential connection (inference):** Optimize YIG film surface engineering by inducing easy-axis surface anisotropy to reduce the threshold current required for spin-wave excitation, thereby enhancing the signal-to-noise ratio for reservoir computing tasks. [PDF p. 1]
- **Potential connection (inference):** Design input/output transducer interfaces (e.g., Pt/YIG/Pt) that leverage Spin Pumping effects to manage high-frequency mode dissipation, preventing spectral red-shifting that could degrade temporal memory capabilities in delay lines. [PDF p. 1, PDF p. 2]
- **Potential connection (inference):** Develop simulation models for YIG spin-wave networks that explicitly separate and account for Gilbert damping, STT, and SP contributions to total dissipation to accurately predict device lifetime and bandwidth limits. [PDF p. 7]

<!-- paper-survey:1c160c2ccda5de51:end -->

<!-- paper-survey:75236f2e44346eba:start -->
## zpts-44w3.pdf
<!-- paper-survey:metadata v=4 sha256=5ffd886f518712e9a43929a6892692856b4a7fec217279be12152c726010d583 context_sha256=0de81fd8b82460d2c7a6771fdfb51ea6ffb036b5bf6bd3b328498c6fe809d408 -->

### Bibliographic information

- **Title:** Magnon-mediated electric current drag and nonlocal spin-Peltier effect in the ac regime [PDF p. 1]
- **Authors:** Not verified
- **Journal:** PHYSICAL REVIEW B [PDF p. 1]
- **Year:** 2026 [PDF p. 1]
- **Volume:** 113 [PDF p. 1]
- **Pages / article:** 014419 [PDF p. 1]
- **DOI:** 10.1103/zpts-44w3 [PDF p. 1]
- **Publication status:** published (inferred from journal citation)

### Summary

- **Objective:** The paper presents a theory of spintronic and spin-caloritronic effects for time-dependent applied electric fields E(ω) in the ac regime, covering driving frequencies ω up to the terahertz regime. [PDF p. 1]
- **Methods:** The model describes how the dominant transport mechanism, whether coherent or incoherent magnons, evolves with the driving frequency ω. [PDF p. 1]
- **Methods:** The analysis utilizes a relaxation-time approximation in the Boltzmann theory. [PDF p. 8]
- **Findings:** The derived characteristic length scales for magnon transport in YIG are lμ = 20 nm and lT = 7 nm, indicating that the magnon chemical potential carries farther than the magnon temperature. [PDF p. 8]
- **Limitations:** The model's derived spin-diffusion length is shorter than values suggested in previous literature (Refs. [21,30,67]), which the authors attribute to a shortcoming of the relaxation-time approximation in the Boltzmann theory that neglects subthermal magnon transport. [PDF p. 8]

### Relevance to the project

- **Assessment:** medium
- **Reason:** Batch 1: The paper provides fundamental theoretical bounds on spin-diffusion lengths and transport mechanisms (coherent vs. incoherent) in YIG under AC electric fields, which directly informs the 'damping, noise, thermal effects' and 'readout bandwidth' design questions for both Physical Reservoir Computing (PRC) and Trainable Spin-Wave Neural Networks. However, it lacks specific data on Pt/YIG/Pt interface efficiencies or device geometries required for the initial milestone of modeling a delay line with SHE/ISHE transduction.
- **Potential connection (inference):** Use the derived characteristic length scales (lμ = 20 nm, lT = 7 nm) to estimate signal attenuation and memory depth in YIG waveguides before fabricating Pt/YIG/Pt input-output devices, ensuring the device geometry supports the required propagation distance. [PDF p. 8]
- **Potential connection (inference):** Apply the frequency-dependent transport model (coherent vs. incoherent magnons) to select optimal driving frequencies for spin-wave excitation that maximize signal coherence versus thermal noise in the terahertz regime. [PDF p. 1]

<!-- paper-survey:75236f2e44346eba:end -->

## Track C — recurrent adapters and magnetization dynamics

### Selective State-Space Adaptation and Retrieval for Language Model Reasoning

- **Source and status:** Atahan Dokme and Larry Heck (2026), arXiv v3. Partial review, PDF pp. 3–4. [Local PDF](../papers/dokme-heck-2026-selective-state-space-adaptation.pdf) · [arXiv](https://arxiv.org/abs/2607.19326v3)
- **Method and result:** MaLoRA uses a selective state-space module to vary a low-rank residual across tokens on a frozen backbone. Across the three backbones in Table 1, it scored above the stateless TopLoRA on MuSiQue, 2WikiMultihopQA and RULER QA-2 at 4k context, averaged over three seeds. [PDF pp. 3–4, Fig. 1, Eq. (4), Table 1]
- **Track C inference:** A generic recurrent control with matching projections and training budget can help separate a benefit of recurrence from one specific to LLG. MaLoRA changes the LoRA residual scale and also increases the parameter count compared with plain LoRA. [PDF p. 4]
- **Follow-up citation:** Gu and Dao (2024), PDF p. 3, bibliography p. 11. [Mamba](to-acquire.md#mamba--gu-and-dao-2024)

### Recirculation

- **Source and status:** Michael C. Mozer, Shoaib Ahmed Siddiqui, Danny Sawyer, Sunny Sanyal and Rosanne Liu (2026), arXiv v3. Partial review, PDF p. 1 and pp. 14–16. [Local PDF](../papers/mozer-2026-recirculation.pdf) · [arXiv](https://arxiv.org/abs/2608.17981v3)
- **Method and result:** Recirculation feeds model activations across token steps while preserving the original weights. The paper reports a greedy GSM8K improvement for Gemma3 4B PT with zero-shot chain-of-thought. [PDF p. 1, pp. 14–16, Fig. 12]
- **Track C inference:** Use as a reference for activation feedback without magnetization. Align prompting, decoding and grading before comparing GSM8K scores.
- **Follow-up citation:** Kojima et al. (2022), PDF p. 14, bibliography p. 21. [GSM8K prompting](to-acquire.md#gsm8k-prompting--kojima-et-al-2022)

### Macromagnetic simulation for reservoir computing utilizing spin dynamics in magnetic tunnel junctions

- **Source and status:** Taishi Furuta, Keisuke Fujii, Kohei Nakajima, Sumito Tsunegi, Hitoshi Kubota, Yoshishige Suzuki and Shinji Miwa (2018), arXiv v3. Partial review, PDF pp. 4–6 and p. 8. [Local PDF](../papers/furuta-2018-macromagnetic-reservoir.pdf) · [Published DOI](https://doi.org/10.1103/PhysRevApplied.10.034063)
- **Method and result:** The MTJ macromagnetic simulation uses separate short-term memory and parity tasks to probe input recall and nonlinear processing, with example simulated outputs in Fig. 4. [PDF pp. 4–6, p. 8, Fig. 4]
- **Track C inference:** Use delayed recall and delayed parity as separate tests of state carry and nonlinear processing.
- **Follow-up citation:** Reference [28], PDF p. 4, bibliography p. 15. [Memory and parity tasks](to-acquire.md#delayed-memory-and-parity--bertschinger-and-natschläger-2004)

### Spintronic reservoir computing without driving current or magnetic field

- **Source and status:** Tomohiro Taniguchi, Amon Ogihara, Yasuhiro Utsumi and Sumito Tsunegi (2022), publisher PDF. Partial review, PDF pp. 1–2, 5 and 9. [Local PDF](../papers/taniguchi-2022-spintronic-reservoir.pdf) · [DOI](https://doi.org/10.1038/s41598-022-14738-1)
- **Method and result:** The authors simulate a free magnetic layer driven by voltage-controlled anisotropy. Fig. 3 varies pulse width and first-order anisotropy field in the NARMA2 evaluation. The Methods specify fourth-order Runge–Kutta integration with a 1 ps time step. [PDF pp. 1–2, p. 5 Fig. 3, p. 9]
- **Track C inference:** Sweep the dimensionless token-update interval to test the memory horizon. The reported device timescales refer to the simulated anisotropy-driven system.
- **Follow-up citation:** Reference [56], PDF p. 4, bibliography p. 11. [NARMA task definition](to-acquire.md#narma-task-definition--atiya-and-parlos-2000)

### Mamba: Linear-Time Sequence Modeling with Selective State Spaces

- **Source** — Albert Gu and Tri Dao (2024), arXiv:2312.00752v2, dated 31 May 2024 (PDF p. 1). [Local PDF](../papers/gu-dao-2024-mamba.pdf)
- **Review status** — partial. Checked PDF pp. 1, 3, 5–11, 17 and 19 for the recurrent update, resetting, selective copying and the S4 citation. The remaining experiments and supplementary proofs were outside this review.
- **Research question** — Does conditioning state updates on the current input improve selective retention and retrieval in a structured state-space sequence model? (PDF pp. 5–6)
- **Setup and method** — Algorithm 2 makes the step size Δ and the input and output matrices B and C input-dependent, while learning a shared continuous transition A. Discretization makes the effective recurrent transition depend on Δ. The recurrence reduces to a scalar gated update under the assumptions of Theorem 1. The selective-copying benchmark varies the spacing of relevant tokens (PDF p. 3, Eq. 4, pp. 5–6, Fig. 2 and Algorithm 2, and p. 8, Theorem 1). Physical sample and geometry are not applicable.
- **Findings** — In the no-outer-gate selective-copying comparison, reported accuracy is 18.3% for S4 and 97.0% for S6 (PDF p. 11, Table 1). For the decay dynamics described by the authors, a sufficiently large Δ suppresses the contribution from the previous state and is proposed as a way to reset at sequence boundaries (PDF p. 9, §3.5).
- **Limitations** — Table 1 concerns a synthetic selective-copying task. The boundary-reset description gives a limiting mechanism. Its effectiveness in a frozen Orbit adapter is unverified (PDF pp. 9–11).
- **Relevance to SpinNN** — Track C inference: use a small selective recurrence as a control, matching the LLG adapter's projections, state size and training budget where possible. Apply an explicit reset at independent sequence boundaries in both models. Separately ablate input-dependent retention and compare retrieval by delay.
- **Follow-up citations** — Gu et al. (2022), S4, PDF p. 6, Algorithm 1, and p. 19, reference [37]. [S4 candidate](to-acquire.md#s4--gu-goel-and-ré-2022)

### Large Language Models are Zero-Shot Reasoners

- **Source** — Takeshi Kojima, Shixiang Shane Gu, Machel Reid, Yutaka Matsuo and Yusuke Iwasawa (2022), NeurIPS, arXiv:2205.11916 (PDF p. 1). [Local PDF](../papers/kojima-et-al-2022-zero-shot-reasoners.pdf)
- **Review status** — partial. Checked PDF pp. 1, 3–8, 11 and 15 for prompting, decoding, answer parsing, GSM8K results and dataset provenance. The appendix mentioned by the paper was not present in the local proceedings PDF.
- **Research question** — Can a task-independent reasoning cue elicit useful reasoning from a pretrained language model in zero-shot evaluation? (PDF pp. 1, 3–4)
- **Setup and method** — Generate reasoning with a step-by-step cue, then append an answer-format prompt to the question and generated reasoning to elicit a final answer. The experiments use greedy decoding. For arithmetic, the parser takes the first number that satisfies the expected format in the answer-extraction output (PDF pp. 4–5, Fig. 2 and §4). Physical sample and geometry are not applicable.
- **Findings** — For text-davinci-002 on GSM8K, zero-shot accuracy was 10.4% and zero-shot chain-of-thought accuracy was 40.7% with format-specific extraction prompts. With the generic extraction prompt, the respective scores were 12.5% and 40.5% (PDF p. 6, Table 1).
- **Limitations** — The scores depend on the evaluated model and prompt protocol. Prompt variants were tested on MultiArith in Table 4, which does not establish the same sensitivity for Orbit or GSM8K (PDF pp. 6, 8).
- **Relevance to SpinNN** — Track C inference: keep the GSM8K prompt, reasoning and answer extraction stages, decoding settings and numerical parser identical across Orbit and LLG variants. If both direct-answer and chain-of-thought settings are tested, report them separately.
- **Follow-up citations** — Cobbe et al. (2021), PDF p. 4, GSM8K dataset citation, and p. 11, bibliography. [GSM8K dataset candidate](to-acquire.md#gsm8k-dataset--cobbe-et-al-2021)

### Testing the spin-bath view of self-attention: A Hamiltonian analysis of GPT-2 Transformer

- **Source** — Satadeep Bhattacharjee and Seung-Cheol Lee, arXiv:2507.00683v7 (December 2025), later journal DOI 10.1103/rkyb-d7d2. [Local PDF](../papers/bhattacharjee-lee-2025-gpt2-spin-bath.pdf)
- **Review status** — partial. PDF pp. 1–10 and 12 checked for the GPT-2 analysis, proposed sampler and references. The published version was not compared section by section.
- **Research question** — How well does a two-body spin Hamiltonian explain factual token rankings in GPT-2? (PDF pp. 1–2)
- **Setup and method** — Extract GPT-2 query/key weights to derive effective interactions and evaluate 144 attention heads on 20 factual prompts. Intervene on selected heads with hooks (PDF pp. 2–6, Fig. 4, and p. 10, Appendix A). Physical sample and geometry are not applicable.
- **Findings** — The authors report a negative relationship between their theoretical logit gaps and empirical token rankings (r approximately −0.70; PDF pp. 1, 3). Section V outlines a stochastic LLG-based sampling scheme, including a three-dimensional precession and damping equation (PDF pp. 6–8, Eq. 9).
- **Limitations** — The evaluated intervention operates on existing attention heads. The text-generation sampler is presented as a proposal alongside the interpretation results (PDF p. 9). The 20 prompts do not support a general benchmark claim.
- **Relevance to SpinNN** — Track C inference: distinguish proposed spin-based sampling from trained LLG exchange dynamics inside an FFN adapter. A claim that LLG has never been proposed for language generation would overlap this work.
- **Follow-up citations** — Huo and Johnson [1], cited on PDF pp. 1–2, bibliography p. 12. [Spin-bath attention candidate](to-acquire.md#spin-bath-attention--huo-and-johnson-2025)

### Capturing AI’s Attention: Physics of Repetition, Hallucination, Bias and Beyond

- **Source** — Frank Yingjie Huo and Neil F. Johnson (2025), arXiv:2504.04600v1. [Local PDF](../papers/huo-johnson-2025-capturing-ai-attention.pdf)
- **Review status** — partial. PDF pp. 1–6 reviewed for the attention derivation, examples and end matter. Later versions were not compared.
- **Research question** — Can an effective interaction model explain repetition and sensitivity to bias in attention? (PDF pp. 1–2)
- **Setup and method** — Derive an attention-inspired two-body Hamiltonian using model weights and token vectors. Perturb weights with a small bias parameter and examine changes in simplified examples (PDF pp. 2–4, Eqs. 1–2 and Figs. 3–4). Physical sample and geometry are not applicable.
- **Findings** — The theoretical examples show that a bias perturbation can move token-selection boundaries, changing which token repeats (PDF p. 4, Fig. 4).
- **Limitations** — This is an interpretation built from attention and simplified examples. It does not evaluate a trainable magnetic state inserted into a frozen model (PDF pp. 2–4).
- **Relevance to SpinNN** — Track C inference: cite this as the spin-bath interpretation antecedent. It provides a motivation to inspect logit margins in addition to top-choice accuracy.
- **Follow-up citations** — No additional follow-up was selected. The reviewed paper serves as the source for the interpretation used by Bhattacharjee and Lee.

### A note on the dynamics of extended-context disordered kinetic spin models

- **Source** — Jacob A. Zavatone-Veth and Cengiz Pehlevan, arXiv:2507.18461v3 (2025), journal DOI 10.1088/1751-8121/ae38a4 (2026). [Local PDF](../papers/zavatone-veth-pehlevan-2025-kinetic-spin-models.pdf)
- **Review status** — partial. PDF pp. 1–7 and 10–12 checked for model, simulations and conclusions. The full appendix derivations were outside scope.
- **Research question** — Can extended-context disordered spin models exhibit tunable temporal correlations in an analytically tractable regime? (PDF pp. 1–2)
- **Setup and method** — Define autoregressive kinetic spin models using a finite context and random matrices. Analyze Ising-like, Gaussian and spherical cases with dynamical mean-field theory and simulation (PDF pp. 2–7, Figs. 1–4). Physical sample and geometry are not applicable.
- **Findings** — The analytical and simulation results show that temporal correlations depend on the coupling statistics and constraints. The paper constructs an exponential autocorrelation example for an extended-context case (PDF pp. 4–7, Figs. 1–4, and p. 11, following Eq. 32).
- **Limitations** — These are random-coupling sequence models and the large-state analysis does not establish behavior in an eight-spin exchange ring. Teacher–student learning is identified as future work (PDF p. 11, §VI).
- **Relevance to SpinNN** — Track C inference: quantify decay and lag-dependent retrieval separately. Correlation of the spin state alone does not measure successful retrieval from a frozen language model.
- **Follow-up citations** — Bal [11], PDF p. 2, bibliography p. 12. [Spin-model Transformer candidate](to-acquire.md#spin-model-transformers--bal-2026)

### Quantum-enhanced Large Language Models on Quantum Hardware via Cayley Unitary Adapters

- **Source** — Borja Aizpurua, Sukhbinder Singh, Augustine Kshetrimayum, Saeed S. Jahromi and Román Orús (2026), arXiv:2605.05914v1. [Local PDF](../papers/aizpurua-et-al-2026-cayley-unitary-adapters.pdf)
- **Review status** — partial. Selected PDF pp. 1–2, 4–10, 15–20 and 24–28 checked for frozen-backbone controls, software scores and hardware scope. The complete compression and hardware protocols remain outside this review.
- **Research question** — Can a small Cayley-parameterized unitary adapter improve a frozen LLM and be executed on a QPU? (PDF pp. 2, 4)
- **Setup and method** — Train block-diagonal unitary adapters in projection layers of frozen Llama 3.1 8B. Compare block dimensions and classical constraints, and examine hardware execution and noise separately (PDF pp. 5–10, 15–20).
- **Findings** — The authors report WikiText perplexity 8.877 → 8.752 for the trained 8B adapter, a 1.43% change with about 6,000 added parameters. The same passage reports 8.585 for a more expressive unconstrained baseline (PDF p. 6). Hardware validation is described separately (PDF pp. 9–10, 18–20).
- **Limitations** — These numbers concern the reported benchmark and adaptation setup. The less constrained comparison matters when attributing the gain to the unitary constraint. This is a distinct adapter and training recipe from Orbit (PDF pp. 5–7).
- **Relevance to SpinNN** — Track C inference: include an equal-budget classical control as well as Orbit. Report software scores and computational cost under the same protocol.
- **Follow-up citations** — No additional source was selected. The decision-critical adapter controls are directly reported on PDF p. 6.

### Mutual synchronization of spin-torque oscillators within a ring array

- **Source** — M. A. Castro, D. Mancilla-Almonacid, B. Dieny, S. Allende, L. D. Buda-Prejbeanu and U. Ebels (2022), Scientific Reports 12, 12030, DOI 10.1038/s41598-022-15483-1. [Local PDF](../papers/castro-et-al-2022-ring-synchronization.pdf)
- **Review status** — partial. PDF pp. 1–7 reviewed for geometry, macrospin model and synchronized modes. Supplementary material was outside scope.
- **Research question** — Which locked phase patterns occur in a ring of dipolar-coupled spin-torque nano-oscillators? (PDF pp. 1–2)
- **Setup and method** — Use macrospin simulations and analytical phase modeling for current-driven oscillators on a ring. Vary oscillator count, spacing and mismatch between even and odd drive currents (PDF pp. 1–3, Fig. 1, and pp. 4–6).
- **Findings** — Numerical results identify in-phase and splay patterns for arrays of at least six identical-current oscillators under the tested conditions. The splay state has neighbor phase offset 2π/N, illustrated for N=10 (PDF pp. 2–3, Fig. 1).
- **Limitations** — The model uses dipolar coupling and driven auto-oscillations. These phase patterns do not establish memory or task performance for a signed exchange-coupled adapter (PDF pp. 1–3, 6–7).
- **Relevance to SpinNN** — Track C inference: measure neighbor phase or transverse correlation as a mechanism diagnostic, and treat the signed exchange ring as a separate model.
- **Follow-up citations** — No follow-up was selected from this paper. Its synchronization references do not resolve the current signed-exchange memory comparison.
