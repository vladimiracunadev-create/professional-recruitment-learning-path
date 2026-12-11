"""Genera el portal estático en site/ a partir de los Markdown del repositorio.

Uso: uv run --group site python tools/build_site.py
"""
import html
import os
import re
import shutil
from pathlib import Path

import markdown

from build import slug

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
REPO = "https://github.com/vladimiracunadev-create/professional-recruitment-learning-path"
PUBLIC = ["README.md", "CURRICULUM.md", "SOURCES.md", "CONTRIBUTING.md", "SECURITY.md", "CODE_OF_CONDUCT.md", "LICENSE-CONTENT.md", "TRADEMARKS.md", "THIRD_PARTY_NOTICES.md", "STATUS.md", "ROADMAP.md", "CHANGELOG.md", "docs", "01-learning-path",
          "02-competency-framework", "03-interview-methodologies", "04-professional-cases",
          "05-question-bank", "06-public-sector-chile", "07-private-sector", "08-assessment-laboratory",
          "09-interview-simulator", "10-ai-agents", "11-skills", "12-knowledge-base",
          "13-evaluation", "14-documents"]

CSS = """
:root{--bg:#fff;--fg:#1f2328;--card:#f6f8fa;--line:#d0d7de;--accent:#6e40c9}
@media(prefers-color-scheme:dark){:root{--bg:#0d1117;--fg:#e6edf3;--card:#161b22;--line:#30363d;--accent:#a371f7}}
body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.65 system-ui,sans-serif}
header{border-bottom:3px solid var(--accent);background:var(--card);padding:14px 20px}
header{display:flex;flex-wrap:wrap;gap:4px 18px} header a{font-weight:600;text-decoration:none}
main{max-width:860px;margin:auto;padding:24px 20px 60px}
a{color:var(--accent)} p,li{overflow-wrap:anywhere} h1,h2{line-height:1.25} h2{border-bottom:1px solid var(--line);padding-bottom:6px;margin-top:2em}
table{border-collapse:collapse;display:block;overflow-x:auto} th,td{border:1px solid var(--line);padding:7px 11px;text-align:left}
th,pre,details{background:var(--card)} pre{padding:14px;overflow:auto;border-radius:8px}
details{padding:10px 14px;border-radius:8px} img{max-width:100%}
"""

PAGE = """<!doctype html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title>
<link rel="stylesheet" href="{base}style.css"></head><body>
<header><a href="{base}index.html">🎯 Reclutamiento</a><a href="{base}01-learning-path/index.html">Malla</a>
<a href="{base}CURRICULUM.html">Clases</a><a href="{base}docs/RUTAS.html">Rutas</a><a href="{base}docs/atlas/index.html">Atlas</a>
<a href="{base}docs/guias/index.html">Guías</a>
<a href="{base}09-interview-simulator/web/index.html">Simulador</a><a href="{base}docs/GLOSARIO.html">Glosario</a><a href="{base}docs/pdf/index.html">PDF</a><a href="{base}SOURCES.html">Fuentes</a><a href="{base}STATUS.html">Estado</a><a href="{repo}">GitHub</a></header><main>{body}</main>
</body></html>"""


# El simulador es una página suelta: en el portal recibe la misma salida que las demás.
SIMULATOR_NAV = ('<nav aria-label="Navegación del portal"><a href="../../index.html">🏠 Portada</a> · '
                 '<a href="../../01-learning-path/index.html">🗺️ Malla</a> · '
                 '<a href="../../docs/RUTAS.html">🧭 Rutas</a> · <a href="../../docs/atlas/index.html">📐 Atlas</a> · '
                 '<a href="../../docs/guias/index.html">📚 Guías</a> · '
                 '<a href="../index.html">📂 Acerca del simulador</a></nav>')


def page_name(path):
    return path.with_name("index.html" if path.name == "README.md" else path.stem + ".html")


def convert(source):
    """Markdown a HTML: enlaces internos a .html."""
    text = source.read_text(encoding="utf-8")
    text = re.sub(r"<details>", '<details markdown="1">', text)
    text = text.replace('<div align="center">', '<div align="center" markdown="1">')
    # Las alertas de GitHub ([!NOTE]...) se muestran como citas con rótulo.
    labels = {"NOTE": "ℹ️ Nota", "IMPORTANT": "⚠️ Importante"}
    text = re.sub(r"> \[!(NOTE|IMPORTANT)\]", lambda m: "> **" + labels[m.group(1)] + "**\n>", text)
    body = markdown.markdown(text, extensions=["tables", "fenced_code", "md_in_html", "toc"],
                             extension_configs={"toc": {"slugify": lambda value, separator: slug(value)}})

    def fix(match):
        link = match.group(1)
        if re.match(r"https?:|#|mailto:", link):
            return match.group(0)
        path, _, mark = link.partition("#")
        target = (source.parent / path).resolve()
        if target.suffix == ".md":
            anchor = f"#{mark}" if mark else ""
            return f'href="{os.path.relpath(page_name(target), source.parent.resolve()).replace(os.sep, "/")}{anchor}"'
        if target.is_relative_to(ROOT / "09-interview-simulator" / "web"):
            return f'href="{os.path.relpath(target, source.parent.resolve()).replace(os.sep, "/")}"'
        # Los PDF se descargan: la vista previa del repositorio no muestra el documento completo.
        view = "raw" if target.suffix == ".pdf" else "blob"
        return f'href="{REPO}/{view}/main/{target.relative_to(ROOT).as_posix()}"'

    return re.sub(r'href="([^"]+)"', fix, body)


def main():
    shutil.rmtree(SITE, ignore_errors=True)
    SITE.mkdir()
    (SITE / "style.css").write_text(CSS, encoding="utf-8")
    files = []
    for entry in PUBLIC:
        path = ROOT / entry
        files += sorted(path.rglob("*.md")) if path.is_dir() else [path]
    for source in files:
        target = SITE / page_name(source.relative_to(ROOT))
        target.parent.mkdir(parents=True, exist_ok=True)
        # El primer encabezado, no la primera línea: la portada empieza con un <div>.
        heading = re.search(r"^#{1,2} (.+)$", source.read_text(encoding="utf-8-sig"), re.M)
        title = html.escape(heading.group(1) if heading else source.stem)
        base = "../" * (len(target.relative_to(SITE).parts) - 1)
        target.write_text(PAGE.format(title=title, base=base, repo=REPO, body=convert(source)), encoding="utf-8")
    shutil.copytree(ROOT / "09-interview-simulator" / "web", SITE / "09-interview-simulator" / "web")
    simulator = SITE / "09-interview-simulator" / "web" / "index.html"
    page = simulator.read_text(encoding="utf-8").replace("<header>", "<header>\n  " + SIMULATOR_NAV, 1)
    simulator.write_text(page.replace("</main>", "</main>\n<footer>" + SIMULATOR_NAV + "</footer>", 1), encoding="utf-8")
    for image in [*ROOT.glob("01-learning-path/*/img/*.svg"), *ROOT.glob("docs/img/*.svg"), *ROOT.glob("docs/atlas/img/*.svg")]:
        target = SITE / image.relative_to(ROOT)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(image, target)
    print(f"{len(files)} páginas en site/")


if __name__ == "__main__":
    main()
