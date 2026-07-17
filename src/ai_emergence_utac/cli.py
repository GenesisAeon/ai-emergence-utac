"""CLI for ai-emergence-utac."""

from __future__ import annotations

import json

import typer
from rich.console import Console

from ai_emergence_utac import AIEmergenceUTAC, __version__

app = typer.Typer(help="UTAC model of AI emergence as a phase transition (GenesisAeon P51).")
console = Console()


@app.command()
def version() -> None:
    """Print the installed version."""
    console.print(f"ai-emergence-utac {__version__}")


@app.command()
def run(
    start_year: int = typer.Option(1991, "--years", "-s", help="Start year."),
    end_year: int = typer.Option(2023, help="End year."),
) -> None:
    """Run the full pipeline and print a summary."""
    ae = AIEmergenceUTAC()
    result = ae.run_cycle(year_range=(start_year, end_year))
    console.print_json(json.dumps(result, default=str))


@app.command(name="falsification-report")
def falsification_report() -> None:
    """Run the pipeline and print the human-readable falsification report."""
    ae = AIEmergenceUTAC()
    ae.run_cycle()
    console.print(ae.falsification_report())


@app.command(name="phase-events")
def phase_events() -> None:
    """Run the pipeline and print detected H(t)-crosses-H* phase events."""
    ae = AIEmergenceUTAC()
    ae.run_cycle()
    console.print_json(json.dumps(ae.get_phase_events(), default=str))


@app.command(name="plot-gamma")
def plot_gamma(
    output: str = typer.Option("gamma_trajectory.png", help="Output file path."),
) -> None:
    """Run the pipeline and plot the Gamma(t) trajectory to a PNG file."""
    try:
        import matplotlib.pyplot as plt
    except ImportError as exc:
        raise typer.Exit(
            code=1,
        ) from exc

    ae = AIEmergenceUTAC()
    result = ae.run_cycle()
    years = result["years"]
    gammas = [result["Gamma"][y] for y in years]

    fig, ax = plt.subplots()
    ax.plot(years, gammas, marker="o")
    ax.axvline(2012, color="red", linestyle="--", label="AlexNet (2012)")
    ax.set_xlabel("Year")
    ax.set_ylabel("Gamma_ai")
    ax.set_title("AI-Emergence CREP Gamma trajectory")
    ax.legend()
    fig.savefig(output)
    console.print(f"Saved plot to {output}")


if __name__ == "__main__":
    app()
