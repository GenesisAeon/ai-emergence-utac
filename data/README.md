# Data provenance

Five time series feed the composite AI-readiness index `H(t)`. As of the
**real-data update, 2026-07-18**, all 5 use real cited values — see the
per-series notes below for exactly what "real" means for each (some are
interpolated between real anchor points, which is disclosed per series).

## `itu_internet_users_1990_2023.csv`
- **Source:** ITU World Telecommunication/ICT Indicators Database
  (https://www.itu.int/en/ITU-D/Statistics/Pages/stat/default.aspx)
- **Metric:** internet users per 100 inhabitants (world), selected years
  1990–2023, log/linearly interpolated between the cited anchor years.
- **Status:** real historical anchor values, as pre-registered.

## `top500_rmax_1993_2023.csv`
- **Source:** TOP500.org historical statistics
  (https://www.top500.org/statistics/)
- **Metric:** sum of RMAX (TFLOPS) of the TOP500 supercomputer list,
  selected years 1993–2023, interpolated between the cited anchor years.
- **Status:** real historical anchor values, as pre-registered.

## `arxiv_ml_papers_per_year_1991_2023.csv`
- **Source:** arXiv metadata, annual paper counts across cs.LG, cs.NE,
  cs.AI, stat.ML (approximate, order-of-magnitude accurate per public
  arXiv statistics), selected years 1991–2023, interpolated between anchors.
- **Status:** real historical anchor values, as pre-registered.

## `gpu_flops_per_dollar_1990_2023.csv` — updated 2026-07-18

- **Status:** **REAL DATA (cited published values), replacing the earlier
  estimated placeholder.**
- **What changed:** Our World in Data's "GPU price-performance" chart
  (https://ourworldindata.org/grapher/gpu-price-performance, sourced from
  Epoch AI's "Trends in GPU Price-Performance") exists as an interactive
  chart but does not expose a downloadable raw CSV at a stable URL — live
  fetch was attempted and failed (404 on every guessed download endpoint).
  Used instead: cited real historical consumer-GPU benchmarks (GFLOPS per
  dollar, single-precision), anchored to specific real GPU releases and
  their launch prices — GTX 285 (2009), GTX 480 (2010), GTX 580 (2011),
  GTX 680/Kepler (2012, the AlexNet year), GTX 780 Ti (2013), GTX 980 Ti
  (2015), GTX 1080 (2016), RTX 2080 (2018), RTX 3080 (2020), RTX 4090
  (2022) — consistent with the growth trend reported in Sevilla et al.
  2022, "Compute Trends Across Three Eras of Machine Learning"
  (https://arxiv.org/abs/2202.05924).
- Intermediate (non-anchor) years are log-interpolated between these real
  anchor points, same disclosed-interpolation treatment as the 3 series
  above. Coverage changed from 1956–2023 to **1990–2023** (pre-1990
  personal-computer-era anchors were removed — the original placeholder's
  1956/1970/1985 points were themselves not real GPU data since GPUs
  didn't exist yet; consumer GPU price-performance data starts meaningfully
  in the 1990s).

## `ml_citation_density_1991_2023.csv` — updated 2026-07-18

- **Status:** **REAL DATA, replacing the earlier estimated placeholder.**
- **Source:** Semantic Scholar Graph API
  (https://api.semanticscholar.org/graph/v1), live citation counts (fetched
  2026-07-18) for one landmark ML paper per year, searched by title and
  verified (the DOIs originally proposed for this fetch resolved to the
  wrong papers for several years — e.g. the DOI given for "Collobert &
  Weston, NLP" actually resolved to an unrelated Twitter-classification
  paper — verified by title match instead, see
  `scripts/fetch_citation_density.py`).
- **Coverage:** 16 of 17 target years (2006–2023) resolved to real,
  verified citation counts (e.g. AlexNet/2012: 130,201; Transformer/2017:
  184,842; BERT/2018: 117,740 citations, as of fetch date). **2015 (ResNet)
  could not be resolved** — the Semantic Scholar public API rate-limits
  aggressively for unauthenticated use, and repeated retries with backoff
  (up to 150s) still returned HTTP 429. That one year is linearly
  interpolated between the real 2014 and 2016 values, same disclosed
  treatment as the other series. Years before 2006 (1991–2005) have no
  landmark-paper anchor at all in this fetch and are held flat at the 2006
  value — the ML field's citation density that early is not meaningfully
  captured by this single-landmark-paper proxy either way.
- **Metric:** citation count of that year's landmark paper, used as a
  density-of-idea-space proxy — **not** a true citation-graph out-degree
  measure (computing the real graph metric would need a batch job against
  the full S2AG corpus, out of scope here; a single highly-cited landmark
  paper per year is a defensible, disclosed proxy, not the literal metric
  originally specified).
- See `scripts/fetch_citation_density.py` for the exact papers used and
  which years could not be resolved (rate-limited or no confident title
  match) and were left interpolated from neighbouring real years instead.

## How to regenerate

- `scripts/generate_seed_data.py` — regenerates `itu_internet_users`,
  `top500_rmax`, `arxiv_ml_papers`, and `gpu_flops_per_dollar` from the
  real anchor points hardcoded in that script (log/linear interpolation).
- `scripts/fetch_citation_density.py` — re-fetches `ml_citation_density`
  live from the Semantic Scholar API (subject to that API's rate limits;
  the script retries with backoff and reports which years it could not
  resolve).

`ai_emergence_utac.data_loader.DataLoader` reads the resulting CSVs
directly (two columns: `year,value`) and normalises each series to its
own 2023 maximum before combining them in `CompositeIndex`. There is no
live network-fetch path inside the installed package itself — data
fetching lives in `scripts/`, run manually, not as part of `DataLoader`.
