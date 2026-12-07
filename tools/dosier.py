"""Crea el dosier privado de una oferta y exporta sus informes a PDF.

Uso:
  uv run python tools/dosier.py nuevo <nombre-corto> [--url URL]
  uv run --group site python tools/dosier.py pdf <nombre-corto>

Todo queda en private/postulaciones/<nombre-corto>/, carpeta que git ignora.
"""
import argparse
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "private" / "postulaciones"

# Un informe por etapa. Cada título entre barras es una sección que hay que completar.
REPORTS = {
    "00-oferta-y-ajuste": ("Oferta y ajuste", "Datos del aviso|Calendario y etapas|Requisitos frente a mi evidencia|Brechas|Pendiente de confirmar"),
    "01-postulacion-y-admisibilidad": ("Postulación y admisibilidad", "Qué envié|Requisitos excluyentes|Documentos que puedo tener que acreditar"),
    "02-pruebas-en-linea": ("Pruebas en línea", "Qué pruebas anuncia el aviso|Cómo me preparo|Resultado y aprendizajes"),
    "03-filtro-curricular": ("Filtro curricular", "Criterios publicados|Cómo se ve mi currículum|Dudas que puede generar"),
    "04-entrevista-comision": ("Entrevista con la comisión", "Presentación de entrada|Preguntas probables|Relatos con evidencia|Brechas y cómo explicarlas|Preguntas que haré"),
    "05-prueba-tecnica": ("Prueba técnica", "Temas del aviso|Ejercicios|Cómo explicar mi razonamiento"),
    "06-evaluacion-psicolaboral": ("Evaluación psicolaboral", "Qué esperar|Mis derechos|Cómo prepararme sin fingir"),
    "07-cierre-y-condiciones": ("Cierre y condiciones", "Renta y calidad contractual|Resultados posibles|Seguimiento"),
    "08-plan-de-preparacion": ("Plan de preparación", "Calendario día a día|Lista de control del día"),
    "09-institucion-y-contexto": ("Institución y contexto", "Qué hace|Cifras y hechos recientes|Herramientas y datos|Normas que conviene conocer|Pendiente de leer"),
}


def folder(name, base=BASE):
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", name):
        sys.exit("Usa un nombre corto en minúsculas, números y guiones.")
    return base / name


def create(name, url="", base=BASE):
    """Crea las plantillas que falten; nunca sobrescribe lo ya escrito."""
    target = folder(name, base)
    target.mkdir(parents=True, exist_ok=True)
    made = []
    for stem, (title, sections) in REPORTS.items():
        path = target / f"{stem}.md"
        if path.exists():
            continue
        body = "".join(f"## {s}\n\nPendiente.\n\n" for s in sections.split("|"))
        source = f"Aviso: {url}\n\n" if url else ""
        path.write_text(f"# {title}\n\n{source}{body}", encoding="utf-8", newline="\n")
        made.append(path.name)
    return made


CSS = """.nota{font-size:9pt;color:#555} blockquote{border-left:4px solid #7c3aed;margin:8px 0;padding:2px 12px;background:#f5f3ff}"""


def export(name, base=BASE):
    """Un PDF por informe y uno con todo, en la subcarpeta pdf/ del dosier."""
    import build_pdf  # requiere el paquete markdown y un navegador Chromium
    source = folder(name, base)
    reports = sorted(p for p in source.glob("*.md") if p.name != "README.md")
    if not reports:
        sys.exit(f"No hay informes en {source}")
    out = source / "pdf"
    out.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        work = Path(tmp)
        for target, files in [(p.stem, [p]) for p in reports] + [("dosier-completo", reports)]:
            page = (f'<!doctype html><html lang="es"><meta charset="utf-8"><style>{build_pdf.CSS}{CSS}'
                    "section:first-of-type{break-before:auto}</style>"
                    '<div class="nota">Documento privado de preparación</div>'
                    + "".join(build_pdf.section(f) for f in files).replace("[ ]", "☐").replace("[x]", "☑") + "</html>")
            html_file = work / f"{target}.html"
            html_file.write_text(page, encoding="utf-8")
            pdf = out / f"{target}.pdf"
            pdf.unlink(missing_ok=True)
            subprocess.run([build_pdf.browser(), "--headless", "--disable-gpu", f"--user-data-dir={work / 'perfil'}",
                            "--no-pdf-header-footer", f"--print-to-pdf={pdf}", html_file.as_uri()],
                           check=True, capture_output=True, timeout=600)
            if not pdf.exists():
                sys.exit(f"No se generó {pdf.name}")
            print(pdf.relative_to(source))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("accion", choices=["nuevo", "pdf"])
    parser.add_argument("nombre")
    parser.add_argument("--url", default="")
    args = parser.parse_args()
    if args.accion == "nuevo":
        print("\n".join(create(args.nombre, args.url)) or "El dosier ya estaba completo.")
    else:
        export(args.nombre)


if __name__ == "__main__":
    main()
