"""
The Túl CLI — main entrypoint.

Commands will grow into the full tool over time.
Current focus: Phase 0/1 foundations + excellent user experience.
"""

from __future__ import annotations

import sys
from datetime import datetime
from typing import Optional

import typer
from rich import print as rprint
from rich.console import Console
from rich.table import Table

from thetul import __version__
from thetul.models import CaptureLevel, Sighting, TraceReport
from thetul.wayback import find_earliest_captures, create_sighting_from_cdx, build_archive_url

app = typer.Typer(
    name="tul",
    help="The Túl — Cast your line. See what bites.",
    rich_markup_mode="rich",
    no_args_is_help=False,  # We handle the empty case ourselves for the Matrix placeholder
)
console = Console()


@app.callback(invoke_without_command=True)
def main(ctx: typer.Context):
    """
    The Túl
    """
    if ctx.invoked_subcommand is None:
        # The sacred placeholder
        rprint("\n[bold cyan]The Túl[/]")
        rprint("[dim]A research instrument for understanding how narratives actually move.[/dim]\n")
        rprint("[bold]What is the Matrix?[/]\n")
        rprint("[dim]Type [bold]tul --help[/] to begin, or [bold]tul trace \"What is the Matrix?\"[/] to cast your line.[/dim]\n")


@app.command()
def version():
    """Show The Túl version."""
    rprint(f"[bold cyan]The Túl[/] version [bold]{__version__}[/]")


@app.command()
def storage(
    action: Optional[str] = typer.Argument(None, help="status | analyze | prune"),
):
    """
    Inspect and manage on-disk storage usage.

    This is a core feature (see ADR 0002). Disk usage must never be a surprise.
    """
    if action is None or action == "status":
        table = Table(title="Storage Status (placeholder)")
        table.add_column("Category", style="cyan")
        table.add_column("Size", justify="right")
        table.add_column("Notes")

        table.add_row("Code + environment", "~1-3 GB", "Depends on optional ML deps")
        table.add_row("User data (current)", "0 B (not yet implemented)", "Will show real breakdown")
        table.add_row("Models (embeddings/LLM)", "0 B (optional)", "Only if you enable them")

        console.print(table)
        rprint("\n[dim]Full storage tracking will be live once the data layer exists.[/dim]")
        rprint("See [cyan]docs/adr/0002-storage-tiers-and-disk-management.md[/]")

    elif action == "analyze":
        rprint("[yellow]analyze[/] not yet implemented.")
    elif action == "prune":
        rprint("[yellow]prune[/] not yet implemented.")
    else:
        rprint(f"[red]Unknown action:[/] {action}")
        raise typer.Exit(1)


@app.command()
def trace(
    query: str = typer.Argument(..., help="Claim text, quote, or URL to trace"),
    level: int = typer.Option(
        1,
        "--level",
        "-l",
        min=0,
        max=2,
        help="Capture level: 0=metadata only, 1=text+evidence (default), 2=full artifacts",
    ),
    limit: int = typer.Option(15, help="Max CDX results to examine per URL"),
):
    """
    Perform a one-shot origin trace for a narrative or claim.

    This is the primary way to ask The Túl a question.

    The sacred placeholder is: "What is the Matrix?"
    """
    capture_level = CaptureLevel(level)

    rprint(f"\n[bold]Tracing:[/] {query}")
    rprint(f"Capture level: [cyan]{capture_level.name}[/] ({capture_level.value})")

    is_url = query.startswith(("http://", "https://"))

    if not is_url:
        rprint("\n[yellow]Text claim provided.[/]")
        rprint("For best results right now, give me a specific URL that contains the claim.")
        rprint("Example: [cyan]tul trace \"https://example.com/the-post\"[/]")
        rprint("\n[dim]Full text → candidate URL discovery is the next layer (Phase 1-2).[/dim]")
        return

    rprint("\n[cyan]Querying Wayback CDX for earliest captures...[/]\n")

    try:
        records = find_earliest_captures(
            query,
            match_type="exact",
            limit=limit,
            collapse="digest",
        )
    except Exception as e:
        rprint(f"[red]Wayback query failed:[/] {e}")
        return

    if not records:
        rprint("[yellow]No captures found in Wayback for that URL.[/]")
        rprint("Try a different URL or check archive.is manually.")
        return

    report = TraceReport(query=query)
    report.notes.append(f"Found {len(records)} unique content versions in Wayback CDX.")

    table = Table(title=f"Earliest Known Captures (oldest of {len(records)})")
    table.add_column("Date (UTC)", style="green")
    table.add_column("Archive Link", style="blue", overflow="fold")
    table.add_column("Original URL", overflow="fold")

    for rec in records[:5]:  # Show the very earliest ones
        sighting = create_sighting_from_cdx(rec, capture_level=capture_level)
        report.earliest_sightings.append(sighting)

        archive = build_archive_url(rec)
        table.add_row(
            sighting.first_captured_at.strftime("%Y-%m-%d %H:%M:%S") if sighting.first_captured_at else "?",
            archive,
            rec["original"],
        )

    console.print(table)

    rprint(f"\n[green]Report ID:[/] {report.id}")
    rprint(f"[dim]This is real data from the Wayback Machine CDX API.[/dim]")
    rprint("\nNext steps for this URL: text verification inside the oldest snapshots + broader search for other candidate domains.")


@app.command()
def init():
    """Initialize The Túl local data directory and database."""
    rprint("[cyan]Initializing The Túl data directory...[/]")
    # Future: create data/ folder, sqlite DB, config, etc.
    rprint("[green]Done.[/] (placeholder — full init coming with storage layer)")


if __name__ == "__main__":
    app()
