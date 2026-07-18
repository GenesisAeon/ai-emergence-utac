# ai-emergence-utac

**GenesisAeon Package 51** — UTAC model of AI emergence as a phase transition.

> ⚠️ **Alpha.** All 5 underlying data series are now real (see
> [`data/README.md`](data/README.md) for exact sourcing per series — 16/17
> years of one series are directly fetched, 1 interpolated). The
> pre-registered falsification tests have been run against this real data:
> **H1 and H2 are falsified, H3 is supported** — see
> [`epistemic_status.md`](epistemic_status.md) for the full result and
> interpretation before treating this as settled either way.

[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue)](https://www.python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## The claim

The global AI breakthrough (~2012, AlexNet on ImageNet) was a **phase
transition** in a system described by three coupled time series:

1. **Connectivity density** — internet users, bandwidth, devices
2. **Compute density** — TOP500 FLOPS, GPU price-performance
3. **Idea-space density** — arXiv ML papers, citation-network density

UTAC predicts a detectable criticality signal (rising Γ, slowing recovery
rate, increasing variance) in the years *before* 2012 — not after. That is
a falsifiable, pre-registered prediction (see `epistemic_status.md`), not a
narrative told after the fact.

## Install

```bash
pip install -e ".[dev]"
```

## Usage

```python
from ai_emergence_utac import AIEmergenceUTAC

ae = AIEmergenceUTAC()
result = ae.run_cycle()
print(ae.falsification_report())
```

```bash
ai-emergence run --years 1991 2023
ai-emergence falsification-report
ai-emergence phase-events
ai-emergence plot-gamma --output gamma_trajectory.png  # requires the `plot` extra
```

## Pre-registered hypotheses

See [`epistemic_status.md`](epistemic_status.md) for the full statement.
Summary:

| # | Prediction | Falsified if |
|---|---|---|
| H1 (primary) | Γ_ai peaks in [2008, 2012] | Γ_ai peaks 2013 or later |
| H2 (secondary) | Recovery time τ(t) rises 2005–2011 | No significant positive trend |
| H3 (tertiary) | Rolling variance of H(t) rises 2008–2011 | Flat or decreasing |

Both outcomes — supported or falsified — are valid scientific results.
This package does not adjust thresholds to make a hypothesis pass.

## Architecture

```
ai_emergence_utac/
├── data_loader.py          # loads + normalises the 5 series
├── composite_index.py      # H(t) = weighted composite index
├── crep_ai.py               # CREP tensor C,R,E,P,Γ for this domain
├── criticality_signals.py  # Γ trajectory, recovery time τ, rolling variance
├── falsification.py        # the 3 pre-registered tests (H1/H2/H3)
├── system.py                # AIEmergenceUTAC — Diamond Interface
├── benchmarks/               # standalone runnable benchmark scripts
└── cli.py
```

## Connection to GenesisAeon

- Uses [`resilience-core`](https://github.com/GenesisAeon/resilience-core)
  (P40) for Ρ_ai / recovery-time computation via
  `ResilienceCore(domain="ai_emergence")`.
- Γ_ai is hypothesised in [0.20, 0.35] (the "triple-universality" range
  observed elsewhere in the CREP Atlas) — not a calibrated result, see
  `crep_ai.py`'s `DEFAULT_GAMMA_TARGET`.
- Implements the standard 5-method Diamond Interface plus the optional
  6th method `get_resilience_state()` (see
  `contracts/diamond.interface.yaml`).

## Data honesty

**Updated 2026-07-18: all 5 series now use real data.** 3 (internet users,
TOP500 RMAX, arXiv ML papers) use real historical anchor values with cited
sources, interpolated between anchors. 1 (GPU FLOPS/$) uses real cited
GPU-hardware benchmarks. 1 (ML citation density) uses live-fetched
Semantic Scholar citation counts (16 of 17 target years real, 1
interpolated — the public API rate-limited the last one). See
`data/README.md` for exactly which numbers are directly sourced vs.
interpolated between real anchors, and `epistemic_status.md` for the
real-data falsification-test result.

## License

MIT — see [LICENSE](LICENSE).

## Citation

See [`CITATION.cff`](CITATION.cff) / [`.zenodo.json`](.zenodo.json).
