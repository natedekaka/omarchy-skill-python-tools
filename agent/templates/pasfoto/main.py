"""Aplikasi Crop Foto Pas Foto (Template Skill Agent).

Contoh aplikasi yang dihasilkan oleh perintah:
    python agent/agent_cli.py buat-aplikasi pasfoto
"""

from pathlib import Path
import typer
from rich.console import Console

from image_tools import crop_single, crop_batch, PASFOTO_PRESETS, get_preset

app = typer.Typer(
    name="pasfoto",
    help="Aplikasi crop foto pas foto.",
    add_completion=False,
)
console = Console()


@app.command()
def list_presets():
    """Tampilkan daftar ukuran preset yang tersedia."""
    for name, (w, h) in PASFOTO_PRESETS.items():
        console.print(f"  {name}: {w} x {h} cm")


@app.command()
def crop(
    input: Path = typer.Argument(..., help="File foto input"),
    output: Path = typer.Argument(..., help="File foto output"),
    preset: str = typer.Option("3x4", "--preset", "-p", help="Preset ukuran (3x4, 2x3, 4x6, dst)"),
    width: float = typer.Option(None, "--width", "-w", help="Lebar custom (cm)"),
    height: float = typer.Option(None, "--height", "-h", help="Tinggi custom (cm)"),
    dpi: int = typer.Option(300, "--dpi", help="Resolusi cetak (default 300)"),
):
    """Crop satu foto ke ukuran pas foto."""
    if not input.exists():
        console.print(f"[red]File tidak ditemukan:[/red] {input}")
        raise typer.Exit(code=1)

    if preset and (width is None or height is None):
        w, h = get_preset(preset)
        width = width or w
        height = height or h

    if width is None or height is None:
        console.print("[red]Tentukan --preset atau --width dan --height[/red]")
        raise typer.Exit(code=1)

    crop_single(input, output, width, height, dpi)
    console.print(
        f"[green]✓[/green] {input.name} → {output.name} "
        f"({width}×{height} cm @ {dpi} dpi)"
    )


@app.command()
def batch(
    input_dir: Path = typer.Argument(..., help="Folder foto sumber"),
    output_dir: Path = typer.Argument(..., help="Folder hasil crop"),
    preset: str = typer.Option("3x4", "--preset", "-p", help="Preset ukuran"),
    width: float = typer.Option(None, "--width", "-w", help="Lebar custom (cm)"),
    height: float = typer.Option(None, "--height", "-h", help="Tinggi custom (cm)"),
    dpi: int = typer.Option(300, "--dpi", help="Resolusi cetak"),
    prefix: str = typer.Option("pasfoto_", "--prefix", help="Awalan nama file hasil"),
):
    """Crop banyak foto sekaligus."""
    if not input_dir.is_dir():
        console.print(f"[red]Folder tidak ditemukan:[/red] {input_dir}")
        raise typer.Exit(code=1)

    if preset and (width is None or height is None):
        w, h = get_preset(preset)
        width = width or w
        height = height or h

    if width is None or height is None:
        console.print("[red]Tentukan --preset atau --width dan --height[/red]")
        raise typer.Exit(code=1)

    files = sorted(input_dir.iterdir())
    results = crop_batch(files, output_dir, width, height, dpi, prefix=prefix)

    console.print(f"[green]✓ Selesai:[/green] {len(results)} foto diproses ke {output_dir}")
    for r in results:
        console.print(f"  • {r.name}")


if __name__ == "__main__":
    app()
