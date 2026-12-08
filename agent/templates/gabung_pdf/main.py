"""Template: Gabung PDF.

Menggabungkan banyak file PDF menjadi satu file output menggunakan pypdf.
"""

from pathlib import Path
import typer
from rich.console import Console
from pypdf import PdfWriter, PdfReader

app = typer.Typer(
    name="gabung-pdf",
    help="Aplikasi menggabungkan banyak file PDF menjadi satu.",
    add_completion=False,
)
console = Console()


@app.command()
def jalankan(
    input_dir: Path = typer.Argument(..., help="Folder berisi file PDF"),
    output: Path = typer.Argument(..., help="File PDF hasil gabungan"),
    urutan: str = typer.Option("nama", "--urutan", help="Urutan: nama, tanggal, atau ukuran"),
):
    """Gabungkan semua file PDF dalam folder menjadi satu."""
    if not input_dir.is_dir():
        console.print(f"[red]Folder tidak ditemukan:[/red] {input_dir}")
        raise typer.Exit(code=1)

    files = sorted(input_dir.glob("*.pdf"), key=lambda p: p.name.lower())

    if urutan == "tanggal":
        files = sorted(files, key=lambda p: p.stat().st_mtime)
    elif urutan == "ukuran":
        files = sorted(files, key=lambda p: p.stat().st_size)

    if not files:
        console.print("[yellow]Tidak ada file PDF ditemukan.[/yellow]")
        raise typer.Exit(code=0)

    writer = PdfWriter()

    for pdf in files:
        console.print(f"  • Menambahkan: {pdf.name}")
        reader = PdfReader(str(pdf))
        for page in reader.pages:
            writer.add_page(page)

    output.parent.mkdir(parents=True, exist_ok=True)
    with open(str(output), "wb") as f:
        writer.write(f)

    console.print(f"[green]✓ Selesai:[/green] {len(files)} file PDF digabungkan ke {output.name}")


if __name__ == "__main__":
    app()
