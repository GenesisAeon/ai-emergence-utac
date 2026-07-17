"""Benchmark: does rolling variance of H(t) increase before 2012 (H3)?

Runs the full pipeline and reports the H3 falsification test result on
its own, with the underlying rolling-variance trajectory for inspection.
"""

from __future__ import annotations

from ai_emergence_utac.composite_index import CompositeIndex
from ai_emergence_utac.criticality_signals import CriticalitySignals
from ai_emergence_utac.data_loader import DataLoader
from ai_emergence_utac.falsification import FalsificationTests


def run_variance_increase_benchmark(
    data_dir: str = "data", window: tuple[int, int] = (2008, 2011)
) -> dict[str, object]:
    series = DataLoader(data_dir).load_all()
    H_series = CompositeIndex().compute(series)
    variance_series = CriticalitySignals().rolling_variance(H_series)

    h3_result = FalsificationTests().test_h3_variance_increase(variance_series, window=window)
    return {
        "variance_series": {
            y: variance_series[y] for y in sorted(variance_series) if window[0] <= y <= window[1]
        },
        "H3": h3_result,
    }


if __name__ == "__main__":
    import json

    print(json.dumps(run_variance_increase_benchmark(), indent=2, default=str))
