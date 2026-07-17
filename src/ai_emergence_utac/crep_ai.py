"""CREP tensor (C, R, E, P, Γ) for the AI-emergence domain.

  C_ai = coherence of the 5 series — do they co-evolve as one system?
         mean pairwise Pearson r over a trailing 5-year window.

  R_ai = proximity of H to H* (resonance at criticality)
         = 1 - |H(t) - H*| / H*

  E_ai = arXiv ML paper-growth emergence signal
         = whether growth accelerates (d^2N/dt^2 > 0), squashed to [0,1] via tanh.

  P_ai = citation-network richness (idea-space density)
         = the normalised citation-density series value itself.

  Γ    = (C · R · E · P)^(1/4)  [canonical GenesisAeon CREP formula,
         see genesis_os.core.crep.CREPScore.gamma]

H*/circularity note: H* = K * tanh(sigma * Gamma) is a UTAC *model*
parameter, not a per-year output — using each year's own not-yet-computed
Gamma to define that same year's H* is circular and (empirically, verified
during development) unstable: naive per-year fixed-point iteration collapses
to the degenerate Gamma=0 attractor for years where H(t) is far from the
initial guess. Instead, H* is calibrated ONCE from a target Gamma (default:
the hypothesised ~0.25 "triple-universality" value from epistemic_status.md,
overridable once benchmarks/alexnet_2012.py's r-fit produces a calibrated
value) and held fixed while computing R_ai(t) across all years.
"""

from __future__ import annotations

import math

from ai_emergence_utac.constants import K

_COHERENCE_WINDOW = 5

#: Hypothesised Gamma used to calibrate the fixed H* target — see module
#: docstring. Not a measured value; see epistemic_status.md.
DEFAULT_GAMMA_TARGET = 0.25


def _pearson(x: list[float], y: list[float]) -> float:
    n = len(x)
    if n < 2:
        return 0.0
    mean_x, mean_y = sum(x) / n, sum(y) / n
    cov = sum((xi - mean_x) * (yi - mean_y) for xi, yi in zip(x, y, strict=True))
    var_x = sum((xi - mean_x) ** 2 for xi in x)
    var_y = sum((yi - mean_y) ** 2 for yi in y)
    denom = (var_x * var_y) ** 0.5
    if denom == 0:
        return 0.0
    return cov / denom


class CREPAIEmergence:
    """CREP tensor for the AI-emergence domain."""

    def __init__(self, gamma_target: float = DEFAULT_GAMMA_TARGET) -> None:
        self.gamma_target = gamma_target

    def h_star(self, sigma: float = 2.2) -> float:
        """The fixed, calibrated UTAC threshold H* = K * tanh(sigma * gamma_target)."""
        return K * math.tanh(sigma * self.gamma_target)

    def _coherence(
        self, year: int, all_series: dict[str, dict[int, float]], years: list[int]
    ) -> float:
        window_years = [y for y in years if year - _COHERENCE_WINDOW + 1 <= y <= year]
        if len(window_years) < 3:
            return 0.0
        names = list(all_series)
        correlations = []
        for i in range(len(names)):
            for j in range(i + 1, len(names)):
                xi = [all_series[names[i]][y] for y in window_years]
                yi = [all_series[names[j]][y] for y in window_years]
                correlations.append(_pearson(xi, yi))
        if not correlations:
            return 0.0
        mean_r = sum(correlations) / len(correlations)
        # Pearson r in [-1, 1] -> squash to [0, 1]; co-movement is what
        # "coherence" measures, so a strong negative correlation is treated
        # as low (not high) coherence.
        return max(0.0, mean_r)

    def _emergence(
        self, year: int, arxiv_series: dict[int, float], years: list[int]
    ) -> float:
        idx = years.index(year)
        if idx < 2:
            return 0.0
        y0, y1, y2 = years[idx - 2], years[idx - 1], year
        n0, n1, n2 = arxiv_series[y0], arxiv_series[y1], arxiv_series[y2]
        second_diff = (n2 - n1) - (n1 - n0)
        return (math.tanh(second_diff * 10.0) + 1.0) / 2.0

    def compute(
        self,
        H_series: dict[int, float],
        all_series: dict[str, dict[int, float]],
        sigma: float = 2.2,
    ) -> dict[int, dict[str, float]]:
        """Returns {year: {"C", "R", "E", "P", "Gamma"}} for every year in H_series."""
        years = sorted(H_series)
        arxiv_series = all_series["arxiv_ml"]
        citation_series = all_series["citation_density"]

        h_star = self.h_star(sigma)

        result: dict[int, dict[str, float]] = {}
        for year in years:
            c = self._coherence(year, all_series, years)
            e = self._emergence(year, arxiv_series, years)
            p = citation_series.get(year, 0.0)
            r = max(0.0, 1.0 - abs(H_series[year] - h_star) / h_star) if h_star > 0 else 0.0

            gamma = (max(c, 1e-12) * max(r, 1e-12) * max(e, 1e-12) * max(p, 1e-12)) ** 0.25

            result[year] = {"C": c, "R": r, "E": e, "P": p, "Gamma": gamma}
        return result
