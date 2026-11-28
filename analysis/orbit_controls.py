"""Classical controls sharing the Orbit adapter projections and residual."""

from torch import nn

from orbit_llg import install_llg


class GRUCore(nn.Module):
    def __init__(self):
        super().__init__()
        self.recurrent = nn.GRU(8, 8, batch_first=True)
        self.readout = nn.Linear(8, 16)

    def forward(self, inputs):
        states, _ = self.recurrent(inputs)
        return self.readout(states)


def install_control(model, mode):
    factories = {
        "mlp2": lambda: nn.Sequential(nn.Linear(8, 8), nn.GELU(), nn.Linear(8, 16)),
        "gru": GRUCore,
    }
    adapters = install_llg(model, "carry" if mode == "gru" else "reset")
    for adapter in adapters.values():
        adapter.core = factories[mode]().to(adapter.down.weight.device)
    return adapters
