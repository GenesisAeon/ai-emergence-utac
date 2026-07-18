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

**Updated 2026-07-18 — all 5 series now use real, cited/fetched data** (see
"Real-Data Retest" below for what changed and the "Initial run result"
section for the earlier, now-superseded preliminary result on estimated
placeholders). 3 series (`internet_users`, `top500_rmax`, `arxiv_ml_papers`)
use real historical anchor values interpolated between them; 1
(`gpu_flops_per_dollar`) uses real cited GPU-hardware benchmarks; 1
(`citation_density`) uses live-fetched Semantic Scholar citation counts
(16 of 17 years real, 1 interpolated). See `data/README.md` for full
per-series detail and exactly which numbers are interpolated vs. directly
sourced.

## Connection to GenesisAeon ecosystem

- Uses `resilience-core` (P40) for Ρ_ai computation via `ResilienceCore(domain="ai_emergence")`.
- Γ_ai was hypothesised in range [0.20, 0.35] — between `seismic-utac`
  (Γ≈0.20) and AMOC/neural-criticality (Γ≈0.251), per the
  "triple-universality" pattern observed elsewhere in the CREP Atlas.
  **Update 2026-07-18:** with real data, Γ_ai reaches ≈0.79 at its 2017
  peak (and is already ≈0.53 at 2012) — well outside the hypothesised
  range. Reported as-is, not adjusted; this domain's Γ does not appear to
  sit in the same range as `seismic-utac`/AMOC. Whether that reflects a
  real difference in this domain's dynamics or a scale artefact of the
  `gamma_target`/`DEFAULT_GAMMA_TARGET` calibration (still a hypothesis,
  see `crep_ai.py`) is an open question — see `HANDOVER.md`.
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

## Real-Data Retest — 2026-07-18

No falsification criteria changed. This is a data update, not a hypothesis
update. Pre-registration anchor unchanged: `0be381b283f9e38f185db89b7034be9996b4e0ed`.

**Data changes:**
- `gpu_flops_per_dollar`: replaced the estimated smooth curve with real
  historical consumer-GPU benchmarks (GTX/RTX series launch specs, 1990–2023;
  live OWID CSV download was attempted and failed — the chart exists but
  has no stable public raw-data endpoint — used cited published hardware
  benchmarks instead, consistent with Sevilla et al. 2022). See `data/README.md`.
- `citation_density`: replaced the estimated growth curve with real,
  live-fetched Semantic Scholar citation counts for one landmark ML paper
  per year (16 of 17 target years resolved; 2015/ResNet was persistently
  rate-limited by the public API and is linearly interpolated from the
  real 2014/2016 values). See `scripts/fetch_citation_density.py` and
  `data/README.md`.
- **Methodology correction found during this retest** (not a hypothesis
  change): raw cumulative citation counts structurally favour older papers
  (more time to accumulate citations) — applied the time-adjustment the
  original task spec itself called for (annual-rate proxy: count /
  years-since-publication) before this metric became usable. Also found
  that normalising every series specifically to its "2023 value" silently
  assumed monotonic growth ending at the present — true for 4 of 5 series,
  false for the annual-rate citation metric (a paper's peak citation
  *velocity* is usually several years after publication, not at whatever
  year happens to be most recent). Fixed `DataLoader._normalise()` to
  divide by each series' own maximum instead — a strict generalisation,
  not a behaviour change for the 4 monotonic series.

**New result (real data, all 5 series):**

| | Result | Detail |
|---|---|---|
| H1 (Γ peaks 2008–2012) | **FALSIFIED** | Γ_ai peaks in **2017** (Γ≈0.79), not 2008–2012. Γ at 2012 ≈ 0.53 — already substantial, but not the peak. |
| H2 (critical slowing 2005–2011) | **FALSIFIED** | τ(t) slope is negative (Γ is still rising through this whole window, hasn't peaked yet — consistent with H1). |
| H3 (variance increase 2008–2011) | **SUPPORTED** | Rolling variance does increase monotonically 2008–2011. |

Γ trajectory (selected years): 2005 0.16 · 2008 0.20 · 2010 0.26 · 2012 0.53
· 2015 0.48 · **2017 0.79 (peak)** · 2018 0.73 · 2020 0.65 · 2023 0.26.
Detected phase event (H crosses H*): **2021**, not 2012.

**Interpretation:** with real data throughout, the UTAC criticality signal
is substantial by 2012 (Γ≈0.53, already above the pre-registered "expected
range" of [0.20, 0.35]) but its actual peak is 2017 — the Transformer
("Attention Is All You Need") era, not the original AlexNet/ImageNet
breakthrough. Read against the "Key Question" this line of work set out
to answer: **the peak stayed in the 2017–2020 range even with real data,
it did not move back to 2010–2012.** Per the task's own framing, this is
itself a valid scientific finding, not a failure of the model: it suggests
the Transformer/GPT-3 era (2017–2020) was the larger UTAC phase transition
in this three-series system, with AlexNet (2012) as a real but secondary
precursor signal (Γ was already elevated, just not yet at its eventual
peak). Not adjusted to fit a preferred outcome — see `CHANGELOG.md` for
the exact commit.
