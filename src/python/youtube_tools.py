"""Alat unduhan YouTube menggunakan yt-dlp."""

from pathlib import Path
import yt_dlp


def download_youtube(url: str, output_dir: Path) -> None:
    """Unduh video YouTube ke folder output.

    Args:
        url: URL video YouTube.
        output_dir: Folder tempat file hasil disimpan.
    """
    output_dir.mkdir(parents=True, exist_ok=True)

    ydl_opts = {
        "outtmpl": str(output_dir / "%(title)s.%(ext)s"),
        "format": "bestvideo+bestaudio/best",
        "merge_output_format": "mp4",
        "noplaylist": True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
