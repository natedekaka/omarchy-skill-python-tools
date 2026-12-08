"""Template: Filter Foto.

Menerapkan filter gambar (grayscale, blur, sharpen, edge, dll.) menggunakan Pillow.
"""

from pathlib import Path
import typer
from rich.console import Console
from PIL import Image, ImageFilter, ImageOps

app = typer.Typer(
    name="filter-foto",
    help="Aplikasi menerapkan filter pada gambar.",
    add_completion=False,
)
console = Console()

FILTERS = {
    "grayscale": "Ubah ke hitam putih",
    "blur": "Efek kabur (blur)",
    "sharpen": "Tajamkan detail",
    "edge": "Deteksi tepi (edge enhance)",
    "contour": "Efek kontur",
    "emboss": "Efek relief (emboss)",
    "mirror": "Balikan kiri-kanan",
    "flip": "Balikan atas-bawah",
}


@app.command()
def list_filter():
    """Tampilkan daftar filter yang tersedia."""
    for nama, desc in FILTERS.items():
        console.print(f"  {nama}: {desc}")


@app.command()
def terapkan(
    input: Path = typer.Argument(..., help="File gambar input"),
    output: Path = typer.Argument(..., help="File gambar output"),
    filter: str = typer.Option("grayscale", "--filter", "-f", help="Nama filter (lihat list-filter)"),
):
    """Terapkan filter pada satu file gambar."""
    if not input.exists():
        console.print(f"[red]File tidak ditemukan:[/red] {input}")
        raise typer.Exit(code=1)

    if filter not in FILTERS:
        console.print(f"[red]Filter tidak tersedia:[/red] {filter}")
        console.print("Ketik 'python main.py list-filter' untuk daftar lengkap.")
        raise typer.Exit(code=1)

    img = Image.open(str(input)).convert("RGB")

    if filter == "grayscale":
        img = ImageOps.grayscale(img).convert("RGB")
    elif filter == "blur":
        img = img.filter(ImageFilter.BLUR)
    elif filter == "sharpen":
        img = img.filter(ImageFilter.SHARPEN)
    elif filter == "edge":
        img = img.filter(ImageFilter.EDGE_ENHANCE)
    elif filter == "contour":
        img = img.filter(ImageFilter.CONTOUR)
    elif filter == "emboss":
        img = img.filter(ImageFilter.EMBOSS)
    elif filter == "mirror":
        img = img.transpose(Image.FLIP_LEFT_RIGHT)
    elif filter == "flip":
        img = img.transpose(Image.FLIP_TOP_BOTTOM)

    output.parent.mkdir(parents=True, exist_ok=True)
    img.save(str(output), quality=95)

    console.print(f"[green]✓[/green] {input.name} → {output.name} (filter: {filter})")


if __name__ == "__main__":
    app()
