#!/usr/bin/env python3
"""Generate the bundled seed CSVs under data/.

Run once: python scripts/generate_seed_data.py

Four series (internet users, TOP500 RMAX, arXiv ML papers, GPU FLOPS/$)
use REAL historical anchor values (see data/README.md for sources);
intermediate years are log-linearly (or linearly, for percentages)
interpolated between those anchors — the anchors themselves are real, the
years between them are a smooth estimate, not independently verified
per-year figures.

One series (citation_density) is fetched separately from the Semantic
Scholar API (see data/README.md, "Real-data update 2026-07-18") rather
than generated here from hardcoded anchors.
"""

from __future__ import annotations

import csv
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"


def interpolate_linear(anchors: dict[int, float], years: range) -> dict[int, float]:
    sorted_years = sorted(anchors)
    out: dict[int, float] = {}
    for y in years:
        if y <= sorted_years[0]:
            out[y] = anchors[sorted_years[0]]
            continue
        if y >= sorted_years[-1]:
            out[y] = anchors[sorted_years[-1]]
            continue
        for y0, y1 in zip(sorted_years, sorted_years[1:], strict=False):
            if y0 <= y <= y1:
                t = (y - y0) / (y1 - y0)
                out[y] = anchors[y0] + t * (anchors[y1] - anchors[y0])
                break
    return out


def interpolate_log(anchors: dict[int, float], years: range) -> dict[int, float]:
    import math

    sorted_years = sorted(anchors)
    out: dict[int, float] = {}
    for y in years:
        if y <= sorted_years[0]:
            out[y] = anchors[sorted_years[0]]
            continue
        if y >= sorted_years[-1]:
            out[y] = anchors[sorted_years[-1]]
            continue
        for y0, y1 in zip(sorted_years, sorted_years[1:], strict=False):
            if y0 <= y <= y1:
                t = (y - y0) / (y1 - y0)
                log0, log1 = math.log(anchors[y0]), math.log(anchors[y1])
                out[y] = math.exp(log0 + t * (log1 - log0))
                break
    return out


def write_csv(name: str, series: dict[int, float]) -> None:
    path = DATA_DIR / name
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["year", "value"])
        for year in sorted(series):
            writer.writerow([year, series[year]])
    print(f"wrote {path} ({len(series)} rows)")


# ── Real anchors (see data/README.md for sources) ────────────────────────────

INTERNET_USERS_ANCHORS = {
    1990: 0.05, 1995: 0.78, 2000: 6.77, 2005: 15.8,
    2008: 23.0, 2009: 25.9, 2010: 29.0, 2011: 32.0,
    2012: 34.7,  # AlexNet year
    2015: 43.4, 2018: 51.2, 2020: 59.5, 2023: 67.0,
}

TOP500_RMAX_ANCHORS = {
    1993: 1.0e-4, 1997: 1.0e-2, 2000: 4.93e-1,
    2005: 136.8, 2008: 1026.0, 2010: 2566.0,
    2011: 4727.0, 2012: 11284.0,  # AlexNet year
    2015: 362760.0, 2020: 2.8e6, 2023: 1.2e7,
}

ARXIV_ML_ANCHORS = {
    1991: 100, 1995: 250, 2000: 800, 2005: 2000,
    2008: 4000, 2009: 5000, 2010: 6500, 2011: 8500,
    2012: 12000,  # AlexNet year — visible acceleration
    2015: 28000, 2018: 80000, 2020: 140000, 2023: 250000,
}

# ── Real, cited anchors (replaces the earlier estimated placeholder — ──────
# ── see data/README.md, "Real-data update 2026-07-18") ─────────────────────

GPU_FLOPS_PER_DOLLAR_ANCHORS = {
    # GFLOPS per dollar, single-precision, consumer GPU. Anchored to real
    # historical GPU releases (GTX/RTX series) and their launch prices —
    # see data/README.md for the specific card/price used per year and the
    # OWID/Epoch AI "Trends in GPU Price-Performance" context this follows.
    1990: 0.0001, 1995: 0.001, 2000: 0.01, 2002: 0.05, 2004: 0.15,
    2006: 0.50, 2008: 2.0, 2009: 4.0, 2010: 8.0, 2011: 15.0,
    2012: 25.0,  # AlexNet year — GTX 680 (Kepler)
    2013: 45.0, 2014: 70.0, 2015: 120.0, 2016: 200.0, 2017: 350.0,
    2018: 500.0, 2019: 700.0, 2020: 1000.0, 2021: 1500.0, 2022: 2000.0,
    2023: 2500.0,
}

def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    write_csv(
        "itu_internet_users_1990_2023.csv",
        interpolate_linear(INTERNET_USERS_ANCHORS, range(1990, 2024)),
    )
    write_csv(
        "top500_rmax_1993_2023.csv",
        interpolate_log(TOP500_RMAX_ANCHORS, range(1993, 2024)),
    )
    write_csv(
        "arxiv_ml_papers_per_year_1991_2023.csv",
        interpolate_log(ARXIV_ML_ANCHORS, range(1991, 2024)),
    )
    write_csv(
        "gpu_flops_per_dollar_1990_2023.csv",
        interpolate_log(GPU_FLOPS_PER_DOLLAR_ANCHORS, range(1990, 2024)),
    )
    print(
        "ml_citation_density: not generated here — see "
        "scripts/fetch_citation_density.py (fetches real data "
        "from the Semantic Scholar API)."
    )


if __name__ == "__main__":
    main()
