"""Alat kompresi PDF."""

from pathlib import Path
from pypdf import PdfReader, PdfWriter


def compress_pdf(input_path: Path, output_path: Path, quality: int = 70) -> None:
    """Kompres file PDF sederhana.

    Args:
        input_path: Path file PDF sumber.
        output_path: Path file PDF hasil kompresi.
        quality: Skor kualitas 1-100 (saat ini digunakan sebagai indikasi,
                 kompresi konten stream dilakukan secara standar pypdf).
    """
    reader = PdfReader(str(input_path))
    writer = PdfWriter()

    for page in reader.pages:
        writer.add_page(page)

    # Kompresi konten stream pada setiap halaman
    for page in writer.pages:
        page.compress_content_streams()

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(str(output_path), "wb") as f:
        writer.write(f)
