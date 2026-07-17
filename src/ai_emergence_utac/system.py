"""AIEmergenceUTAC — Diamond Interface main class for ai-emergence-utac (P51).

Implements all 5 standard Diamond methods + get_resilience_state() (6th).

Usage::

    ae = AIEmergenceUTAC()
    result = ae.run_cycle()       # loads data, runs UTAC, runs falsification tests
    crep = ae.get_crep_state()    # CREP at the last computed year
    print(ae.falsification_report())
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from resilience_core import ResilienceCore

from ai_emergence_utac.composite_index import CompositeIndex
from ai_emergence_utac.constants import COLLAPSE_THRESHOLD, GAMMA_MAX, SIGMA
from ai_emergence_utac.crep_ai import DEFAULT_GAMMA_TARGET, CREPAIEmergence
from ai_emergence_utac.criticality_signals import CriticalitySignals
from ai_emergence_utac.data_loader import DataLoader
from ai_emergence_utac.falsification import FalsificationTests


@dataclass
class AIEmergenceState:
    """State of the AI-emergence UTAC system at time t."""

    year: int
    H: float
    H_star: float
    Gamma: float
    rho: float
    recovery_time: float
    rolling_variance: float | None
    is_phase_event: bool
    components: dict[str, float]


class AIEmergenceUTAC:
    """Diamond Interface main class for ai-emergence-utac."""

    def __init__(
        self,
        data_dir: str = "data",
        r: float = 0.15,
        sigma: float = SIGMA,
        gamma_max: float = GAMMA_MAX,
        gamma_target: float = DEFAULT_GAMMA_TARGET,
    ) -> None:
        self.data_dir = data_dir
        self.r = r
        self.sigma = sigma
        self.gamma_max = gamma_max
        self.gamma_target = gamma_target
        self._history: list[AIEmergenceState] = []
        self._falsification_results: dict[str, dict[str, Any]] | None = None
        self._resilience_core = ResilienceCore(domain="ai_emergence", sigma=sigma)

    def run_cycle(self, year_range: tuple[int, int] = (1991, 2023)) -> dict[str, Any]:
        """Full pipeline: load data, compute H/Gamma/criticality signals,
        run pre-registered falsification tests, return a summary dict.
        """
        series = DataLoader(self.data_dir).load_all()
        H_series = CompositeIndex().compute(series)
        H_series = {y: v for y, v in H_series.items() if year_range[0] <= y <= year_range[1]}

        crep_engine = CREPAIEmergence(gamma_target=self.gamma_target)
        crep = crep_engine.compute(H_series, series, sigma=self.sigma)
        signals = CriticalitySignals()
        gamma_series = signals.gamma_trajectory(crep)
        tau_series = signals.recovery_time(gamma_series, r=self.r, sigma=self.sigma)
        variance_series = signals.rolling_variance(H_series)

        h_star = crep_engine.h_star(self.sigma)

        years = sorted(H_series)
        self._history = []
        for i, year in enumerate(years):
            gamma = gamma_series[year]
            cycle_result = self._resilience_core.run_cycle(gamma=gamma)

            prev_h = H_series[years[i - 1]] if i > 0 else None
            is_phase_event = (
                prev_h is not None
                and (prev_h - h_star) * (H_series[year] - h_star) < 0
            )

            self._history.append(
                AIEmergenceState(
                    year=year,
                    H=H_series[year],
                    H_star=h_star,
                    Gamma=gamma,
                    rho=cycle_result["rho"],
                    recovery_time=cycle_result["recovery_time"],
                    rolling_variance=variance_series.get(year),
                    is_phase_event=is_phase_event,
                    components=crep[year],
                )
            )

        tests = FalsificationTests()
        self._falsification_results = tests.run_all(gamma_series, tau_series, variance_series)

        gamma_at_alexnet = gamma_series.get(2012)

        return {
            "years": years,
            "H": H_series,
            "Gamma": gamma_series,
            "phase_events": self.get_phase_events(),
            "falsification": self._falsification_results,
            "Gamma_at_2012": gamma_at_alexnet,
        }

    def get_crep_state(self) -> dict[str, float]:
        """CREP state at most recent year in history.

        Raises:
            NotConvergedError: if run_cycle() has not been called yet
                (Gamma is an attractor, not a t=0 value — see
                contracts/diamond.interface.yaml).
        """
        self._require_converged("get_crep_state")
        last = self._history[-1]
        return {**last.components, "Gamma": last.Gamma}

    def get_utac_state(self) -> dict[str, float]:
        """UTAC state at most recent year.

        Raises:
            NotConvergedError: if run_cycle() has not been called yet.
        """
        self._require_converged("get_utac_state")
        last = self._history[-1]
        return {"H": last.H, "H_star": last.H_star, "K_eff": 1.0}

    def _require_converged(self, method: str) -> None:
        if not self._history:
            from diamond_setup.protocol import NotConvergedError

            raise NotConvergedError(method)

    def get_phase_events(self) -> list[dict[str, Any]]:
        """Returns years where H(t) crossed H*.

        The 2012 AlexNet year should appear here if H1 is supported.
        """
        return [
            {
                "type": "H_star_crossing",
                "year": s.year,
                "H": s.H,
                "H_star": s.H_star,
                "Gamma": s.Gamma,
            }
            for s in self._history
            if s.is_phase_event
        ]

    def get_resilience_state(self) -> dict[str, Any]:
        """6th Diamond method — Rho_ai from resilience-core."""
        if not self._history:
            return {"rho": None, "implemented": True}
        last = self._history[-1]
        return {
            "rho": last.rho,
            "recovery_time": last.recovery_time,
            "near_collapse": last.rho < COLLAPSE_THRESHOLD,
            "implemented": True,
        }

    def to_zenodo_record(self) -> dict[str, Any]:
        return {
            "title": "ai-emergence-utac — P51: UTAC model of AI emergence as a phase transition",
            "description": (
                "Models the emergence of modern artificial intelligence "
                "(benchmark: AlexNet 2012) as a UTAC phase transition in "
                "three coupled time series: global connectivity density "
                "(ITU internet users), compute density (TOP500/GPU "
                "price-performance), and idea-space density (arXiv ML "
                "papers x citation network). Pre-registered falsification "
                "criteria: Gamma_ai peaks before 2012, critical slowing down "
                "detectable in 2008-2011, rolling variance increases before "
                "2012. GenesisAeon P51."
            ),
            "creators": [{"name": "Römer, Johann", "affiliation": "MOR Research Collective"}],
            "communities": [{"identifier": "genesisaeon"}],
            "related_identifiers": [
                {
                    "identifier": "10.5281/zenodo.19645351",
                    "relation": "isPartOf",
                    "scheme": "doi",
                }
            ],
        }

    def falsification_report(self) -> str:
        """Human-readable summary of all three falsification test results."""
        if not self._falsification_results:
            return "run_cycle() must be called first."
        lines = ["=== AI-EMERGENCE-UTAC FALSIFICATION REPORT ===\n"]
        for test, result in self._falsification_results.items():
            status = "SUPPORTED" if result.get("passed") else "FALSIFIED"
            lines.append(f"[{status}] {test}: {result}")
        return "\n".join(lines)

    @property
    def cycles_completed(self) -> int:
        return len(self._history)
