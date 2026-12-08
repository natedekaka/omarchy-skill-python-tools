"""Uji coba modul unduhan YouTube (memerlukan jaringan, di-*skip* secara default)."""

from pathlib import Path
import pytest

from src.python.youtube_tools import download_youtube


@pytest.mark.network
def test_download_youtube_sample(tmp_path: Path) -> None:
    """Unduh video YouTube pendek publik (hanya saat jaringan tersedia)."""
    output_dir = tmp_path / "downloads"
    url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"  # contoh video publik

    download_youtube(url, output_dir)

    files = list(output_dir.iterdir())
    assert len(files) >= 1
    assert files[0].stat().st_size > 0
