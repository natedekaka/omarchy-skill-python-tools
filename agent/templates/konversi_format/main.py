"""Template: Konversi Format Gambar.

Mengubah format gambar antara JPG, PNG, WEBP, BMP, dan lainnya menggunakan Pillow.
"""

from pathlib import Path
import typer
from rich.console import Console
from PIL import Image

app = typer.Typer(
    name="konversi-format",
    help="Aplikasi mengubah format file gambar.",
    add_completion=False,
)
console = Console()

FORMAT_MAP = {
    ".jpg": "JPEG",
    ".jpeg": "JPEG",
    ".png": "PNG",
    ".webp": "WEBP",
    ".bmp": "BMP",
    ".tiff": "TIFF",
}


@app.command()
def jalankan(
    input: Path = typer.Argument(..., help="File gambar input"),
    output: Path = typer.Argument(..., help="File gambar output (tentukan format via ekstensi)"),
    kualitas: int = typer.Option(90, "--kualitas", "-q", min=1, max=100, help="Kualitas output (untuk JPEG/WEBP)"),
):
    """Konversi satu file gambar ke format lain."""
    if not input.exists():
        console.print(f"[red]File tidak ditemukan:[/red] {input}")
        raise typer.Exit(code=1)

    ext_out = output.suffix.lower()
    if ext_out not in FORMAT_MAP:
        console.print(f"[red]Format tidak didukung:[/red] {ext_out}")
        console.print(f"Format yang didukung: {', '.join(FORMAT_MAP.keys())}")
        raise typer.Exit(code=1)

    img = Image.open(str(input)).convert("RGB")
    output.parent.mkdir(parents=True, exist_ok=True)
    img.save(str(output), format=FORMAT_MAP[ext_out], quality=kualitas)

    console.print(
        f"[green]✓[/green] {input.name} → {output.name} "
        f"({ext_out.upper()}, kualitas {kualitas})"
    )


if __name__ == "__main__":
    app()
