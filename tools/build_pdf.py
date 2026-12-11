"""Genera los PDF del programa en docs/pdf/: uno por bloque y una guía general.

Imprime con Edge o Chrome en modo sin ventana; no descarga nada.
Uso: uv run --group site python tools/build_pdf.py [B01 B02 ... guia espacios completo]
"completo" une los PDF ya generados en uno solo; sin argumentos se hace todo.
La variable NAVEGADOR permite indicar otro ejecutable compatible con Chromium.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import url2pathname

from build import COMPLETE_PDF, ROOT, SERIES, STAGES, block_summary, curriculum, title_of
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
.portada{break-before:auto;text-align:center} .portada h1{font-size:24pt;margin-top:6mm}
.portada img{width:100%;max-height:120mm;margin:4mm 0}
.portada .resumen{text-align:left;font-size:11pt} .portada table{text-align:left;margin-top:4mm}
.portada .licencia{color:#555;font-size:9pt;margin-top:6mm}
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


def cover(title, subtitle, summary, figure, contents):
    """Portada con qué trae el archivo, un diagrama y el índice de sus partes."""
    rows = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in contents)
    return (f'<section class="portada"><h1>{title}</h1><p>{subtitle}</p>'
            f'<img src="{figure.resolve().as_uri()}" alt="">'
            f'<p class="resumen">{summary}</p>'
            + (f"<table><tr><th>Parte</th><th>Contenido</th></tr>{rows}</table>" if rows else "")
            + '<p class="licencia">Professional Recruitment Learning Path<br>Contenido CC BY-NC-SA 4.0 · Material '
              "formativo, sin revisión experta · Los ejemplos son ficticios</p></section>")


def render(name, title, subtitle, sources, work, folder=OUT, summary="", figure=None, contents=()):
    page = (f'<!doctype html><html lang="es"><meta charset="utf-8"><title>{title}</title><style>{CSS}</style>'
            + cover(title, subtitle, summary, figure or ROOT / "docs" / "img" / "descargas.svg", contents)
            + "".join(section(s) for s in sources) + "</html>")
    missing = [u for u in re.findall(r'src="(file:[^"]+)"', page) if not Path(url2pathname(urlparse(u).path)).exists()]
    if missing:
        sys.exit(f"{name}: imágenes que no existen: {missing[:3]}")
    html_file = work / f"{name}.html"
    html_file.write_text(page, encoding="utf-8")
    target = folder / f"{name}.pdf"
    target.unlink(missing_ok=True)
    subprocess.run([browser(), "--headless=new", "--disable-gpu", f"--user-data-dir={work / 'perfil'}",
                    "--no-pdf-header-footer", f"--print-to-pdf={target}", html_file.as_uri()],
                   check=True, capture_output=True, timeout=600)
    if not wait_pdf(target):
        sys.exit(f"No se generó {target.name}")
    if folder == OUT:
        record(target)
    print(f"{target.name}: {target.stat().st_size / 1e6:.1f} MB")


def record(target):
    """Anota páginas y peso en docs/pdf/indice.json, que la página de descargas muestra."""
    from pypdf import PdfReader

    index = OUT / "indice.json"
    data = json.loads(index.read_text(encoding="utf-8")) if index.exists() else {}
    data[target.stem] = {"paginas": len(PdfReader(target).pages), "mb": round(target.stat().st_size / 1e6, 1)}
    index.write_text(json.dumps(dict(sorted(data.items())), indent=1) + "\n", encoding="utf-8", newline="\n")


def merge(names, work):
    """Todo el programa en un archivo: portada y rutas, bloques en orden, salas, anexos y glosario."""
    from pypdf import PdfWriter

    path = ROOT / "01-learning-path"
    render("inicio", "Programa completo", f"{len(curriculum()[0])} clases en un solo archivo",
           [path / "README.md", ROOT / "docs" / "RUTAS.md"], work, work,
           summary="Usa los marcadores de tu lector para saltar entre partes.",
           contents=[(block, name) for block, name in names.items()]
           + [("Salas", "manual, guías, atlas y escenarios"), ("Anexos", "material de apoyo, ética y glosario")])
    annexes = [p for folder in SERIES for p in sorted((ROOT / folder).rglob("*.md"))]
    annexes += [ROOT / "docs" / n for n in ("ROLES_Y_PROFESIONALES.md", "ETHICS_AND_LIMITATIONS.md", "GLOSARIO.md")]
    render("anexos", "Anexos y glosario", "Material complementario del programa", annexes, work, work,
           summary="Marco de competencias, métodos, casos, banco de preguntas, sector público y privado, laboratorio, "
                   "simulador, asistentes, habilidades, roles, ética y el glosario de términos.",
           figure=ROOT / "docs" / "img" / "competencias.svg")
    parts = [("Inicio, malla y rutas", work / "inicio.pdf")]
    parts += [(f"{block} · {name}", OUT / f"{block}.pdf") for block, name in names.items()]
    parts += [("Manual de salas y protocolo", OUT / "espacios-manual.pdf"),
              ("Atlas de espacios y escenarios", OUT / "espacios-atlas.pdf"),
              ("Anexos y glosario", work / "anexos.pdf")]
    writer = PdfWriter()
    for title, part in parts:
        writer.append(part, outline_item=title)
    writer.compress_identical_objects()
    writer.page_mode = "/UseOutlines"
    target = OUT / f"{COMPLETE_PDF}.pdf"
    writer.write(target)
    record(target)
    print(f"{target.name}: {len(writer.pages)} páginas, {target.stat().st_size / 1e6:.1f} MB")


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
                   "Malla, rutas, los 32 bloques explicados y glosario", docs, work,
                   summary="Para orientarse antes de estudiar: qué trata cada bloque, qué ruta seguir según tu "
                           "situación y qué significa cada término.",
                   figure=ROOT / "docs" / "img" / "programa.svg",
                   contents=[(f"Etapa {stage}", " · ".join(blocks)) for stage, blocks in STAGES])
        if not wanted or "espacios" in wanted:
            guides = ROOT / "docs" / "guias"
            render("espacios-manual", "Manual de espacios, protocolo y comportamiento", "Manual integral, guías y cuaderno de ejercicios",
                   [guides / f"{n}.md" for n in GUIDES], work,
                   summary="Qué hacer antes, al llegar, durante y al cerrar una entrevista o reunión, presencial o "
                           "remota, distinguiendo costumbre de obligación.",
                   figure=ROOT / "docs" / "img" / "ciclo-reunion.svg",
                   contents=[(n, title_of(guides / f"{name}.md")) for n, name in enumerate(GUIDES, 1)])
            atlas_dir = ROOT / "docs" / "atlas"
            render("espacios-atlas", "Atlas de espacios y escenarios", "Configuraciones de sala y escenarios ficticios",
                   [atlas_dir / "configuraciones.md"] + sorted((atlas_dir / "escenarios").glob("*.md")), work,
                   summary="Planos de sala comentados y escenarios ficticios con alternativas razonadas, "
                           "variaciones culturales, accesibilidad y rúbrica. Son esquemas, no certificaciones.",
                   figure=ROOT / "docs" / "img" / "atlas-recorrido.svg",
                   contents=[(n, title_of(p)) for n, p in enumerate(sorted((atlas_dir / "escenarios").glob("*.md")), 1)])
        for block, name in names.items():
            if wanted and block not in wanted:
                continue
            folder = ROOT / "01-learning-path" / block
            files = [folder / "README.md"] + [folder / f"{c}.md" for c in rows if c.startswith(block + "-")]
            render(block, f"{block} · {name}", f"Etapa {stage_of[block]} · {len(files) - 1} clases", files, work,
                   summary=block_summary(block), figure=folder / "img" / "mapa.svg",
                   contents=[(f.stem, title_of(f).split("— ", 1)[1]) for f in files[1:]])
        if not wanted or "completo" in wanted:
            merge(names, work)


if __name__ == "__main__":
    main()
