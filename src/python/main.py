"""Entry point CLI universal untuk Omarchy Python Tools.

Menyediakan perintah:
- pdf      : kompres PDF
- youtube  : unduh YouTube
- pasfoto  : crop foto pas foto (preset + batch)
"""

from pathlib import Path
from typing import Optional

import typer
from rich.console import Console

try:
    from .pdf_tools import compress_pdf
    from .youtube_tools import download_youtube
    from .image_tools import crop_single, crop_batch, PASFOTO_PRESETS, get_preset
except ImportError:
    from pdf_tools import compress_pdf
    from youtube_tools import download_youtube
    from image_tools import crop_single, crop_batch, PASFOTO_PRESETS, get_preset

app = typer.Typer(
    name="python-tools",
    help="Kotak alat Python universal (PDF, YouTube, pas foto).",
    add_completion=False,
)
console = Console()


@app.command()
def pdf(
    input: Path = typer.Argument(..., help="File PDF input"),
    output: Path = typer.Argument(..., help="File PDF output"),
    quality: int = typer.Option(70, "--quality", "-q", min=1, max=100, help="Kualitas kompresi 1-100"),
):
    """Kompres / resize ukuran file PDF."""
    if not input.exists():
        console.print(f"[red]File tidak ditemukan:[/red] {input}")
        raise typer.Exit(code=1)
    compress_pdf(input, output, quality)
    console.print(f"[green]✓[/green] {input} -> {output}")


@app.command()
def youtube(
    url: str = typer.Argument(..., help="URL video YouTube"),
    output: Path = typer.Option(Path("./downloads"), "--output", "-o", help="Folder hasil unduhan"),
):
    """Unduh video YouTube."""
    output.mkdir(parents=True, exist_ok=True)
    download_youtube(url, output)
    console.print(f"[green]✓ Unduhan selesai di:[/green] {output}")


# --- Sub-app pasfoto ---
pasfoto_app = typer.Typer(help="Crop foto pas foto (preset + batch).", add_completion=False)
app.add_typer(pasfoto_app, name="pasfoto")


@pasfoto_app.command("list-presets")
def list_presets():
    """Tampilkan daftar ukuran preset yang tersedia."""
    for name, (w, h) in PASFOTO_PRESETS.items():
        console.print(f"  {name}: {w} x {h} cm")


@pasfoto_app.command("crop")
def pasfoto_crop(
    input: Path = typer.Argument(..., help="File foto input"),
    output: Path = typer.Argument(..., help="File foto output"),
    preset: str = typer.Option("3x4", "--preset", "-p", help="Preset ukuran (3x4, 2x3, 4x6, dst)"),
    width: Optional[float] = typer.Option(None, "--width", "-w", help="Lebar custom (cm)"),
    height: Optional[float] = typer.Option(None, "--height", "-h", help="Tinggi custom (cm)"),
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
    console.print(f"[green]✓[/green] {input.name} → {output.name} ({width}×{height} cm @ {dpi} dpi)")


@pasfoto_app.command("batch")
def pasfoto_batch(
    input_dir: Path = typer.Argument(..., help="Folder foto sumber"),
    output_dir: Path = typer.Argument(..., help="Folder hasil crop"),
    preset: str = typer.Option("3x4", "--preset", "-p", help="Preset ukuran"),
    width: Optional[float] = typer.Option(None, "--width", "-w", help="Lebar custom (cm)"),
    height: Optional[float] = typer.Option(None, "--height", "-h", help="Tinggi custom (cm)"),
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


if __name__ == "__main__":
    app()
