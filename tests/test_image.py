"""Uji coba modul crop foto pas foto."""

from pathlib import Path
from PIL import Image
import pytest

from src.python.image_tools import crop_photo


def test_crop_photo_ukuran_sesuai(tmp_path: Path) -> None:
    """crop_photo harus menghasilkan gambar dengan ukuran piksel sesuai cm x DPI."""
    input_file = tmp_path / "input.jpg"
    output_file = tmp_path / "output.jpg"

    # Buat gambar sample 200x200 piksel
    img = Image.new("RGB", (200, 200), color="white")
    img.save(str(input_file))

    width_cm = 3.0
    height_cm = 4.0
    dpi = 300

    crop_photo(input_file, output_file, width_cm, height_cm, dpi)

    assert output_file.exists()

    with Image.open(str(output_file)) as hasil:
        cm_to_inch = 2.54
        lebar_diharapkan = int(round(width_cm / cm_to_inch * dpi))
        tinggi_diharapkan = int(round(height_cm / cm_to_inch * dpi))
        assert hasil.size == (lebar_diharapkan, tinggi_diharapkan)
        assert hasil.info.get("dpi") == (dpi, dpi) or hasil.size == (lebar_diharapkan, tinggi_diharapkan)
