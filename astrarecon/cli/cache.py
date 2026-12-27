"""Cache Management CLI Commands."""

from pathlib import Path
import typer
from rich.console import Console
from rich.table import Table

app = typer.Typer(help="Manage the Content-Addressed Store (CAS) and artifact cache.")
console = Console()


def get_cache_dir() -> Path:
    return Path.home() / ".astrarecon" / "cache"


@app.command("stats")
def cache_stats():
    """Display Content-Addressed Store (CAS) storage metrics."""
    cache_dir = get_cache_dir()
    blobs_dir = cache_dir / "blobs"

    if not blobs_dir.exists():
        console.print("[dim]Cache is currently empty (0 blobs, 0 bytes).[/dim]")
        return

    blob_files = list(blobs_dir.rglob("*"))
    blob_files = [f for f in blob_files if f.is_file()]
    total_bytes = sum(f.stat().st_size for f in blob_files)
    total_mb = total_bytes / (1024 * 1024)

    table = Table(title="Content-Addressed Storage (CAS) Metrics", show_header=True, header_style="bold green")
    table.add_column("Metric", width=24)
    table.add_column("Value")

    table.add_row("Cache Directory", str(cache_dir))
    table.add_row("Total Blobs Stored", str(len(blob_files)))
    table.add_row("Total Storage Footprint", f"{total_mb:.2f} MB ({total_bytes:,} bytes)")

    console.print(table)


def _parse_age_hours(age_str: str) -> int:
    s = age_str.strip().lower()
    if s.endswith("d") and s[:-1].isdigit():
        return int(s[:-1]) * 24
    if s.endswith("h") and s[:-1].isdigit():
        return int(s[:-1])
    if s.endswith("m") and s[:-1].isdigit():
        return max(1, int(s[:-1]) // 60)
    if s.isdigit():
        return int(s)
    raise typer.BadParameter(f"Invalid duration '{age_str}'. Use formats like 24h, 48h, or 7d.")


@app.command("prune")
def cache_prune(
    older_than: str = typer.Option("24h", "--older-than", help="Age threshold to evict (e.g. 24h, 48h, 7d)")
):
    """Prune stale or expired blobs from the CAS cache."""
    from astrarecon.core.cache.cas import ContentAddressedStore

    hours = _parse_age_hours(older_than)
    console.print(f"[yellow]Pruning cache entries older than {older_than} ({hours}h)...[/yellow]")
    cas = ContentAddressedStore(base_dir=get_cache_dir())
    evicted, reclaimed = cas.prune_cache(older_than_hours=hours)
    reclaimed_mb = reclaimed / (1024 * 1024)
    console.print(
        f"[green]Cache pruning completed:[/green] evicted {evicted} entry(ies), "
        f"reclaimed {reclaimed_mb:.2f} MB ({reclaimed:,} bytes)."
    )
