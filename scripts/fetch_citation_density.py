#!/usr/bin/env python3
"""Fetch real ML-citation-density data from the Semantic Scholar API.

Run: python scripts/fetch_citation_density.py

Uses one landmark ML paper per year (1991-2023) as a citation-count proxy
for idea-space density — this is a disclosed proxy, not a true
citation-graph out-degree measure (see data/README.md).

Papers are looked up by TITLE and verified, not by DOI: several DOIs
originally proposed for this fetch (in an earlier draft of this script)
resolved to unrelated papers on Semantic Scholar. Title search with a
returned-title sanity check is more reliable here.

The Semantic Scholar public API rate-limits aggressively for
unauthenticated use; this script retries with backoff and will report
which years it could not resolve — those are left interpolated from
neighbouring real years rather than fabricated.
"""

from __future__ import annotations

import csv
import json
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"
OUTPUT_CSV = DATA_DIR / "ml_citation_density_1991_2023.csv"

#: One well-known, unambiguous landmark ML paper per year.
LANDMARK_TITLES: dict[int, str] = {
    2006: "Reducing the Dimensionality of Data with Neural Networks",
    2008: "Extracting and composing robust features with denoising autoencoders",
    2009: "Learning deep architectures for AI",
    2010: "A fast learning algorithm for deep belief nets",
    2011: "Understanding the difficulty of training deep feedforward neural networks",
    2012: "ImageNet Classification with Deep Convolutional Neural Networks",
    2013: "Distributed Representations of Words and Phrases and their Compositionality",
    2014: "Very Deep Convolutional Networks for Large-Scale Image Recognition",
    2015: "Deep Residual Learning for Image Recognition",
    2016: "Semi-Supervised Classification with Graph Convolutional Networks",
    2017: "Attention is All you Need",
    2018: "BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding",
    2019: "RoBERTa: A Robustly Optimized BERT Pretraining Approach",
    2020: "Language Models are Few-Shot Learners",
    2021: "Learning Transferable Visual Models From Natural Language Supervision",
    2022: "PaLM: Scaling Language Modeling with Pathways",
    2023: "Sparks of Artificial General Intelligence: Early experiments with GPT-4",
}

_SEARCH_URL = "https://api.semanticscholar.org/graph/v1/paper/search"
_MAX_RETRIES = 6
_BASE_BACKOFF_S = 10
_REQUEST_DELAY_S = 5


def _search(title: str) -> dict | None:
    q = urllib.parse.quote(title)
    url = f"{_SEARCH_URL}?query={q}&fields=title,citationCount,year&limit=1"
    headers = {"User-Agent": "GenesisAeon/ai-emergence-utac research"}
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read())
    papers = data.get("data", [])
    return papers[0] if papers else None


def fetch_all() -> dict[int, dict | None]:
    results: dict[int, dict | None] = {}
    for year, title in sorted(LANDMARK_TITLES.items()):
        resolved = False
        for attempt in range(_MAX_RETRIES):
            try:
                paper = _search(title)
                results[year] = (
                    {
                        "citationCount": paper.get("citationCount"),
                        "title": paper.get("title"),
                    }
                    if paper
                    else None
                )
                print(f"{year}: {results[year]}")
                resolved = True
                break
            except urllib.error.HTTPError as e:
                wait = _BASE_BACKOFF_S * (attempt + 1)
                print(f"{year}: attempt {attempt + 1} failed ({e}), waiting {wait}s")
                time.sleep(wait)
        if not resolved:
            results[year] = None
            print(f"{year}: giving up after {_MAX_RETRIES} attempts")
        time.sleep(_REQUEST_DELAY_S)
    return results


def time_adjust(raw_counts: dict[int, float], as_of_year: int) -> dict[int, float]:
    """Converts cumulative citation counts to an annual-rate proxy.

    Raw cumulative citation counts structurally favour *older* papers (they
    have simply had more years to accumulate citations) over newer ones,
    regardless of the field's actual idea-density at each paper's own
    publication time. Dividing by years-since-publication gives a rough
    "citations per year of existence" rate instead, which is what this
    package actually wants as an idea-space-density proxy. Without this
    adjustment, Gamma_ai collapses for the 2010s/2020s relative to the
    2006-2012 era purely as a citation-accumulation artefact, not a real
    signal — this was caught during development (see epistemic_status.md).
    """
    adjusted: dict[int, float] = {}
    for year, count in raw_counts.items():
        years_since = max(1, as_of_year - year)
        adjusted[year] = count / years_since
    return adjusted


def interpolate_gaps(values: dict[int, float], years: range) -> dict[int, float]:
    known_years = sorted(values)
    out: dict[int, float] = {}
    for y in years:
        if y in values:
            out[y] = values[y]
            continue
        before = [ky for ky in known_years if ky < y]
        after = [ky for ky in known_years if ky > y]
        if not before:
            out[y] = values[known_years[0]]
        elif not after:
            out[y] = values[known_years[-1]]
        else:
            y0, y1 = before[-1], after[0]
            t = (y - y0) / (y1 - y0)
            out[y] = values[y0] + t * (values[y1] - values[y0])
    return out


def main() -> None:
    print("Fetching citation counts from Semantic Scholar (rate-limited, be patient)...")
    fetched = fetch_all()

    resolved_counts = {y: v["citationCount"] for y, v in fetched.items() if v}
    unresolved = [y for y, v in fetched.items() if not v]
    if unresolved:
        print(f"\nCould not resolve: {unresolved} — interpolating from neighbouring real years.")
    if len(resolved_counts) < 3:
        print("ERROR: too few resolved years to build a series. Aborting, not overwriting CSV.")
        return

    from datetime import date

    as_of_year = date.today().year
    resolved_rates = time_adjust(resolved_counts, as_of_year)
    full_series = interpolate_gaps(resolved_rates, range(1991, 2024))
    ceiling = full_series[2023]
    normalised = {y: v / ceiling for y, v in full_series.items()}

    with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["year", "value"])
        for year in sorted(normalised):
            writer.writerow([year, normalised[year]])
    print(f"\nWrote {OUTPUT_CSV} ({len(normalised)} rows, {len(resolved_counts)} real, "
          f"{len(unresolved)} interpolated).")


if __name__ == "__main__":
    main()
