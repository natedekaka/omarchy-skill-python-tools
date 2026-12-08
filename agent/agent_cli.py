"""CLI simulasi Python Tools Agent.

Menerima perintah dari pengguna dan menampilkan rencana tindakan yang akan
dibelakukan agent. File ini bisa dijalankan via terminal untuk mencoba
alur kerja skill agent sebelum diintegrasi ke Omarchy QML.
"""

from pathlib import Path
import re
import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

app = typer.Typer(
    name="python-tools-agent",
    help="Skill agent AI untuk membuat aplikasi Python dasar.",
    add_completion=False,
)
console = Console()

BASE_DIR = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = BASE_DIR / "agent" / "templates"

# Pola parameter dalam template: {{nama_param}}
PARAM_PATTERN = re.compile(r"\{\{(\w+)\}\}")


def _substitusi_params(tekst: str, params: dict[str, str]) -> str:
    """Ganti {{param}} dengan nilai dari params."""
    def ganti(match):
        key = match.group(1)
        return params.get(key, match.group(0))
    return PARAM_PATTERN.sub(ganti, tekst)


@app.command()
def lihat_template():
    """Lihat daftar template aplikasi yang tersedia."""
    if not TEMPLATES_DIR.exists():
        console.print("[red]Folder template tidak ditemukan.[/red]")
        raise typer.Exit(code=1)

    table = Table(title="Template Aplikasi Tersedia")
    table.add_column("Nama", style="cyan")
    table.add_column("Deskripsi", style="white")

    for folder in sorted(TEMPLATES_DIR.iterdir()):
        if folder.is_dir():
            readme = folder / "README.md"
            desc = readme.read_text().strip().splitlines()[0] if readme.exists() else "-"
            table.add_row(folder.name, desc)

    console.print(table)


@app.command()
def buat_aplikasi(
    nama: str = typer.Argument(..., help="Nama template (misal: pasfoto)"),
    output: Path = typer.Option(None, "--output", "-o", help="Folder tujuan (default: src/python/)"),
    set_param: list[str] = typer.Option(
        None,
        "--set",
        "-s",
        help="Set parameter template (format: nama=nilai, contoh: --set width=3.0 --set dpi=300)",
    ),
):
    """Buat aplikasi baru dari template dengan substitusi parameter otomatis."""
    template_dir = TEMPLATES_DIR / nama
    if not template_dir.exists():
        console.print(f"[red]Template '{nama}' tidak tersedia.[/red]")
        console.print("Ketik 'python agent/agent_cli.py lihat-template' untuk daftar lengkap.")
        raise typer.Exit(code=1)

    # Parse parameter --set
    params: dict[str, str] = {}
    if set_param:
        for item in set_param:
            if "=" in item:
                k, v = item.split("=", 1)
                params[k.strip()] = v.strip()

    target_dir = output or (BASE_DIR / "src" / "python")
    target_dir.mkdir(parents=True, exist_ok=True)

    # Salin semua file dari template ke target dengan substitusi parameter
    for file in template_dir.iterdir():
        if file.is_file():
            konten = file.read_text(encoding="utf-8")
            konten = _substitusi_params(konten, params)
            dest = target_dir / file.name
            dest.write_text(konten, encoding="utf-8")
            console.print(f"[green]✓[/green] Dibuat: {dest}")

    if params:
        param_str = ", ".join(f"{k}={v}" for k, v in params.items())
        console.print(f"[blue]Parameter diterapkan:[/blue] {param_str}")

    console.print(Panel.fit(
        f"Aplikasi '{nama}' berhasil dibuat di {target_dir}\n"
        "Jalankan perintah berikut untuk mencoba:\n"
        f"  python {target_dir / 'main.py'} --help",
        title="Selesai",
        border_style="green",
    ))


@app.command()
def struktur_proyek():
    """Tampilkan struktur proyek saat ini."""
    console.print(f"[bold]Root:[/bold] {BASE_DIR}")
    for p in sorted(BASE_DIR.rglob("*")):
        if p.is_file() and ".venv" not in str(p) and "__pycache__" not in str(p):
            rel = p.relative_to(BASE_DIR)
            console.print(f"  {rel}")


@app.command()
def jalankan_test(path: Path = typer.Argument(None, help="Folder tes (default: tests/)")):
    """Jalankan uji coba pytest."""
    test_dir = path or (BASE_DIR / "tests")
    if not test_dir.exists():
        console.print(f"[red]Folder tes tidak ditemukan: {test_dir}[/red]")
        raise typer.Exit(code=1)

    console.print(f"[bold]Menjalankan pytest di {test_dir}[/bold]")
    import subprocess
    result = subprocess.run(["python", "-m", "pytest", str(test_dir), "-v"], capture_output=True, text=True)
    console.print(result.stdout)
    if result.stderr:
        console.print("[red]" + result.stderr + "[/red]")
    raise typer.Exit(code=result.returncode)


if __name__ == "__main__":
    app()
