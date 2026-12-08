# Perintah: buat-aplikasi

## Deskripsi
Membuat aplikasi Python baru dari template yang tersedia di `agent/templates/`.

## Penggunaan
```bash
python agent/agent_cli.py buat-aplikasi <nama-template> --output <folder-tujuan>
```

## Contoh
```bash
# Buat aplikasi crop foto pas foto di src/python/
python agent/agent_cli.py buat-aplikasi pasfoto

# Buat aplikasi kompres PDF di folder khusus
python agent/agent_cli.py buat-aplikasi kompres-pdf --output ./apps/pdf_tool
```

## Template yang Tersedia
- pasfoto
- kompres-pdf
- unduh-youtube
