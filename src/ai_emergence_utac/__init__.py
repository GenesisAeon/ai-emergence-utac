"""ai-emergence-utac — UTAC model of AI emergence as a phase transition (GenesisAeon P51).

Status: HYPOTHESIS — empirically testable, not yet tested against real
(non-placeholder) data. See epistemic_status.md and data/README.md.
"""

from __future__ import annotations

from ai_emergence_utac.composite_index import CompositeIndex
from ai_emergence_utac.crep_ai import CREPAIEmergence
from ai_emergence_utac.criticality_signals import CriticalitySignals
from ai_emergence_utac.data_loader import DataLoader
from ai_emergence_utac.falsification import FalsificationTests
from ai_emergence_utac.system import AIEmergenceState, AIEmergenceUTAC

__version__ = "0.1.0"


def load_data(data_dir: str = "data") -> dict[str, dict[int, float]]:
    """Convenience function: load all 5 normalised data series."""
    return DataLoader(data_dir).load_all()


__all__ = [
    "AIEmergenceState",
    "AIEmergenceUTAC",
    "CREPAIEmergence",
    "CompositeIndex",
    "CriticalitySignals",
    "DataLoader",
    "FalsificationTests",
    "__version__",
    "load_data",
]
