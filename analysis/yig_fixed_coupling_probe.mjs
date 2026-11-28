// Rotating-frame, equal-loss coupled-mode solution for two rectangular pulses.
const pulse = 10e-9;
const delay = 50e-9;
const spacings = [10, 20, 40, 80, 160];
const lifetimes = [25, 50, 100];
const frequencies = [0, 1, 2, 5, 10];
const dot = (a, b) => a.reduce((sum, x, i) => sum + x * b[i], 0);
const norm = (v) => Math.sqrt(dot(v, v));
const phase = (re, im) => Math.hypot(re, im) > 1e-15 ? Math.atan2(im, re) : null;

function afterPulse(gamma, kappa) {
  const decay = Math.exp(-gamma * pulse);
  const angle = kappa * pulse;
  const re = 1 - decay * Math.cos(angle);
  const im = decay * Math.sin(angle);
  const divisor = gamma ** 2 + kappa ** 2;
  // The second normal mode is the complex conjugate of the first.
  return [(re * gamma + im * kappa) / divisor, 0, 0,
    (im * gamma - re * kappa) / divisor];
}

function evolve([ar, ai, br, bi], gamma, kappa, elapsed) {
  const decay = Math.exp(-gamma * elapsed);
  const c = Math.cos(kappa * elapsed);
  const s = Math.sin(kappa * elapsed);
  return [c * ar + s * bi, c * ai - s * br, c * br + s * ai, c * bi - s * ar]
    .map((x) => x * decay);
}

const rows = [];
for (const lifetime of lifetimes) {
  const gamma = 1 / (lifetime * 1e-9);
  const baseline = -Math.expm1(-gamma * pulse) / gamma;
  for (const couplingMHz of frequencies) {
    const kappa = 2 * Math.PI * couplingMHz * 1e6;
    const current = afterPulse(gamma, kappa).map((x) => x / baseline);
    if (couplingMHz === 0 && norm(current.map((x, i) => x - Number(i === 0))) > 1e-12) {
      throw new Error("Uncoupled pulse limit failed");
    }
    for (const spacingNs of spacings) {
      const elapsed = spacingNs * 1e-9;
      const old = evolve(current, gamma, kappa, elapsed);
      const twoSteps = evolve(evolve(current, gamma, kappa, elapsed / 2),
        gamma, kappa, elapsed / 2);
      const expectedEnergy = dot(current, current) * Math.exp(-2 * gamma * elapsed);
      if (norm(old.map((x, i) => x - twoSteps[i])) > 1e-12 ||
          Math.abs(dot(old, old) - expectedEnergy) > 1e-12) {
        throw new Error("Passive propagation check failed");
      }
      const projection = dot(old, current) / dot(current, current);
      const separable = norm(old.map((x, i) => x - projection * current[i]));
      rows.push({
        lifetimeNs: lifetime, couplingMHz, spacingNs,
        arrivalNs: [(delay * 1e9), (delay * 1e9) + spacingNs],
        sampleNs: (delay + pulse) * 1e9 + spacingNs,
        oldIQ: old, currentIQ: current,
        oldPhaseRad: [phase(old[0], old[1]), phase(old[2], old[3])],
        currentPhaseRad: [phase(current[0], current[1]), phase(current[2], current[3])],
        separableOld: separable, currentNorm: norm(current),
        port1OnlySeparable: 0,
        passes: separable >= 0.1 && norm(current) >= 0.5,
      });
    }
  }
}
console.log(JSON.stringify({node: process.version, pulseNs: 10, delayNs: 50,
  checks: ["uncoupled limit", "propagation composition", "passive energy decay"], rows}));
