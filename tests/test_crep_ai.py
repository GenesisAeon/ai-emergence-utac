"""Tests for CREPAIEmergence."""

from __future__ import annotations

import math

from ai_emergence_utac.crep_ai import CREPAIEmergence


def _series(n_years: int = 10, start: int = 2000):
    years = range(start, start + n_years)
    return {
        "internet_users": {y: 0.05 * (y - start + 1) for y in years},
        "top500": {y: 0.04 * (y - start + 1) for y in years},
        "gpu_price_performance": {y: 0.03 * (y - start + 1) for y in years},
        "arxiv_ml": {y: 100 * (y - start + 1) ** 2 for y in years},
        "citation_density": {y: 0.02 * (y - start + 1) for y in years},
    }


def _H(series):
    years = sorted(series["internet_users"])
    return {y: sum(series[name][y] for name in series) / len(series) for y in years}


def test_compute_returns_all_h_years():
    series = _series()
    H = _H(series)
    result = CREPAIEmergence().compute(H, series)
    assert set(result) == set(H)


def test_components_are_bounded_0_1():
    series = _series()
    H = _H(series)
    result = CREPAIEmergence().compute(H, series)
    for values in result.values():
        for key in ("C", "R", "E", "P"):
            assert 0.0 <= values[key] <= 1.0, f"{key}={values[key]!r} out of [0,1]"


def test_gamma_is_positive_when_all_components_positive():
    series = _series()
    H = _H(series)
    result = CREPAIEmergence().compute(H, series)
    # co-moving, monotonically increasing series should give non-trivial Gamma
    # for years where the coherence window has enough history
    last_year = max(result)
    assert result[last_year]["Gamma"] > 0


def test_h_star_matches_tanh_formula():
    crep = CREPAIEmergence(gamma_target=0.25)
    expected = math.tanh(2.2 * 0.25)
    assert crep.h_star(sigma=2.2) == expected


def test_coherence_zero_with_insufficient_history():
    series = _series(n_years=2)
    H = _H(series)
    result = CREPAIEmergence().compute(H, series)
    first_year = min(result)
    assert result[first_year]["C"] == 0.0
