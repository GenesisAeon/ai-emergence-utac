"""Tests for FalsificationTests — tests that run the pre-registered tests."""

from __future__ import annotations

from ai_emergence_utac.falsification import FalsificationTests


def test_h1_passes_when_peak_in_window():
    gamma_series = {2007: 0.1, 2010: 0.4, 2012: 0.5, 2013: 0.2}
    result = FalsificationTests().test_h1_gamma_peak_before_2012(gamma_series)
    assert result["passed"] is True
    assert result["peak_year"] == 2012


def test_h1_fails_when_peak_after_2012():
    gamma_series = {2007: 0.1, 2010: 0.2, 2012: 0.3, 2015: 0.9}
    result = FalsificationTests().test_h1_gamma_peak_before_2012(gamma_series)
    assert result["passed"] is False
    assert result["peak_year"] == 2015


def test_h2_passes_for_clear_increasing_trend():
    tau_series = {y: float(y - 2004) for y in range(2005, 2012)}
    result = FalsificationTests().test_h2_critical_slowing_down(tau_series)
    assert result["passed"] is True
    assert result["slope"] > 0
    assert isinstance(result["passed"], bool)


def test_h2_fails_for_decreasing_trend():
    tau_series = {y: float(2012 - y) for y in range(2005, 2012)}
    result = FalsificationTests().test_h2_critical_slowing_down(tau_series)
    assert result["passed"] is False


def test_h2_handles_insufficient_data():
    result = FalsificationTests().test_h2_critical_slowing_down({2010: 1.0})
    assert result["passed"] is False
    assert result["slope"] is None


def test_h3_passes_for_monotonic_increase():
    variance_series = {2008: 0.1, 2009: 0.2, 2010: 0.3, 2011: 0.4}
    result = FalsificationTests().test_h3_variance_increase(variance_series)
    assert result["passed"] is True


def test_h3_fails_for_decrease():
    variance_series = {2008: 0.4, 2009: 0.3, 2010: 0.2, 2011: 0.1}
    result = FalsificationTests().test_h3_variance_increase(variance_series)
    assert result["passed"] is False


def test_run_all_returns_three_named_results():
    tests = FalsificationTests()
    gamma_series = dict.fromkeys(range(2005, 2013), 0.3)
    tau_series = {y: float(y - 2004) for y in range(2005, 2012)}
    variance_series = {2008: 0.1, 2009: 0.2, 2010: 0.3, 2011: 0.4}
    result = tests.run_all(gamma_series, tau_series, variance_series)
    assert set(result) == {
        "H1_gamma_peak_before_2012",
        "H2_critical_slowing_down",
        "H3_variance_increase",
    }
