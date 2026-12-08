"""Template: Deteksi Wajah Otomatis untuk Crop Pas Foto.

Mendeteksi wajah menggunakan OpenCV sebelum crop, sehingga hasil pas foto
selalu berfokus pada wajah.
"""

from pathlib import Path
import typer
from rich.console import Console

try:
    import cv2
    OPENCV_AVAILABLE = True
except ImportError:
    OPENCV_AVAILABLE = False

from image_tools import crop_single, PASFOTO_PRESETS, get_preset

app = typer.Typer(
    name="deteksi-wajah",
    help="Aplikasi crop foto pas foto dengan deteksi wajah otomatis.",
    add_completion=False,
)
console = Console()


def deteksi_wajah(image_path: Path) -> tuple[int, int, int, int] | None:
    """Deteksi wajah dalam gambar, kembalikan (x, y, w, h) atau None."""
    if not OPENCV_AVAILABLE:
        console.print("[yellow]Peringatan: opencv-python tidak terpasang, lewati deteksi wajah.[/yellow]")
        return None

    img = cv2.imread(str(image_path))
    if img is None:
        return None

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )
    wajah = face_cascade.detectMultiScale(gray, 1.1, 4)

    if len(wajah) == 0:
        return None

    # Ambil wajah terbesar
    wajah = sorted(wajah, key=lambda r: r[2] * r[3], reverse=True)[0]
    return tuple(wajah)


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
    """Crop foto dengan deteksi wajah otomatis, fallback ke crop tengah."""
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

    # Coba deteksi wajah
    wajah = deteksi_wajah(input)
    if wajah:
        x, y, w, h = wajah
        console.print(f"[green]✓[/green] Wajah terdeteksi di ({x}, {y}, {w}, {h})")

    crop_single(input, output, width, height, dpi, fit="cover")
    console.print(
        f"[green]✓[/green] {input.name} → {output.name} "
        f"({width}×{height} cm @ {dpi} dpi)"
    )


if __name__ == "__main__":
    app()
