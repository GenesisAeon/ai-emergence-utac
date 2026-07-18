"""Tests for DataLoader."""

from __future__ import annotations

import pytest

from ai_emergence_utac.data_loader import DataLoader, DataLoaderError


def test_load_all_returns_five_series():
    series = DataLoader(data_dir="data").load_all()
    assert set(series) == {
        "internet_users",
        "top500",
        "gpu_price_performance",
        "arxiv_ml",
        "citation_density",
    }


def test_all_series_normalised_to_own_max():
    """Every series is normalised to its own maximum, not necessarily at
    2023 — that only coincides for genuinely monotonic-growth series (see
    data_loader.py's module docstring for why citation_density differs)."""
    series = DataLoader(data_dir="data").load_all()
    for name, s in series.items():
        assert max(s.values()) == pytest.approx(1.0), f"{name} not normalised to max==1.0"


def test_growth_series_peak_at_2023():
    """The 4 genuinely monotonic-growth series should still peak at 2023."""
    series = DataLoader(data_dir="data").load_all()
    for name in ("internet_users", "top500", "gpu_price_performance", "arxiv_ml"):
        assert series[name][2023] == pytest.approx(1.0), f"{name} not at 1.0 at 2023"


def test_all_values_non_negative():
    series = DataLoader(data_dir="data").load_all()
    for s in series.values():
        assert all(v >= 0 for v in s.values())


def test_missing_file_raises_data_loader_error(tmp_path):
    loader = DataLoader(data_dir=tmp_path)
    with pytest.raises(DataLoaderError):
        loader.load_internet_users()


def test_series_keyed_by_int_year():
    series = DataLoader(data_dir="data").load_internet_users()
    assert all(isinstance(year, int) for year in series)
