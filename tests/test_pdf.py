"""Uji coba modul kompres PDF."""

from pathlib import Path
import pypdf
import pytest

from src.python.pdf_tools import compress_pdf


def _buat_pdf_sample(path: Path) -> None:
    """Buat PDF minimal dengan satu halaman kosong untuk uji coba."""
    writer = pypdf.PdfWriter()
    writer.add_blank_page(width=72, height=72)
    with open(path, "wb") as f:
        writer.write(f)


def test_compress_pdf_menghasilkan_file(tmp_path: Path) -> None:
    """compress_pdf harus menghasilkan file output yang valid dan dapat dibuka."""
    input_file = tmp_path / "input.pdf"
    output_file = tmp_path / "output.pdf"

    _buat_pdf_sample(input_file)

    compress_pdf(input_file, output_file, quality=70)

    assert output_file.exists()
    assert output_file.stat().st_size > 0

    # File output masih dapat dibuka sebagai PDF
    reader = pypdf.PdfReader(str(output_file))
    assert len(reader.pages) >= 1
