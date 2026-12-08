# Skill Agent: Omarchy Python Tools

## Deskripsi
Skill Omarchy yang menyediakan alat dasar Python untuk tugas file harian:
- Kompres / resize ukuran file PDF
- Unduh video YouTube
- Crop foto banyak untuk pas foto

Skill ini terdiri dari **backend Python** (CLI + IPC) dan **frontend QML** (widget Omarchy).

## Struktur Direktori
```
omarchy-skill-python-tools/
├── skill.json            # Manifest skill Omarchy
├── AGENTS.md             # Panduan ini (untuk AI agent)
├── README.md             # Dokumentasi pengguna
├── LICENSE               # Lisensi MIT
├── .gitignore            # File yang tidak di-commit ke Git
├── .env.example          # Contoh variabel lingkungan (jangan commit .env asli)
├── pyproject.toml        # Konfigurasi proyek Python
├── requirements.txt      # Dependensi Python
├── docker/
│   └── Dockerfile        # Kontainer opsional
├── src/
│   ├── python/
│   │   ├── __init__.py
│   │   ├── main.py       # Entry point CLI / IPC
│   │   ├── pdf_tools.py  # Kompres PDF
│   │   ├── youtube_tools.py  # Unduh YouTube
│   │   └── image_tools.py    # Crop / resize gambar
│   └── qml/
│       ├── Plugin.qml
│       ├── main.qml
│       ├── PdfWidget.qml
│       ├── YouTubeWidget.qml
│       └── ImageCropWidget.qml
└── tests/
    ├── __init__.py
    ├── test_pdf.py
    ├── test_youtube.py
    └── test_image.py
```

## Cara Menjalankan Backend (Python)

### Instal dependensi
```bash
cd omarchy-skill-python-tools
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Jalankan CLI
```bash
# Kompres PDF
python src/python/main.py pdf --input file.pdf --output hasil.pdf --quality 70

# Unduh YouTube
python src/python/main.py youtube --url "https://youtube.com/watch?v=..." --output ./downloads

# Crop foto pas foto
python src/python/main.py image --input foto.jpg --output pasfoto.jpg --width 3 --height 4 --dpi 300
```

## Cara Menjalankan Test
```bash
pytest
```

## Keamanan (WAJIB)
1. **Jangan pernah commit password, token, atau cookie asli ke Git.**
2. Gunakan `.env.example` sebagai contoh, salin menjadi `.env` untuk pengembangan lokal.
3. Tambahkan `.env`, `.venv/`, `__pycache__/` ke `.gitignore`.
4. Validasi semua path input dari user sebelum diproses Python (hindari path traversal).
5. Jika menggunakan cookies YouTube, simpan di luar folder yang diakses publik.

## Variabel Lingkungan (contoh di `.env.example`)
```
OMARCHY_PYTHON_TOOLS_DOWNLOAD_DIR=~/Downloads/python-tools
OMARCHY_PYTHON_TOOLS_MAX_PDF_SIZE_MB=50
```

## Kontribusi
- Tambahkan fitur baru di `src/python/` dan daftarkan di `skill.json`.
- Tambahkan uji coba di `tests/` untuk setiap fitur baru.
- Perbarui `AGENTS.md` dan `README.md` saat struktur berubah.
