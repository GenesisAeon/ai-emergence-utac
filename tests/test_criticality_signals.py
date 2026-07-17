"""Tests for CriticalitySignals."""

from __future__ import annotations

import math

import pytest

from ai_emergence_utac.criticality_signals import CriticalitySignals


def test_gamma_trajectory_extracts_gamma():
    crep_series = {2010: {"C": 0.5, "R": 0.5, "E": 0.5, "P": 0.5, "Gamma": 0.3}}
    result = CriticalitySignals().gamma_trajectory(crep_series)
    assert result == {2010: 0.3}


def test_recovery_time_matches_formula():
    gamma_series = {2010: 0.25}
    result = CriticalitySignals().recovery_time(gamma_series, r=0.15, sigma=2.2)
    expected = 1.0 / (0.15 * math.tanh(2.2 * 0.25) ** 2)
    assert result[2010] == pytest.approx(expected)


def test_recovery_time_is_infinite_at_zero_gamma():
    result = CriticalitySignals().recovery_time({2010: 0.0})
    assert result[2010] == math.inf


def test_recovery_time_decreases_as_gamma_increases():
    result = CriticalitySignals().recovery_time({2010: 0.1, 2011: 0.5})
    assert result[2011] < result[2010]


def test_rolling_variance_omits_years_below_window():
    H_series = {2010: 0.1, 2011: 0.2, 2012: 0.3}
    result = CriticalitySignals().rolling_variance(H_series, window=3)
    assert set(result) == {2012}


def test_rolling_variance_of_constant_series_is_zero():
    H_series = dict.fromkeys(range(2010, 2015), 0.5)
    result = CriticalitySignals().rolling_variance(H_series, window=3)
    assert all(v == pytest.approx(0.0) for v in result.values())
