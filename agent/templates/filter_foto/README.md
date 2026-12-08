# Template: Filter Foto

Terapkan filter gambar menggunakan Pillow (grayscale, blur, sharpen, edge, dll.).

## Cara Jalankan
```bash
python main.py list-filter
python main.py terapkan foto.jpg foto_gray.jpg --filter grayscale
python main.py terapkan foto.jpg foto_blur.jpg --filter blur
```

## Filter Tersedia
- grayscale, blur, sharpen, edge, contour, emboss, mirror, flip

## Dependensi
- Pillow (sudah ada di requirements.txt utama)
