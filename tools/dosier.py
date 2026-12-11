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
    "04-entrevista-comision": ("Entrevista con la comisión", "Presentación de entrada|Sala, comisión y protocolo|Preguntas probables|Relatos con evidencia|Brechas y cómo explicarlas|Preguntas que haré"),
    "05-prueba-tecnica": ("Prueba técnica", "Temas del aviso|Ejercicios|Cómo explicar mi razonamiento"),
    "06-evaluacion-psicolaboral": ("Evaluación psicolaboral", "Qué esperar|Mis derechos|Cómo prepararme sin fingir"),
    "07-cierre-y-condiciones": ("Cierre y condiciones", "Renta y calidad contractual|Resultados posibles|Seguimiento"),
    "08-plan-de-preparacion": ("Plan de preparación", "Calendario día a día|Lista de control del día"),
    "09-institucion-y-contexto": ("Institución y contexto", "Qué hace|Cifras y hechos recientes|Herramientas y datos|Normas que conviene conocer|Pendiente de leer"),
    "11-ficha-del-aviso": ("Ficha completa de la postulación", "Identificación|Renta y condiciones|Funciones|Perfil y competencias|Requisitos|Etapas y calendario"),
    "10-plan-de-aporte": ("Mi plan: 30 días, 90 días y un año", "Primeros 30 días|Primeros 90 días|Durante el año|Riesgos"),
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


# Hoja pensada para leer en pantalla o impresa: letra grande, texto corrido y páginas numeradas.
CSS = """
@page{size:A4;margin:15mm 15mm 17mm;@bottom-right{content:counter(page);font:10pt "Segoe UI",sans-serif;color:#555}}
body{font:12.5pt/1.45 "Segoe UI",system-ui,sans-serif;color:#111;margin:0}
h1{font-size:20pt;color:#fff;background:#4c1d95;padding:6px 12px;border-radius:4px;margin:0 0 10px}
h2{font-size:15pt;color:#4c1d95;border-bottom:2px solid #c4b5fd;padding-bottom:2px;margin:16px 0 8px}
h3{font-size:13pt;margin:12px 0 4px} h1,h2,h3{break-after:avoid} p{margin:6px 0} p,li{orphans:3;widows:3}
ul,ol{margin:6px 0;padding-left:22px} li{margin:2px 0;break-inside:avoid}
table{border-collapse:collapse;width:100%;font-size:11pt;margin:8px 0} th,td{border:1px solid #999;padding:4px 7px;text-align:left;vertical-align:top}
th{background:#ede9fe} tr,img,blockquote,pre{break-inside:avoid} img{width:100%;margin:4px 0}
blockquote{border-left:5px solid #7c3aed;margin:8px 0;padding:2px 14px;background:#f5f3ff}
pre{background:#f4f4f5;padding:8px;white-space:pre-wrap;font-size:9.5pt;line-height:1.35} code{font-family:Consolas,monospace}
a{color:#4c1d95;text-decoration:none;overflow-wrap:anywhere} section{margin-top:22px} section:first-of-type{margin-top:0}
.indice{font-size:12pt;border:2px solid #c4b5fd;border-radius:6px;padding:4px 16px;margin-bottom:18px}
"""

# Orden de lectura del documento completo: primero lo que se usa en la entrevista.
ORDER = ["18", "19", "16", "04", "17", "15", "13", "14", "10", "09", "05", "08", "00", "11", "07", "06", "01", "02", "03"]


def page(title, files, index=False):
    import build_pdf
    body = "".join(build_pdf.section(f) for f in files).replace("<li>[ ]", '<li style="list-style:none">☐').replace("[ ]", "☐")
    toc = ""
    if index:
        items = "".join(f"<li>{f.read_text(encoding='utf-8').splitlines()[0].lstrip('# ')}</li>" for f in files)
        toc = f'<div class="indice"><p><b>{title} · documento privado. En orden de lectura:</b></p><ol>{items}</ol></div>'
    return (f'<!doctype html><html lang="es"><meta charset="utf-8"><title>{title}</title><style>{CSS}</style>'
            f"{toc}{body}</html>")


def gray(pdf):
    """Copia en blanco y negro para imprimir (requiere PyMuPDF; sin él se omite)."""
    try:
        import fitz
    except ImportError:
        print("Sin PyMuPDF: no se creó la copia en blanco y negro")
        return
    document = fitz.open(pdf)
    document.recolor(components=1)
    document.save(pdf.with_name(f"{pdf.stem}-bn.pdf"), garbage=4, deflate=True)
    document.close()


def export(name, base=BASE):
    """Un PDF por informe y uno con todo, en la subcarpeta pdf/ del dosier."""
    import build_pdf  # requiere el paquete markdown y un navegador Chromium
    source = folder(name, base)
    found = {p.stem[:2]: p for p in source.glob("[0-9][0-9]-*.md")}
    if not found:
        sys.exit(f"No hay informes en {source}")
    ordered = [found[k] for k in ORDER if k in found] + [p for k, p in sorted(found.items()) if k not in ORDER]
    out = source / "pdf"
    out.mkdir(exist_ok=True)
    for old in out.glob("*.pdf"):
        old.unlink()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        work = Path(tmp)
        jobs = [(p.stem, [p], False) for p in ordered] + [("dosier-completo", ordered, True)]
        # Los archivos entrega-*.md son para otras personas: salen aparte y sin notas privadas.
        jobs += [(p.stem, [p], False) for p in sorted(source.glob("entrega-*.md"))]
        for target, files, index in jobs:
            html_file = work / f"{target}.html"
            html = page("Preparación de la entrevista" if index else target, files, index)
            if target.startswith("entrega-"):  # hoja para repartir
                html += ("<style>body{font-size:12pt}table{font-size:10.5pt}h1{font-size:18pt}ol:last-of-type{font-size:10pt}"
                         "img{width:100%;display:block;margin:4px auto}</style>")
            html_file.write_text(html, encoding="utf-8")
            pdf = out / f"{target}.pdf"
            subprocess.run([build_pdf.browser(), "--headless=new", "--disable-gpu", f"--user-data-dir={work / 'perfil'}",
                            "--no-pdf-header-footer", f"--print-to-pdf={pdf}", html_file.as_uri()],
                           check=True, capture_output=True, timeout=600)
            if not build_pdf.wait_pdf(pdf):
                sys.exit(f"No se generó {pdf.name}")
            print(pdf.relative_to(source))
            if index or target.startswith("entrega-"):
                gray(pdf)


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
