# ai-emergence-utac

**GenesisAeon Package 51** — UTAC model of AI emergence as a phase transition.

> ⚠️ **Alpha / Hypothesis, not yet fully tested.** 2 of the 5 underlying data
> series ship with placeholder/estimated values (no internet access was
> available while building this package). See
> [`epistemic_status.md`](epistemic_status.md) and
> [`data/README.md`](data/README.md) before treating any result below as a
> real finding rather than a preliminary one.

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

3 of 5 series (internet users, TOP500 RMAX, arXiv ML papers) use real
historical anchor values with cited sources, interpolated between anchors.
2 series (GPU FLOPS/$, ML citation density) are **illustrative estimated
placeholders**, not real sourced data — see `data/README.md` for exactly
which numbers are real and which need replacing before this package's
output should be treated as a genuine test of H1/H2/H3.

## License

MIT — see [LICENSE](LICENSE).

## Citation

See [`CITATION.cff`](CITATION.cff) / [`.zenodo.json`](.zenodo.json).
