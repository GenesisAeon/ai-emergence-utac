# Data provenance

Five time series feed the composite AI-readiness index `H(t)`. **Three are
real historical values with cited sources. Two ship as clearly-labelled
placeholder estimates** because this package was built in an environment
without internet/API access to the primary sources — replacing them with
real sourced data is the single most important open task before treating
any `run_cycle()` output as a real (rather than preliminary) test of
H1/H2/H3. See `epistemic_status.md`.

## Real, sourced data

### `itu_internet_users_1990_2023.csv`
- **Source:** ITU World Telecommunication/ICT Indicators Database
  (https://www.itu.int/en/ITU-D/Statistics/Pages/stat/default.aspx)
- **Metric:** internet users per 100 inhabitants (world), selected years
  1990–2023.
- **Status:** real historical values as pre-registered.

### `top500_rmax_1993_2023.csv`
- **Source:** TOP500.org historical statistics
  (https://www.top500.org/statistics/)
- **Metric:** sum of RMAX (TFLOPS) of the TOP500 supercomputer list,
  selected years 1993–2023.
- **Status:** real historical values as pre-registered.

### `arxiv_ml_papers_per_year_1991_2023.csv`
- **Source:** arXiv metadata, annual paper counts across cs.LG, cs.NE,
  cs.AI, stat.ML (approximate, order-of-magnitude accurate per public
  arXiv statistics), selected years 1991–2023.
- **Status:** real historical values as pre-registered.

## Placeholder / estimated data — NOT yet real sourced values

### `gpu_flops_per_dollar_1956_2023.csv`
- **Intended source:** Our World in Data — Computation
  (https://ourworldindata.org/moores-law)
- **Status:** **ESTIMATED.** Values follow a smooth Moore's-law-consistent
  exponential growth curve (compute price-performance historically doubles
  roughly every 1.5–2 years), anchored so 2023 = 1.0 (normalised ceiling).
  These are illustrative interpolations, not the real OWID benchmark
  numbers. **Replace this file with the real OWID series before drawing
  any real conclusion from H1/H2/H3.**

### `ml_citation_density_1991_2023.csv`
- **Intended source:** Semantic Scholar Open Research Corpus API
  (https://api.semanticscholar.org/graph/v1)
- **Status:** **ESTIMATED.** Values follow a smooth monotonic-growth proxy
  (citation-graph density generally increases as a field matures and
  cross-citation becomes more common), anchored so 2023 = 1.0. These are
  illustrative interpolations, not real Semantic Scholar API output.
  **Replace this file with a real computed citation-density series before
  drawing any real conclusion from H1/H2/H3.** Note in `data_loader.py`:
  this metric is "computationally expensive" per the original spec — a
  real replacement likely requires a batch job against the S2AG API/dump,
  not a live per-call fetch.

## How to regenerate

`ai_emergence_utac.data_loader.DataLoader` reads these CSVs directly (two
columns: `year,value`) and normalises each series to its own 2023 maximum
before combining them in `CompositeIndex`. There is currently no live
network-fetch path implemented (`data` optional-dependency group installs
`requests` for this purpose, but the fetch functions are not yet written) —
`DataLoader` is offline-only for now, reading these bundled CSVs.
