"""Template: Unduh YouTube (contoh template lain)."""

from pathlib import Path
import typer
from rich.console import Console

from youtube_tools import download_youtube

app = typer.Typer(name="unduh-youtube", help="Aplikasi unduh YouTube.")
console = Console()


@app.command()
def unduh(
    url: str = typer.Argument(..., help="URL video YouTube"),
    output: Path = typer.Option(Path("./downloads"), "--output", "-o", help="Folder hasil"),
):
    """Unduh video YouTube."""
    output.mkdir(parents=True, exist_ok=True)
    download_youtube(url, output)
    console.print(f"[green]✓[/green] Unduhan selesai di {output}")


if __name__ == "__main__":
    app()
