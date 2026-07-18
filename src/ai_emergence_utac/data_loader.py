"""Loads and normalises the 5 AI-emergence data series.

All series are read from bundled CSVs under ``data/`` (offline-only for
now — no live network fetch is implemented, see ``data/README.md``) and
normalised to their own maximum value before use, so each series ends up
in [0, 1].

Note: normalising by *max*, not by "the 2023 value" specifically — an
earlier version of this normalised by the 2023 value, which silently
assumed every series is a monotonic-growth curve peaking at the present.
That assumption breaks for ``citation_density`` once it uses real,
time-adjusted citation-rate data (a landmark paper's peak *annual*
citation rate is typically several years *after* publication, not at
"today" for the newest paper in the series, which is structurally the
least-cited so far simply for lacking time to accumulate citations). For
the other 4 series, which genuinely are monotonic-growth curves, the max
still falls at 2023 anyway — so this is a strict generalisation, not a
behaviour change for those.
"""

from __future__ import annotations

import csv
from pathlib import Path

from ai_emergence_utac.constants import DATA_FILES


class DataLoaderError(RuntimeError):
    """Raised when a required data file is missing or malformed."""


class DataLoader:
    """Loads and validates all 5 AI-emergence data series.

    Falls back to the bundled seed CSVs under ``data_dir`` — this package
    does not currently fetch live data over the network.
    """

    def __init__(self, data_dir: str | Path = "data") -> None:
        self.data_dir = Path(data_dir)

    def _load_csv(self, filename: str) -> dict[int, float]:
        path = self.data_dir / filename
        if not path.exists():
            raise DataLoaderError(
                f"Missing data file: {path}. Run "
                f"'python scripts/generate_seed_data.py' to (re)create the "
                f"bundled seed CSVs, or see data/README.md for real sources."
            )
        series: dict[int, float] = {}
        with open(path, encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                series[int(row["year"])] = float(row["value"])
        if not series:
            raise DataLoaderError(f"Data file {path} contained no rows.")
        return series

    @staticmethod
    def _normalise(series: dict[int, float]) -> dict[int, float]:
        ceiling = max(series.values())
        if ceiling <= 0:
            raise DataLoaderError("Normalisation ceiling must be positive.")
        return {year: value / ceiling for year, value in series.items()}

    def load_internet_users(self) -> dict[int, float]:
        return self._normalise(self._load_csv(DATA_FILES["internet_users"]))

    def load_top500(self) -> dict[int, float]:
        return self._normalise(self._load_csv(DATA_FILES["top500"]))

    def load_gpu_price_performance(self) -> dict[int, float]:
        return self._normalise(self._load_csv(DATA_FILES["gpu_price_performance"]))

    def load_arxiv_ml(self) -> dict[int, float]:
        return self._normalise(self._load_csv(DATA_FILES["arxiv_ml"]))

    def load_citation_density(self) -> dict[int, float]:
        return self._normalise(self._load_csv(DATA_FILES["citation_density"]))

    def load_all(self) -> dict[str, dict[int, float]]:
        """Returns all 5 series, each normalised to [0, 1] (2023 == 1.0)."""
        return {
            "internet_users": self.load_internet_users(),
            "top500": self.load_top500(),
            "gpu_price_performance": self.load_gpu_price_performance(),
            "arxiv_ml": self.load_arxiv_ml(),
            "citation_density": self.load_citation_density(),
        }
