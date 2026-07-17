"""Benchmark: does recovery time tau(t) show critical slowing down (H2)?

Runs the full pipeline and reports the H2 falsification test result on
its own, with the underlying tau(t) trajectory for inspection.
"""

from __future__ import annotations

from ai_emergence_utac.composite_index import CompositeIndex
from ai_emergence_utac.crep_ai import CREPAIEmergence
from ai_emergence_utac.criticality_signals import CriticalitySignals
from ai_emergence_utac.data_loader import DataLoader
from ai_emergence_utac.falsification import FalsificationTests


def run_critical_slowing_benchmark(
    data_dir: str = "data", window: tuple[int, int] = (2005, 2011)
) -> dict[str, object]:
    series = DataLoader(data_dir).load_all()
    H_series = CompositeIndex().compute(series)
    crep = CREPAIEmergence().compute(H_series, series)

    signals = CriticalitySignals()
    gamma_series = signals.gamma_trajectory(crep)
    tau_series = signals.recovery_time(gamma_series)

    h2_result = FalsificationTests().test_h2_critical_slowing_down(tau_series, window=window)
    return {
        "tau_series": {y: tau_series[y] for y in sorted(tau_series) if window[0] <= y <= window[1]},
        "H2": h2_result,
    }


if __name__ == "__main__":
    import json

    print(json.dumps(run_critical_slowing_benchmark(), indent=2, default=str))
