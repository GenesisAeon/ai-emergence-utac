"""Loads and normalises the 5 AI-emergence data series.

All series are read from bundled CSVs under ``data/`` (offline-only for
now — no live network fetch is implemented, see ``data/README.md``) and
normalised to their own 2023 maximum before use, so each series ends up
in [0, 1] with 2023 == 1.0.
"""

from __future__ import annotations

import csv
from pathlib import Path

from ai_emergence_utac.constants import DATA_FILES

_NORMALISATION_YEAR = 2023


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
        if _NORMALISATION_YEAR in series:
            ceiling = series[_NORMALISATION_YEAR]
        else:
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
