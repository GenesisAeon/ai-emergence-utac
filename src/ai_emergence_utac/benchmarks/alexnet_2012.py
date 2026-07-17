"""Primary benchmark: does H(t) cross H* at/near 2012 (the AlexNet year)?

Also fits the AI-readiness growth rate ``r`` from the actual composite H(t)
series, following the same logistic-growth calibration approach as
resilience-core's ``benchmarks/amoc_calibration.py``::

    dH/dt = r * H * (1 - H/K)   =>   r_fit = (dH/dt) / (H * (1 - H/K))

evaluated at the year where H(t) is closest to the calibrated H* (the
"near H*" point where the logistic approximation is most informative).

This is a fitted estimate, not a measured constant — see epistemic_status.md
and the data-honesty note in data/README.md for why this is still a
preliminary result (2 of the 5 underlying series are placeholder estimates).
"""

from __future__ import annotations

from ai_emergence_utac.composite_index import CompositeIndex
from ai_emergence_utac.constants import ALEXNET_YEAR, K
from ai_emergence_utac.crep_ai import CREPAIEmergence
from ai_emergence_utac.data_loader import DataLoader

R_INITIAL_ESTIMATE = 0.15


def fit_r(H_series: dict[int, float], h_star: float) -> dict[str, object]:
    """Fits r from the logistic-growth relation near the year closest to H*."""
    years = sorted(H_series)
    closest_year = min(years, key=lambda y: abs(H_series[y] - h_star))
    idx = years.index(closest_year)
    if idx == 0 or idx == len(years) - 1:
        return {"r_fit": None, "note": "closest-to-H* year is at a data boundary"}

    y_prev, y_next = years[idx - 1], years[idx + 1]
    dh_dt = (H_series[y_next] - H_series[y_prev]) / (y_next - y_prev)
    h = H_series[closest_year]
    denom = h * (1 - h / K)
    if denom <= 0:
        return {"r_fit": None, "note": "H(t) at or beyond K at the closest-to-H* year"}

    return {
        "r_fit": dh_dt / denom,
        "fit_year": closest_year,
        "H_at_fit_year": h,
        "dH_dt": dh_dt,
    }


def run_alexnet_benchmark(data_dir: str = "data") -> dict[str, object]:
    """Runs the H*-crossing-at-2012 benchmark and the r-fit calibration."""
    series = DataLoader(data_dir).load_all()
    H_series = CompositeIndex().compute(series)
    crep_engine = CREPAIEmergence()
    h_star = crep_engine.h_star()

    r_fit_result = fit_r(H_series, h_star)

    closest_year = min(H_series, key=lambda y: abs(H_series[y] - h_star))
    h_crossing_near_2012 = abs(closest_year - ALEXNET_YEAR) <= 2

    return {
        "H_star": h_star,
        "H_at_2012": H_series.get(ALEXNET_YEAR),
        "year_closest_to_H_star": closest_year,
        "h_crossing_near_2012": h_crossing_near_2012,
        "r_initial_estimate": R_INITIAL_ESTIMATE,
        **r_fit_result,
    }


if __name__ == "__main__":
    import json

    print(json.dumps(run_alexnet_benchmark(), indent=2, default=str))
