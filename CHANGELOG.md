# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/).

## [Unreleased]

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
