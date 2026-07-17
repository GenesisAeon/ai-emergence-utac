# ai-emergence-utac

**GenesisAeon Package 51** — UTAC model of AI emergence as a phase transition.

> Alpha / hypothesis, not yet fully tested — see `epistemic_status.md` and
> `data/README.md` in the repository root.

## Quickstart

```bash
pip install -e ".[dev]"
```

```python
from ai_emergence_utac import AIEmergenceUTAC

ae = AIEmergenceUTAC()
result = ae.run_cycle()
print(ae.falsification_report())
```

## The claim

The 2012 AlexNet breakthrough was a phase transition in three coupled
time series — connectivity density, compute density, and idea-space
density. UTAC predicts a detectable criticality signal (rising Γ, slowing
recovery, increasing variance) *before* 2012, not after. See the
repository [README](https://github.com/GenesisAeon/ai-emergence-utac#readme)
for the full pre-registered hypotheses (H1/H2/H3).

See [CLI Reference](cli.md) for the command-line interface.
