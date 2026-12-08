"""Template: Resize Batch Foto.

Resize banyak foto sekaligus ke ukuran yang sama tanpa mempertahankan aspek rasio
(pad/resize sesuai kebutuhan).
"""

from pathlib import Path
import typer
from rich.console import Console
from PIL import Image

app = typer.Typer(
    name="resize-batch",
    help="Aplikasi resize banyak foto sekaligus.",
    add_completion=False,
)
console = Console()


@app.command()
def jalankan(
    input_dir: Path = typer.Argument(..., help="Folder foto sumber"),
    output_dir: Path = typer.Argument(..., help="Folder hasil resize"),
    width: int = typer.Option(800, "--width", "-w", help="Lebar target (piksel)"),
    height: int = typer.Option(600, "--height", "-h", help="Tinggi target (piksel)"),
    prefix: str = typer.Option("resized_", "--prefix", help="Awalan nama file hasil"),
):
    """Resize semua foto dalam folder sekaligus."""
    if not input_dir.is_dir():
        console.print(f"[red]Folder tidak ditemukan:[/red] {input_dir}")
        raise typer.Exit(code=1)

    output_dir.mkdir(parents=True, exist_ok=True)

    files = sorted(input_dir.iterdir())
    count = 0

    for src in files:
        if not src.exists():
            continue
        ext = src.suffix.lower()
        if ext not in (".jpg", ".jpeg", ".png", ".webp", ".bmp"):
            continue

        img = Image.open(str(src)).convert("RGB")
        img = img.resize((width, height), Image.LANCZOS)

        out_name = f"{prefix}{src.stem}{ext}"
        out_path = output_dir / out_name
        img.save(str(out_path), quality=95)
        count += 1
        console.print(f"  • {src.name} → {out_name}")

    console.print(f"[green]✓ Selesai:[/green] {count} foto diproses ke {output_dir}")


if __name__ == "__main__":
    app()
