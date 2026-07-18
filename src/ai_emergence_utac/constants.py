"""Shared constants for the AI-emergence UTAC model (P51)."""

from __future__ import annotations

#: Standard GenesisAeon CREP coupling constant, used in tanh(sigma * Gamma).
SIGMA: float = 2.2

#: Maximum observed Gamma across the CREP Atlas (matches resilience-core's
#: GAMMA_MAX — ERA5 Arctic, the most saturated system observed so far).
GAMMA_MAX: float = 0.920

#: Composite index normalisation ceiling.
K: float = 1.0

#: Data files this package expects to find under data/, keyed by the
#: DataLoader method name that reads them.
DATA_FILES: dict[str, str] = {
    "internet_users": "itu_internet_users_1990_2023.csv",
    "top500": "top500_rmax_1993_2023.csv",
    "gpu_price_performance": "gpu_flops_per_dollar_1990_2023.csv",
    "arxiv_ml": "arxiv_ml_papers_per_year_1991_2023.csv",
    "citation_density": "ml_citation_density_1991_2023.csv",
}

#: Default composite-index weights. Sum to 1.0.
DEFAULT_WEIGHTS: dict[str, float] = {
    "internet_users": 0.20,
    "top500": 0.25,
    "gpu_price_performance": 0.25,
    "arxiv_ml": 0.15,
    "citation_density": 0.15,
}

#: The AlexNet ImageNet breakthrough — the phase-transition benchmark year
#: this whole package is testing against.
ALEXNET_YEAR: int = 2012

#: Initial AI-readiness growth-rate estimate (per year), pending calibration
#: from the actual composite H(t) series — see benchmarks/alexnet_2012.py.
R_INITIAL_ESTIMATE: float = 0.15

#: Frame-Principle-style near-collapse threshold, matches resilience-core's
#: SIGMA_PHI (1/16).
COLLAPSE_THRESHOLD: float = 1.0 / 16.0
