"""Uji coba aplikasi crop foto pas foto (termasuk deteksi wajah)."""

from pathlib import Path
from PIL import Image
import pytest

from src.python.image_tools import (
    crop_single,
    crop_single_dengan_wajah,
    deteksi_wajah,
    cm_to_px,
    get_preset,
    PASFOTO_PRESETS,
    crop_batch,
)


def test_cm_to_px_conversion():
    """3 cm @ 300 dpi harus menghasilkan 354 piksel."""
    assert cm_to_px(3.0, 300) == 354
    assert cm_to_px(4.0, 300) == 472


def test_get_preset_valid():
    """Preset 3x4 harus mengembalikan (3.0, 4.0)."""
    w, h = get_preset("3x4")
    assert w == 3.0
    assert h == 4.0


def test_get_preset_invalid():
    """Preset yang tidak ada harus raise ValueError."""
    with pytest.raises(ValueError):
        get_preset("tidak-ada")


def test_crop_single_output_size(tmp_path: Path):
    """Hasil crop harus sesuai ukuran cm × DPI."""
    input_file = tmp_path / "input.jpg"
    output_file = tmp_path / "output.jpg"

    Image.new("RGB", (1000, 1000), color="white").save(str(input_file))

    crop_single(input_file, output_file, 3.0, 4.0, 300)

    assert output_file.exists()
    with Image.open(str(output_file)) as img:
        assert img.size == (354, 472)


def test_crop_single_dengan_wajah_output_size(tmp_path: Path):
    """crop_single_dengan_wajah harus menghasilkan ukuran yang benar."""
    input_file = tmp_path / "input.jpg"
    output_file = tmp_path / "output.jpg"

    Image.new("RGB", (1000, 1000), color="white").save(str(input_file))

    crop_single_dengan_wajah(input_file, output_file, 3.0, 4.0, 300)

    assert output_file.exists()
    with Image.open(str(output_file)) as img:
        assert img.size == (354, 472)


def test_crop_batch_multiple_files(tmp_path: Path):
    """Batch harus memproses semua gambar valid dalam daftar."""
    input_dir = tmp_path / "sumber"
    output_dir = tmp_path / "hasil"
    input_dir.mkdir()

    for i in range(3):
        Image.new("RGB", (800, 800), color="blue").save(input_dir / f"foto{i}.jpg")

    files = sorted(input_dir.iterdir())
    results = crop_batch(files, output_dir, 3.0, 4.0, 300)

    assert len(results) == 3
    for r in results:
        assert r.exists()
        with Image.open(str(r)) as img:
            assert img.size == (354, 472)


@pytest.mark.skipif(
    not __import__("src.python.image_tools", fromlist=["OPENCV_AVAILABLE"]).OPENCV_AVAILABLE,
    reason="opencv-python tidak terpasang",
)
def test_deteksi_wajah_tidak_ada_wajah(tmp_path: Path):
    """Deteksi wajah pada gambar tanpa wajah harus kembali None."""
    input_file = tmp_path / "no_face.jpg"
    Image.new("RGB", (400, 400), color="blue").save(str(input_file))

    hasil = deteksi_wajah(input_file)
    assert hasil is None