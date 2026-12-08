"""Alat crop dan resize gambar untuk pas foto."""

from pathlib import Path
from PIL import Image
from typing import List, Tuple, Optional

try:
    import cv2
    OPENCV_AVAILABLE = True
except ImportError:
    OPENCV_AVAILABLE = False


# Preset ukuran pas foto dalam (lebar_cm, tinggi_cm)
PASFOTO_PRESETS = {
    "3x4": (3.0, 4.0),
    "2x3": (2.0, 3.0),
    "4x6": (4.0, 6.0),
    "3.5x4.5": (3.5, 4.5),
    "5x5": (5.0, 5.0),
    "ktp": (3.3, 4.8),
}

CM_PER_INCH = 2.54


def cm_to_px(cm: float, dpi: int) -> int:
    """Konversi sentimeter ke piksel berdasarkan DPI."""
    return int(round(cm / CM_PER_INCH * dpi))


def get_preset(name: str) -> Tuple[float, float]:
    """Ambil ukuran preset berdasarkan nama."""
    if name not in PASFOTO_PRESETS:
        raise ValueError(f"Preset '{name}' tidak tersedia. Pilih: {list(PASFOTO_PRESETS.keys())}")
    return PASFOTO_PRESETS[name]


def crop_single(
    input_path: Path,
    output_path: Path,
    width_cm: float,
    height_cm: float,
    dpi: int = 300,
    fit: str = "cover",
) -> Image.Image:
    """Crop satu gambar ke ukuran pas foto.

    Args:
        input_path: File gambar sumber.
        output_path: File gambar hasil.
        width_cm: Lebar target dalam cm.
        height_cm: Tinggi target dalam cm.
        dpi: Resolusi cetak (default 300).
        fit: "cover" (isi penuh, mungkin terpotong) atau "contain" (muat penuh).
    """
    width_px = cm_to_px(width_cm, dpi)
    height_px = cm_to_px(height_cm, dpi)

    img = Image.open(str(input_path)).convert("RGB")
    src_w, src_h = img.size
    target_ratio = width_px / height_px
    src_ratio = src_w / src_h

    if fit == "cover":
        if src_ratio > target_ratio:
            new_w = int(src_h * target_ratio)
            left = (src_w - new_w) // 2
            img = img.crop((left, 0, left + new_w, src_h))
        else:
            new_h = int(src_w / target_ratio)
            top = (src_h - new_h) // 2
            img = img.crop((0, top, src_w, top + new_h))

    img = img.resize((width_px, height_px), Image.LANCZOS)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(str(output_path), dpi=(dpi, dpi), quality=95)
    return img


def crop_batch(
    input_files: List[Path],
    output_dir: Path,
    width_cm: float,
    height_cm: float,
    dpi: int = 300,
    fit: str = "cover",
    prefix: str = "pasfoto_",
) -> List[Path]:
    """Crop banyak foto sekaligus.

    Returns:
        Daftar path file hasil.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    results = []

    for src in input_files:
        if not src.exists():
            continue
        ext = src.suffix.lower()
        if ext not in (".jpg", ".jpeg", ".png", ".webp", ".bmp"):
            continue
        out_name = f"{prefix}{src.stem}{ext}"
        out_path = output_dir / out_name
        crop_single(src, out_path, width_cm, height_cm, dpi, fit)
        results.append(out_path)

    return results


def deteksi_wajah(
    input_path: Path,
) -> Optional[Tuple[int, int, int, int]]:
    """Deteksi wajah dalam gambar menggunakan OpenCV Haar Cascade.

    Args:
        input_path: Path file gambar sumber.

    Returns:
        Tuple (x, y, w, h) koordinat wajah terbesar, atau None jika tidak
        ditemukan atau OpenCV tidak tersedia.
    """
    if not OPENCV_AVAILABLE:
        return None

    img = cv2.imread(str(input_path))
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
    return tuple(map(int, wajah))


def crop_single_dengan_wajah(
    input_path: Path,
    output_path: Path,
    width_cm: float,
    height_cm: float,
    dpi: int = 300,
    fit: str = "cover",
) -> Image.Image:
    """Crop satu gambar ke ukuran pas foto dengan deteksi wajah otomatis.

    Jika wajah terdeteksi, area sekitar wajah akan diprioritaskan dalam crop.
    Jika tidak, fallback ke crop tengah (cover).

    Args:
        input_path: File gambar sumber.
        output_path: File gambar hasil.
        width_cm: Lebar target dalam cm.
        height_cm: Tinggi target dalam cm.
        dpi: Resolusi cetak (default 300).
        fit: "cover" atau "contain".
    """
    width_px = cm_to_px(width_cm, dpi)
    height_px = cm_to_px(height_cm, dpi)

    img = Image.open(str(input_path)).convert("RGB")
    src_w, src_h = img.size
    target_ratio = width_px / height_px
    src_ratio = src_w / src_h

    # Coba deteksi wajah
    wajah = deteksi_wajah(input_path)
    if wajah and OPENCV_AVAILABLE:
        x, y, w, h = wajah
        # Buat crop area yang mengakomodasi wajah dengan margin
        margin = 0.4
        crop_w = int(w * (1 + 2 * margin))
        crop_h = int(crop_w / target_ratio)
        left = max(0, min(src_w - crop_w, int(x - w * margin)))
        top = max(0, min(src_h - crop_h, int(y - h * margin)))
        img = img.crop((left, top, left + crop_w, top + crop_h))
    elif fit == "cover":
        if src_ratio > target_ratio:
            new_w = int(src_h * target_ratio)
            left = (src_w - new_w) // 2
            img = img.crop((left, 0, left + new_w, src_h))
        else:
            new_h = int(src_w / target_ratio)
            top = (src_h - new_h) // 2
            img = img.crop((0, top, src_w, top + new_h))

    img = img.resize((width_px, height_px), Image.LANCZOS)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(str(output_path), dpi=(dpi, dpi), quality=95)
    return img


def crop_photo(
    input_path: Path,
    output_path: Path,
    width_cm: float,
    height_cm: float,
    dpi: int = 300,
) -> None:
    """Crop/Resize gambar ke ukuran pas foto (fungsi legacy, dipertahankan untuk kompatibilitas).

    Args:
        input_path: Path file gambar sumber.
        output_path: Path file gambar hasil.
        width_cm: Lebar target dalam sentimeter.
        height_cm: Tinggi target dalam sentimeter.
        dpi: Resolusi cetak (titik per inci), default 300.
    """
    crop_single(input_path, output_path, width_cm, height_cm, dpi, fit="cover")
