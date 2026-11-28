"""Replace the circuit cores of a locally loaded Orbit-9B model.

Use install_llg(model, mode="reset" or "carry") after Orbit's load_model.
The original FFN hooks and trained down/up projections are preserved.
Carry mode requires use_cache=False and a complete prefix on every call.
"""

import math
from types import MethodType

import torch
from torch import nn
from torch.nn import functional as F


class LLGCore(nn.Module):
    """Eight unit spins with optional nearest-neighbor ring exchange."""

    def __init__(self, mode, *, exchange=0.0, substeps=4, topology="ring"):
        super().__init__()
        if not math.isfinite(exchange):
            raise ValueError("Exchange must be finite")
        if not isinstance(substeps, int) or substeps < 1:
            raise ValueError("Substeps must be a positive integer")
        if topology not in {"ring", "ring-opposite"}:
            raise ValueError("Expected ring or ring-opposite topology")
        self.mode = mode
        self.exchange = exchange
        self.substeps = substeps
        self.topology = topology
        self.log_step = nn.Parameter(torch.zeros(8))
        self.register_buffer("initial", torch.tensor([0., 0., 1.]))

    @staticmethod
    def step(m, field, dt, alpha=0.02):
        magnitude = torch.linalg.vector_norm(field, dim=-1, keepdim=True)
        axis = field / torch.where(magnitude > 0, magnitude, 1.0)
        parallel = (m * axis).sum(dim=-1, keepdim=True)
        transverse = m - parallel * axis
        angle = dt * magnitude / (1 + alpha**2)
        damping = alpha * angle
        denominator = damping.cosh() + parallel * damping.sinh()
        parallel_next = (parallel * damping.cosh() + damping.sinh()) / denominator
        rotated = angle.cos() * transverse + angle.sin() * torch.cross(axis, transverse, dim=-1)
        return parallel_next * axis + rotated / denominator

    def _effective_field(self, state, drive_field):
        neighbors = state.roll(1, dims=-2) + state.roll(-1, dims=-2)
        degree = 2
        if self.topology == "ring-opposite":
            neighbors = neighbors + state.roll(4, dims=-2)
            degree = 3
        return drive_field + (self.exchange / degree) * neighbors

    def _advance(self, state, field, dt):
        if self.exchange == 0:
            return self.step(state, field, dt)

        step_size = dt / self.substeps
        for _ in range(self.substeps):
            midpoint = self.step(state, self._effective_field(state, field), step_size / 2)
            state = self.step(state, self._effective_field(midpoint, field), step_size)
        return state

    def forward(self, x):
        if x.ndim != 3 or x.shape[-1] != 8:
            raise ValueError("Expected [batch, tokens, 8] Orbit circuit inputs")
        # The two bounded drive components are functions of the same Orbit input.
        drive = x / math.pi
        fields = torch.stack((0.2 * drive, 0.2 * drive.roll(1, -1), torch.ones_like(drive)), dim=-1)
        dt = self.log_step.tanh().exp().view(8, 1)
        if self.mode == "reset":
            state = self._advance(self.initial.expand_as(fields), fields, dt)
            return state[..., :2].flatten(-2)

        state = self.initial.expand(x.shape[0], 8, 3)
        observed = []
        for field in fields.unbind(dim=1):
            state = self._advance(state, field, dt)
            observed.append(state[..., :2].flatten(-2))
        return torch.stack(observed, dim=1)


def _llg_forward(adapter, y):
    if not adapter.llg_enabled:
        return y
    normalized = F.layer_norm(y.float(), (y.shape[-1],))
    inputs = math.pi * torch.tanh(adapter.down(normalized.to(adapter.down.weight.dtype)).float())
    features = adapter.core(inputs)
    residual = adapter.up(features.to(adapter.up.weight.dtype)).float()
    return (y.float() + 0.1 * residual).to(y.dtype)


def _require_full_prefix(module, args, kwargs):
    if kwargs.get("use_cache") is not False or kwargs.get("past_key_values") is not None:
        raise ValueError("LLG carry mode requires use_cache=False and no past_key_values")
    mask = kwargs.get("attention_mask")
    if mask is not None and (mask.ndim != 2 or not bool(mask.eq(1).all())):
        raise ValueError("LLG carry mode requires unpadded sequences")


def install_llg(model, mode="reset", *, trainable=False, exchange=0.0, substeps=4,
                topology="ring"):
    """Swap Orbit cores in place. Enable adapter gradients only if requested.

    Pass an already loaded Orbit model with its original FFN hooks attached.
    This function performs no model downloads or file writes.
    """
    if mode not in {"reset", "carry"}:
        raise ValueError("mode must be 'reset' or 'carry'")
    cores = []
    adapters = getattr(model, "_orbit_adapters", None)
    if not isinstance(adapters, nn.ModuleDict) or not len(adapters):
        raise ValueError("Expected a loaded Orbit model with _orbit_adapters")
    for adapter in adapters.values():
        if isinstance(adapter.core, LLGCore):
            raise ValueError("LLG is already installed")
        if adapter.down.out_features != 8 or adapter.up.in_features != 16:
            raise ValueError("Expected Orbit's 8-input, 16-output adapter")
        core = LLGCore(mode, exchange=exchange, substeps=substeps, topology=topology)
        cores.append(core.to(adapter.down.weight.device))

    model.requires_grad_(False)
    for adapter, core in zip(adapters.values(), cores):
        adapter.core = core
        adapter.llg_enabled = True
        adapter.forward = MethodType(_llg_forward, adapter)
        adapter.requires_grad_(trainable)
    if mode == "carry":
        model.register_forward_pre_hook(_require_full_prefix, with_kwargs=True)
    return adapters


def set_llg_enabled(model, enabled):
    """Toggle the LLG residual to compare against the same frozen backbone."""
    adapters = getattr(model, "_orbit_adapters", None)
    if not adapters or any(not isinstance(adapter.core, LLGCore) for adapter in adapters.values()):
        raise ValueError("Install LLG before toggling it")
    for adapter in adapters.values():
        adapter.llg_enabled = bool(enabled)
