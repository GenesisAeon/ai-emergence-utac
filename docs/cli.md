# CLI Reference

## `ai-emergence run`

Run the full pipeline and print a JSON summary (years, H(t), Γ(t), phase
events, falsification results).

```
Usage: ai-emergence run [OPTIONS]

Options:
  -s, --years INTEGER   Start year [default: 1991]
  --end-year INTEGER     End year [default: 2023]
```

```bash
ai-emergence run --years 1991 --end-year 2023
```

---

## `ai-emergence falsification-report`

Run the pipeline and print the human-readable H1/H2/H3 report.

```bash
ai-emergence falsification-report
```

---

## `ai-emergence phase-events`

Run the pipeline and print detected H(t)-crosses-H* phase events as JSON.

```bash
ai-emergence phase-events
```

---

## `ai-emergence plot-gamma`

Run the pipeline and plot the Γ(t) trajectory to a PNG file. Requires the
`plot` extra (`pip install -e ".[plot]"`).

```
Usage: ai-emergence plot-gamma [OPTIONS]

Options:
  --output TEXT   Output file path [default: gamma_trajectory.png]
```

```bash
ai-emergence plot-gamma --output gamma_trajectory.png
```

---

## `ai-emergence version`

Print the installed version.

```bash
ai-emergence version
```
