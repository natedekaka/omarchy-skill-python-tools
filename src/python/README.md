# Template: Crop Foto Pas Foto

Aplikasi CLI sederhana untuk crop foto ke ukuran pas foto (3×4 cm, 2×3 cm, dst.).

## Cara Jalankan
```bash
python main.py --help
python main.py crop foto.jpg pasfoto.jpg --preset 3x4 --dpi 300
python main.py batch ./foto_sumber ./hasil --preset 3x4
```

## Dependensi
- Pillow
- typer
- rich

Semua sudah ada di `requirements.txt` utama omarchy-skill-python-tools.
