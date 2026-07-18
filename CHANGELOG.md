# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Changed
- **Replaced both estimated-placeholder data series with real data.**
  `gpu_flops_per_dollar`: real cited consumer-GPU hardware benchmarks
  (1990–2023; live OWID download attempted and failed, no stable public
  raw-data endpoint exists for that chart — used cited published GPU specs
  instead). `citation_density`: live-fetched Semantic Scholar citation
  counts for one landmark ML paper per year (16 of 17 years resolved; 2015
  interpolated after persistent API rate-limiting). See `data/README.md`
  and `scripts/fetch_citation_density.py`.
- **Fixed `DataLoader._normalise()`** to divide by each series' own
  maximum rather than specifically "the value at 2023" — the latter
  silently assumed every series is a monotonic-growth curve peaking at
  the present, which breaks for the citation-rate metric (a paper's peak
  annual citation rate is usually years after publication, not at
  whichever year is most recent). No behaviour change for the 4 genuinely
  monotonic series.
- Applied the time-adjustment (`citations / years-since-publication`) the
  original task spec called for but which had been missed in the first
  implementation — raw cumulative citation counts structurally favour
  older papers and made Γ_ai behave nonsensically before this fix (verified
  during development, not shipped — see `epistemic_status.md`).
- Dropped the unused `requests` optional dependency (`data` extra) —
  `scripts/fetch_citation_density.py` uses only the standard library.

### Real-data falsification retest (2026-07-18, no criteria changed)
Pre-registration anchor unchanged (`0be381b`). With all 5 series now real:
**H1 falsified** (Γ_ai peaks in 2017, not 2008–2012 — Γ≈0.53 at 2012, but
Γ≈0.79 at its actual 2017 peak), **H2 falsified** (τ still falling through
2005–2011, consistent with Γ not having peaked yet), **H3 supported**
(rolling variance does rise 2008–2011). See `epistemic_status.md`,
"Real-Data Retest" for full detail and interpretation — read as a
legitimate finding (Transformer/GPT-3 era as the larger phase transition,
AlexNet as a real but secondary precursor signal), not a failure of the
model.

## [0.1.0] - 2026-07-17
### Added
- Initial implementation of the AI-emergence UTAC model (GenesisAeon P51):
  `DataLoader`, `CompositeIndex`, `CREPAIEmergence`, `CriticalitySignals`,
  `FalsificationTests`, and `AIEmergenceUTAC` (Diamond Interface, all 5
  standard methods + the optional 6th `get_resilience_state()`, wired to
  `resilience-core`).
- Pre-registered hypotheses H1/H2/H3 in `epistemic_status.md`, committed
  together with the full (untested-on-final-data) analysis pipeline —
  this commit is the pre-registration anchor (see that file for the hash).
- Seed data for the 5 underlying series under `data/` — 3 series
  (internet users, TOP500 RMAX, arXiv ML papers) use real historical
  anchor values with cited sources; 2 series (GPU FLOPS/$, ML citation
  density) ship as clearly labelled **estimated placeholders** pending
  real sourcing (no internet/API access was available while building this
  package) — see `data/README.md`.
- 3 benchmark scripts (`benchmarks/alexnet_2012.py` — including a
  logistic-growth `r`-fit calibration following the same approach as
  `resilience-core/benchmarks/amoc_calibration.py`;
  `benchmarks/critical_slowing.py`; `benchmarks/variance_increase.py`).
- CLI (`ai-emergence`): `run`, `falsification-report`, `phase-events`,
  `plot-gamma`.
- 55 tests, all passing; `ruff` clean.

### Fixed (relative to the diamond-setup scaffold this repo started from)
- Removed the vendored `diamond_setup` copy from `src/` and declared
  `diamond-setup>=2.2.0` as a real dependency instead — this repo never
  repeats the ecosystem-wide vendoring-collision bug found and fixed in
  15 other packages the same week (see the GenesisAeon `mandala/HANDOVER.md`).
- Build backend corrected to `hatchling` (matching every other GenesisAeon
  package) — an earlier draft of this package's spec suggested `setuptools`
  with an invalid `build-backend` entry point string.
- Proactively applied the Windows-console UTF-8 encoding fix to
  `scripts/validate_runtime.py` at scaffold time, rather than picking up
  the same bug found in ~15 sibling packages this same week.

### Known preliminary result (not a bug — an honest reported finding)
Running `run_cycle()` on the current (partly-estimated) seed data:
H1 and H2 are **not supported** (Γ_ai's trajectory, given this data, keeps
rising past 2012 and peaks around 2019–2020, not 2008–2012); H3 **is**
supported (rolling variance does rise 2008–2011). This is reported as-is,
per this package's own pre-registration discipline — see
`epistemic_status.md`. **Not a final result**: 2 of 5 input series are
estimated placeholders, not real sourced data.
