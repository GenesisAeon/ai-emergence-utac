# Epistemic Status — ai-emergence-utac (P51)

## Status: HYPOTHESIS — empirically testable, not yet tested

This package models the emergence of modern AI as a UTAC phase transition. The
hypothesis is specific and falsifiable. It is a self-referential application of
the GenesisAeon UTAC framework: modelling the process that created the
conditions for GenesisAeon itself to exist.

## Pre-registered hypotheses

Committed before any data analysis was run. Changes to these thresholds after
the pre-registration anchor commit require a `CHANGELOG.md` entry under
"Pre-registration amendment" — the hypotheses themselves are never edited
after the anchor, only reported against.

### H1 — Primary: Γ peaks before or at 2012
**Prediction:** `argmax(Γ_ai(t)) ∈ [2008, 2012]`
**Falsified if:** Γ_ai peaks in 2013 or later
**Rationale:** if AI emergence was a phase transition, CREP criticality
should have peaked at or before the AlexNet breakthrough (2012).

### H2 — Secondary: critical slowing down, 2005–2011
**Prediction:** recovery time τ(t) = 1/|λ*(t)| shows a positive trend in
2005–2011 (linear regression slope > 0, p < 0.05)
**Falsified if:** no significant positive trend in τ before 2012

### H3 — Tertiary: variance increase before 2012
**Prediction:** rolling 3-year variance of H(t) increases monotonically in
2008–2011
**Falsified if:** variance is flat or decreasing in this window

## What this model does NOT claim

- It does NOT claim AI emergence was inevitable or predetermined.
- It does NOT claim the UTAC model proves causality.
- It claims only: IF the emergence was a phase transition, THEN these
  measurable signals should appear in the data.

## Data honesty note

Of the 5 underlying data series, 3 (`internet_users`, `top500_rmax`,
`arxiv_ml_papers`) use real historical seed values with cited sources (see
`data/README.md`). The other 2 (`gpu_flops_per_dollar`, `citation_density`)
ship with **clearly labelled placeholder/estimated** values pending real
sourcing from Our World in Data / Semantic Scholar — see `data/README.md`
for exactly which numbers are real vs. estimated. Any run of `run_cycle()`
before those two are replaced with sourced data is a **preliminary,
not final**, test of H1/H2/H3.

## Connection to GenesisAeon ecosystem

- Uses `resilience-core` (P40) for Ρ_ai computation via `ResilienceCore(domain="ai_emergence")`.
- Γ_ai is expected in range [0.20, 0.35] — between `seismic-utac` (Γ≈0.20) and
  AMOC/neural-criticality (Γ≈0.251), per the "triple-universality" pattern
  observed elsewhere in the CREP Atlas. This is a hypothesis, not a
  calibrated result — if the real data gives a different Γ, that is
  reported as-is (see `r` calibration note in `benchmarks/alexnet_2012.py`).
- The 2012 crossing of H* is expected to be the largest phase event in
  `get_phase_events()`.

## Pre-registration anchor

Hypotheses above (H1/H2/H3, all thresholds) committed in this file, together
with the full (untested-on-real-data) analysis pipeline, in the same commit.

**Commit hash:** `0be381b283f9e38f185db89b7034be9996b4e0ed`
**Date:** 2026-07-17

## Initial run result (same day, first run against the pre-registered pipeline)

Recorded here, after the anchor commit above, without changing any
threshold or hypothesis:

- **H1 — NOT SUPPORTED.** Γ_ai's trajectory (on the current, partly-estimated
  data) keeps rising past 2012 and peaks around 2019–2020, not in [2008, 2012].
- **H2 — NOT SUPPORTED.** Recovery time τ(t) actually *decreases* in
  2005–2011 in this data (consistent with H1: Γ hasn't peaked yet by 2012,
  so τ = 1/(r·tanh²(σΓ)) keeps falling as Γ keeps rising).
- **H3 — SUPPORTED.** Rolling 3-year variance of H(t) does increase
  monotonically in 2008–2011.

This is reported as-is, per this package's pre-registration discipline —
**not** a final result. 2 of the 5 input series (`gpu_flops_per_dollar`,
`ml_citation_density`) are estimated placeholders, not real sourced data
(see `data/README.md`). Re-run after replacing them before drawing any
real conclusion about H1/H2.
