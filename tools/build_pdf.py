"""Genera los PDF del programa en docs/pdf/: uno por bloque y una guía general.

Imprime con Edge o Chrome en modo sin ventana; no descarga nada.
Uso: uv run --group site python tools/build_pdf.py [B01 B02 ... guia]
La variable NAVEGADOR permite indicar otro ejecutable compatible con Chromium.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from build import ROOT, STAGES, curriculum
from build_site import convert

OUT = ROOT / "docs" / "pdf"
GUIDES = ["MANUAL", "antes-de-una-entrevista", "ante-comisiones", "reuniones-remotas",
          "reuniones-ejecutivas", "comidas-profesionales",
          "accesibilidad-e-inclusion", "cuaderno-de-ejercicios"]

CSS = """
@page{size:A4;margin:16mm 15mm}
body{font:10.5pt/1.5 "Segoe UI",system-ui,sans-serif;color:#111;margin:0}
section{break-before:page} h1{font-size:19pt;color:#4c1d95;line-height:1.2}
h2{font-size:13.5pt;border-bottom:1px solid #bbb;padding-bottom:3px} h2,h3{break-after:avoid}
a{color:#4c1d95;text-decoration:none} img{max-width:100%;break-inside:avoid}
table{border-collapse:collapse;width:100%;font-size:9pt} th,td{border:1px solid #bbb;padding:4px 6px;text-align:left;vertical-align:top}
tr{break-inside:avoid} pre{background:#f4f4f5;padding:8px;white-space:pre-wrap}
/* Evita que la última línea de una sección quede sola en una hoja. */
p,li{orphans:3;widows:3} li{break-inside:avoid}
section>:last-child,section>:nth-last-child(2),li:last-child,li:nth-last-child(2),tr:last-child{break-before:avoid}
.portada{break-before:auto;padding-top:60mm;text-align:center} .portada h1{font-size:28pt}
"""


def browser():
    found = os.environ.get("NAVEGADOR") or next(
        (p for p in [shutil.which(n) for n in ("msedge", "chrome", "chromium", "google-chrome")] if p), None)
    for base in (os.environ.get("ProgramFiles(x86)"), os.environ.get("ProgramFiles")):
        candidate = Path(base or "") / "Microsoft/Edge/Application/msedge.exe"
        if not found and base and candidate.exists():
            found = str(candidate)
    if not found:
        sys.exit("No se encontró Edge ni Chrome; define la variable NAVEGADOR.")
    return found


def wait_pdf(path, seconds=300):
    """Edge puede devolver el control antes de terminar de escribir: espera el archivo completo."""
    limit = time.monotonic() + seconds
    while time.monotonic() < limit:
        if path.exists() and path.read_bytes()[-1024:].rstrip().endswith(b"%%EOF"):
            return True
        time.sleep(0.5)
    return False


def section(source):
    """Una página Markdown lista para imprimir: imágenes absolutas y respuestas desplegadas."""
    body = convert(source)
    # Las barras de navegación no tienen uso en papel.
    body = re.sub(r"<!-- navegación -->\s*<p>.*?</p>", "", body, flags=re.S)
    body = re.sub(r"<!-- navegación: pie -->.*$", "", body, flags=re.S)
    body = re.sub(r"<details", "<details open", body)
    body = re.sub(r'src="(?!https?:)([^"]+)"',
                  lambda m: f'src="{(source.parent / m.group(1)).resolve().as_uri()}"', body)
    # Los enlaces entre archivos no existen dentro del PDF: queda solo el texto.
    body = re.sub(r'<a href="(?!https?:)[^"]*">(.*?)</a>', r"\1", body, flags=re.S)
    # Barra de navegación anterior / índice / siguiente.
    body = re.sub(r"<hr />\s*<p>[^<]*·.*?</p>\s*$", "", body, flags=re.S)
    return f"<section>{body}</section>"


def render(name, title, subtitle, sources, work):
    page = (f'<!doctype html><html lang="es"><meta charset="utf-8"><title>{title}</title><style>{CSS}</style>'
            f'<section class="portada"><h1>{title}</h1><p>{subtitle}</p>'
            "<p>Professional Recruitment Learning Path<br>Contenido CC BY-NC-SA 4.0 · Material formativo, "
            "sin revisión experta · Los ejemplos son ficticios</p></section>"
            + "".join(section(s) for s in sources) + "</html>")
    html_file = work / f"{name}.html"
    html_file.write_text(page, encoding="utf-8")
    target = OUT / f"{name}.pdf"
    target.unlink(missing_ok=True)
    subprocess.run([browser(), "--headless=new", "--disable-gpu", f"--user-data-dir={work / 'perfil'}",
                    "--no-pdf-header-footer", f"--print-to-pdf={target}", html_file.as_uri()],
                   check=True, capture_output=True, timeout=600)
    if not wait_pdf(target):
        sys.exit(f"No se generó {target.name}")
    print(f"{target.name}: {target.stat().st_size / 1e6:.1f} MB")


def main():
    wanted = set(sys.argv[1:])
    OUT.mkdir(parents=True, exist_ok=True)
    rows, names = curriculum()
    stage_of = {block: stage for stage, blocks in STAGES for block in blocks}
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        work = Path(tmp)
        if not wanted or "guia" in wanted:
            docs = [ROOT / "01-learning-path" / "README.md", ROOT / "docs" / "RUTAS.md"]
            docs += [ROOT / "01-learning-path" / b / "README.md" for b in names]
            docs += [ROOT / "docs" / "GLOSARIO.md", ROOT / "docs" / "ROLES_Y_PROFESIONALES.md",
                     ROOT / "docs" / "ETHICS_AND_LIMITATIONS.md"]
            docs += [ROOT / folder / "README.md" for folder in (
                "02-competency-framework", "03-interview-methodologies", "04-professional-cases", "05-question-bank",
                "06-public-sector-chile", "07-private-sector", "08-assessment-laboratory", "09-interview-simulator",
                "10-ai-agents", "12-knowledge-base", "13-evaluation", "14-documents")]
            render("00-guia-del-programa", "Guía del programa",
                   "Malla, rutas, los 32 bloques explicados y glosario", docs, work)
        if not wanted or "espacios" in wanted:
            guides = ROOT / "docs" / "guias"
            render("espacios-manual", "Manual de espacios, protocolo y comportamiento", "Manual integral, guías y cuaderno de ejercicios",
                   [guides / f"{n}.md" for n in GUIDES], work)
            atlas_dir = ROOT / "docs" / "atlas"
            render("espacios-atlas", "Atlas de espacios y escenarios", "Configuraciones de sala y escenarios ficticios",
                   [atlas_dir / "configuraciones.md"] + sorted((atlas_dir / "escenarios").glob("*.md")), work)
        for block, name in names.items():
            if wanted and block not in wanted:
                continue
            folder = ROOT / "01-learning-path" / block
            files = [folder / "README.md"] + [folder / f"{c}.md" for c in rows if c.startswith(block + "-")]
            render(block, f"{block} · {name}", f"Etapa {stage_of[block]} · {len(files) - 1} clases", files, work)


if __name__ == "__main__":
    main()
