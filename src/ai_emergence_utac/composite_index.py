"""H(t) — composite AI-readiness index from the 5 normalised series."""

from __future__ import annotations

from ai_emergence_utac.constants import DEFAULT_WEIGHTS


class CompositeIndexError(ValueError):
    """Raised when weights are malformed or no overlapping years exist."""


class CompositeIndex:
    """H(t) = weighted combination of 5 normalised AI-readiness series.

    Default weights (sum to 1.0, configurable)::

        internet_users:         0.20
        top500:                 0.25
        gpu_price_performance:  0.25
        arxiv_ml:               0.15
        citation_density:       0.15
    """

    DEFAULT_WEIGHTS: dict[str, float] = DEFAULT_WEIGHTS

    def compute(
        self,
        series: dict[str, dict[int, float]],
        weights: dict[str, float] | None = None,
    ) -> dict[int, float]:
        """Returns H(t) for all years where all series overlap."""
        weights = weights or self.DEFAULT_WEIGHTS
        total_weight = sum(weights.values())
        if abs(total_weight - 1.0) > 1e-6:
            raise CompositeIndexError(
                f"Weights must sum to 1.0, got {total_weight!r}: {weights!r}"
            )
        missing = set(weights) - set(series)
        if missing:
            raise CompositeIndexError(f"No data provided for series: {sorted(missing)}")

        common_years = set.intersection(*(set(series[name]) for name in weights))
        if not common_years:
            raise CompositeIndexError("No overlapping years across all 5 series.")

        return {
            year: sum(weights[name] * series[name][year] for name in weights)
            for year in sorted(common_years)
        }
