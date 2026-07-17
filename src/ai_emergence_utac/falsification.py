"""Implements the three pre-registered falsification tests (see epistemic_status.md).

These tests run against the actual data — they can FAIL, and that is a
valid scientific result. Do not adjust the thresholds here to make a test
pass; amend epistemic_status.md and CHANGELOG.md ("Pre-registration
amendment") instead, and only for genuinely new reasoning, never to match
an inconvenient result.
"""

from __future__ import annotations

from ai_emergence_utac.constants import ALEXNET_YEAR


class FalsificationTests:
    """Implements the three pre-registered falsification tests."""

    def test_h1_gamma_peak_before_2012(
        self, gamma_series: dict[int, float]
    ) -> dict[str, object]:
        """H1: argmax(Gamma) in [2008, 2012]."""
        peak_year = max(gamma_series, key=lambda y: gamma_series[y])
        peak_gamma = gamma_series[peak_year]
        passed = 2008 <= peak_year <= ALEXNET_YEAR
        return {"passed": passed, "peak_year": peak_year, "peak_gamma": peak_gamma}

    def test_h2_critical_slowing_down(
        self,
        tau_series: dict[int, float],
        window: tuple[int, int] = (2005, 2011),
    ) -> dict[str, object]:
        """H2: positive slope in tau(t) for `window` (p < 0.05)."""
        from scipy import stats

        years = [y for y in sorted(tau_series) if window[0] <= y <= window[1]]
        values = [tau_series[y] for y in years]
        if len(years) < 3:
            return {
                "passed": False,
                "slope": None,
                "p_value": None,
                "r_squared": None,
                "note": f"fewer than 3 data points in {window}",
            }
        result = stats.linregress(years, values)
        passed = bool(result.slope > 0 and result.pvalue < 0.05)
        return {
            "passed": passed,
            "slope": float(result.slope),
            "p_value": float(result.pvalue),
            "r_squared": float(result.rvalue**2),
        }

    def test_h3_variance_increase(
        self,
        variance_series: dict[int, float],
        window: tuple[int, int] = (2008, 2011),
    ) -> dict[str, object]:
        """H3: rolling variance monotonically increasing in `window`."""
        years = [y for y in sorted(variance_series) if window[0] <= y <= window[1]]
        values = [variance_series[y] for y in years]
        if len(values) < 2:
            return {
                "passed": False,
                "monotonic": False,
                "trend": values,
                "note": f"fewer than 2 data points in {window}",
            }
        monotonic = all(b >= a for a, b in zip(values, values[1:], strict=False))
        return {"passed": monotonic, "monotonic": monotonic, "trend": values}

    def run_all(
        self,
        gamma_series: dict[int, float],
        tau_series: dict[int, float],
        variance_series: dict[int, float],
    ) -> dict[str, dict[str, object]]:
        """Runs all three tests. Result is the same regardless of pass/fail."""
        return {
            "H1_gamma_peak_before_2012": self.test_h1_gamma_peak_before_2012(gamma_series),
            "H2_critical_slowing_down": self.test_h2_critical_slowing_down(tau_series),
            "H3_variance_increase": self.test_h3_variance_increase(variance_series),
        }
