"""Template: Kompres PDF (disederhanakan untuk skill agent)."""

from pathlib import Path
import typer
from rich.console import Console

from pdf_tools import compress_pdf

app = typer.Typer(
    name="kompres-pdf",
    help="Aplikasi kompres PDF.",
    add_completion=False,
)
console = Console()


@app.command()
def jalankan(
    input: Path = typer.Argument(..., help="File PDF input"),
    output: Path = typer.Argument(..., help="File PDF output"),
    quality: int = typer.Option(70, "--quality", "-q", min=1, max=100, help="Kualitas 1-100"),
):
    """Kompres file PDF."""
    if not input.exists():
        console.print(f"[red]File tidak ditemukan:[/red] {input}")
        raise typer.Exit(code=1)
    compress_pdf(input, output, quality)
    console.print(f"[green]✓[/green] {input.name} → {output.name} (kualitas {quality})")


if __name__ == "__main__":
    app()
