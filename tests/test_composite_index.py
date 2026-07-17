"""Tests for CompositeIndex."""

from __future__ import annotations

import pytest

from ai_emergence_utac.composite_index import CompositeIndex, CompositeIndexError


def _toy_series():
    return {
        "internet_users": {2010: 0.2, 2011: 0.3, 2012: 0.4},
        "top500": {2010: 0.1, 2011: 0.2, 2012: 0.3},
        "gpu_price_performance": {2010: 0.15, 2011: 0.25, 2012: 0.35},
        "arxiv_ml": {2010: 0.5, 2011: 0.6, 2012: 0.7},
        "citation_density": {2010: 0.3, 2011: 0.4, 2012: 0.5},
    }


def test_compute_returns_all_overlapping_years():
    H = CompositeIndex().compute(_toy_series())
    assert set(H) == {2010, 2011, 2012}


def test_compute_is_weighted_average():
    series = _toy_series()
    H = CompositeIndex().compute(series)
    weights = CompositeIndex.DEFAULT_WEIGHTS
    expected_2010 = sum(weights[name] * series[name][2010] for name in weights)
    assert H[2010] == pytest.approx(expected_2010)


def test_compute_restricts_to_common_years():
    series = _toy_series()
    series["top500"] = {2011: 0.2, 2012: 0.3}  # missing 2010
    H = CompositeIndex().compute(series)
    assert set(H) == {2011, 2012}


def test_weights_must_sum_to_one():
    with pytest.raises(CompositeIndexError):
        CompositeIndex().compute(_toy_series(), weights={"internet_users": 0.5})


def test_missing_series_raises():
    series = _toy_series()
    del series["arxiv_ml"]
    with pytest.raises(CompositeIndexError):
        CompositeIndex().compute(series)
