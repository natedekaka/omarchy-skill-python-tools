# Omarchy Python Tools

Toolkit Python ringan untuk pekerjaan file harian — **kompres PDF, unduh YouTube, dan crop foto pas foto (termasuk batch)**.  
Dibuat sebagai *skill/agent kit* agar mudah dipakai ulang di PC/laptop mana pun (Linux, macOS, Windows) dan bisa dikembangkan lagi dengan bantuan AI agent.

---

## ✨ Fitur Utama

- **Kompres PDF** — mengecilkan ukuran file PDF dengan cepat via `pypdf`.
- **Unduh YouTube** — ambil video/audio dari YouTube memakai `yt-dlp`.
- **Crop foto pas foto** — ubah foto ke ukuran pas foto (3x4, 2x3, 4x6, 3.5x4.5, 5x5, KTP) dengan DPI siap cetak.
- **Batch processing** — crop banyak foto sekaligus dalam satu perintah.
- **CLI yang ramah** — antarmuka terminal berbasis `typer` + `rich`.
- **Template siap pakai** — ada koleksi template aplikasi di folder `agent/templates/` (gabung PDF, konversi format, filter foto, resize batch, deteksi wajah, dll.).
- **Agent-friendly** — dilengkapi `AGENTS.md`, `skill.json`, dan `agent/` untuk dipakai AI agent saat mengembangkan fitur baru.

---

## 📦 Isi Proyek

```
.
├── src/python/          # Backend Python (CLI + modul)
│   ├── main.py          # Entry point CLI
│   ├── pdf_tools.py     # Kompres PDF
│   ├── youtube_tools.py # Unduh YouTube
│   └── image_tools.py   # Crop/resize pas foto + batch
├── agent/               # Skill agent AI + template aplikasi
│   ├── agent_cli.py     # CLI agent untuk membuat aplikasi dari template
│   └── templates/       # Template: pasfoto, gabung_pdf, filter_foto, dll.
├── src/qml/             # Widget QML (opsional, untuk integrasi Omarchy)
├── tests/               # Uji coba pytest
├── skill.json           # Manifest skill
├── AGENTS.md            # Panduan untuk AI agent
├── requirements.txt
└── pyproject.toml
```

---

## 🚀 Instalasi Cepat (Universal)

Prasyarat: **Python 3.9+**. Untuk unduh YouTube disarankan juga memasang **ffmpeg**.

```bash
# 1. Clone repo
git clone https://github.com/natedekaka/omarchy-skill-python-tools.git
cd omarchy-skill-python-tools

# 2. Buat virtual environment
python3 -m venv .venv
source .venv/bin/activate        # Linux/macOS
# .venv\Scripts\activate         # Windows (PowerShell)

# 3. Instal dependensi
pip install -r requirements.txt

# 4. (Opsional) salin env contoh
cp .env.example .env
```

---

## 🧰 Cara Menggunakan

### 1) Kompres PDF
```bash
python -m src.python.main pdf input.pdf output.pdf --quality 70
```

### 2) Unduh YouTube
```bash
python -m src.python.main youtube "https://www.youtube.com/watch?v=XXXX" --output ./downloads
```

### 3) Crop Foto Pas Foto (satu file)
Lihat preset yang tersedia:
```bash
python -m src.python.main pasfoto list-presets
```

Crop dengan preset:
```bash
python -m src.python.main pasfoto crop foto.jpg pasfoto.jpg --preset 3x4 --dpi 300
```

Crop dengan ukuran custom (cm):
```bash
python -m src.python.main pasfoto crop foto.jpg pasfoto.jpg --width 3.5 --height 4.5 --dpi 300
```

### 4) Crop Banyak Foto Sekaligus (Batch)
```bash
python -m src.python.main pasfoto batch ./foto_mentah ./hasil --preset 3x4 --dpi 300 --prefix pasfoto_
```

---

## 🤖 Membuat Aplikasi Baru dari Template (Agent CLI)

Skill ini menyertakan agent CLI untuk men-generate aplikasi dari template:

```bash
# Lihat template yang tersedia
python agent/agent_cli.py lihat-template

# Buat aplikasi dari template (contoh: pasfoto)
python agent/agent_cli.py buat-aplikasi pasfoto

# Buat dengan parameter custom
python agent/agent_cli.py buat-aplikasi pasfoto --set width=3.5 --set height=4.5 --set dpi=300
```

Template tersedia: `pasfoto`, `deteksi_wajah`, `resize_batch`, `kompres_pdf`, `gabung_pdf`, `konversi_format`, `filter_foto`, `unduh_youtube`.

---

## 🧪 Menjalankan Test

```bash
pip install pytest
pytest -v
```

---

## 🔒 Keamanan

- **Jangan pernah commit** password, token, atau cookie ke Git.
- Gunakan `.env` untuk konfigurasi lokal (lihat `.env.example`). File `.env` sudah diabaikan oleh `.gitignore`.
- Selalu validasi path input sebelum diproses.

---

## 🖥️ Integrasi Omarchy (Opsional)

Folder `src/qml/` berisi widget QML untuk dipakai sebagai plugin Omarchy.  
Salin folder ini ke `~/.config/omarchy/plugins/albarr.python-tools/` lalu muat ulang shell Omarchy. (Integrasi IPC Omarchy dapat disesuaikan dengan API Omarchy 4 Quattro.)

---

## 🤝 Kontribusi

1. Fork repo ini
2. Buat branch fitur (`git checkout -b fitur-baru`)
3. Tambahkan kode + test
4. Jalankan `pytest`
5. Buka Pull Request

Lihat `AGENTS.md` untuk panduan pengembangan dengan AI agent.

---

## Lisensi

MIT — bebas dipakai dan dimodifikasi.
