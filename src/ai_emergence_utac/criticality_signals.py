"""The three pre-registered criticality signals (see epistemic_status.md).

1. Gamma trajectory — rising before the phase transition?
2. Recovery time tau(t) = 1/|lambda*(t)| = 1/(r * tanh^2(sigma * Gamma))
   — increasing before the phase transition (critical slowing down)?
3. Rolling 3-year variance of H(t) — increasing before the phase transition?
"""

from __future__ import annotations

import math

from ai_emergence_utac.constants import SIGMA


class CriticalitySignals:
    """Computes the three pre-registered criticality signals."""

    def gamma_trajectory(self, crep_series: dict[int, dict[str, float]]) -> dict[int, float]:
        """Extracts the Gamma_ai(t) series from a CREPAIEmergence.compute() result."""
        return {year: values["Gamma"] for year, values in crep_series.items()}

    def recovery_time(
        self, gamma_series: dict[int, float], r: float = 0.15, sigma: float = SIGMA
    ) -> dict[int, float]:
        """tau(t) = 1 / (r * tanh^2(sigma * Gamma(t))). Returns inf where Gamma == 0."""
        result: dict[int, float] = {}
        for year, gamma in gamma_series.items():
            lam = r * math.tanh(sigma * gamma) ** 2
            result[year] = 1.0 / lam if lam > 1e-10 else math.inf
        return result

    def rolling_variance(self, H_series: dict[int, float], window: int = 3) -> dict[int, float]:
        """Rolling `window`-year (trailing, inclusive) variance of H(t).

        Years with fewer than `window` preceding data points are omitted.
        """
        years = sorted(H_series)
        result: dict[int, float] = {}
        for i, year in enumerate(years):
            if i + 1 < window:
                continue
            window_years = years[i - window + 1 : i + 1]
            values = [H_series[y] for y in window_years]
            mean = sum(values) / len(values)
            variance = sum((v - mean) ** 2 for v in values) / len(values)
            result[year] = variance
        return result
