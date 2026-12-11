"""Genera índices, fuentes y navegación a partir de la malla y el registro de fuentes.

Fuentes de verdad: tools/malla.json, sources/bibliography.json y las clases escritas.
Uso: uv run python tools/build.py [--check]
"""
import argparse
import json
import os
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "01-learning-path"
MARK = "<!-- generado: fuentes y navegación -->"
TOP_NAV = "<!-- navegación -->"
FOOT_NAV = "<!-- navegación: pie -->"
# Páginas que no reciben pie: la portada es la entrada, los otros son textos legales o reglas para agentes.
NO_NAV = {"README.md", "AGENTS.md", "LICENSE-CONTENT.md"}
def load_json(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def bibliography():
    """Registro base más los archivos de sources/extra (uno por tanda de autoría)."""
    data = load_json("sources/bibliography.json")
    for extra in sorted((ROOT / "sources" / "extra").glob("*.json")):
        for key, value in json.loads(extra.read_text(encoding="utf-8")).items():
            known = data["fuentes"].setdefault(key, value)
            if known["url"].lower() != value["url"].lower():
                raise ValueError(f"clave de fuente repetida con otra obra: {key} ({extra.name})")
    return data


def malla():
    """Malla vigente: etapas, bloques y clases."""
    return load_json("tools/malla.json")["etapas"]


def curriculum():
    """Devuelve ({id: fila}, {bloque: título}) en orden de recorrido."""
    rows, titles = {}, {}
    for stage in malla():
        for block in stage["bloques"]:
            titles[block["id"]] = block["titulo"]
            for item in block["clases"]:
                rows[item["id"]] = {"id": item["id"], "bloque": block["titulo"],
                                    "clase": item["titulo"], "aporte": item["aporte"]}
    return rows, titles


STAGES = [(f"{s['numero']} · {s['titulo']}", [b["id"] for b in s["bloques"]]) for s in malla()]


def title_of(path):
    return path.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()


def strip_nav(body):
    """Quita las barras de navegación generadas, para no contarlas como texto de la clase."""
    return re.sub(rf"(?m)^{TOP_NAV}\n[^\n]*\n\n?", "", body)


def class_nav(path, previous, following):
    """Anterior, bloque, malla, portada y siguiente. En los bordes salta al bloque vecino."""
    block = path.parent.name

    def link(other, arrow_left):
        name = other.stem
        target = other.name if other.parent == path.parent else f"../{other.parent.name}/{other.name}"
        scope = "" if other.parent == path.parent else "bloque "
        if arrow_left:
            return f"[← {'Anterior' if not scope else 'Bloque anterior'}: {name}]({target})"
        return f"[{'Siguiente' if not scope else 'Siguiente bloque'}: {name} →]({target})"

    return " · ".join([
        link(previous, True) if previous else "[← Cómo se navega](../../docs/NAVIGATION.md)",
        f"[📂 Bloque {block}](README.md)",
        "[🗺️ Malla](../README.md)",
        "[🧭 Rutas](../../docs/RUTAS.md)",
        "[🏠 Portada](../../README.md)",
        link(following, False) if following else "[🏁 Fin del programa: elige una ruta →](../../docs/RUTAS.md)"])


def render_class(path, previous, following, sources):
    body = strip_nav(path.read_text(encoding="utf-8").split(MARK)[0]).rstrip()
    keys = [k.strip() for k in re.search(r"<!-- fuentes: (.+?) -->", body).group(1).split(",")]
    image = f"img/{path.stem}.svg"
    if (path.parent / image).exists() and image not in body:
        figure = f"![Diagrama de {title_of(path)}]({image})"
        body = body.replace("## Modelo mental" + chr(10), chr(10).join(["## Modelo mental", figure, "", ""]), 1)
    nav = class_nav(path, previous, following)
    found = re.search(r"<!-- fuentes: .+? -->\n", body)
    body = body[:found.end()] + f"\n{TOP_NAV}\n{nav}\n" + body[found.end():]
    lines = [body, "", MARK, "## Fuentes",
             f"Registro verificado el {sources['verificado']}. Lee la fuente antes de citar una cifra.", ""]
    lines += [f"- {sources['fuentes'][k]['cita']} <{sources['fuentes'][k]['url']}>" for k in keys]
    return "\n".join(lines + ["", "---", "", nav, ""])


GUIDE = ("<!-- guía: inicio -->", "<!-- guía: fin -->")
REPO = "https://github.com/vladimiracunadev-create/professional-recruitment-learning-path"
COMPLETE_PDF = "programa-completo"


def pdf_url(name):
    """Enlace que descarga el archivo; la vista de GitHub solo muestra unas pocas páginas."""
    return f"{REPO}/releases/latest/download/{name}.pdf"


def block_summary(block):
    """Las primeras frases de «De qué trata este bloque», sin enlaces."""
    text = (PATH / block / "README.md").read_text(encoding="utf-8")
    found = re.search(r"## De qué trata este bloque\n+(.+?)\n\n", text)
    paragraph = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", found.group(1))
    chosen = ""
    for sentence in re.split(r"(?<=[.?!]) +", paragraph):
        chosen += sentence + " "
        if len(chosen) > 220:
            break
    return chosen.strip()


def pdf_size(name):
    """«123 páginas · 2,1 MB», según el índice que deja build_pdf.py."""
    path = ROOT / "docs" / "pdf" / "indice.json"
    data = json.loads(path.read_text(encoding="utf-8")).get(name) if path.exists() else None
    if not data:
        return ""
    pages = f"{data['paginas']:,}".replace(",", ".")
    megas = f"{data['mb']:.1f}".replace(".", ",")
    return f"{pages} páginas · {megas} MB"


def download(name, label="Descargar PDF"):
    size = pdf_size(name)
    return f"**[⬇️ {label}]({pdf_url(name)})**" + (f" · {size}" if size else "")


def render_downloads(rows, names):
    """docs/pdf/README.md: qué trae cada PDF, con su gráfico y su enlace de descarga."""
    lines = ["# Descargas en PDF", "",
             "Cada enlace **descarga** el archivo para leerlo completo en tu lector: la vista previa de GitHub "
             "muestra solo una parte. Todos incluyen los diagramas del programa y llevan una portada que dice "
             "qué hay dentro.", "",
             "![Qué contiene cada descarga y cuál conviene bajar](../img/descargas.svg)", "",
             "## Todo el programa en un archivo", "",
             f"Las {len(rows)} clases con sus diagramas, las guías de bloque, las rutas, el manual de salas, el atlas, "
             "el material de apoyo y el glosario. Los marcadores del lector permiten saltar de un bloque a otro.", "",
             download(COMPLETE_PDF, "Descargar todo el programa"), "",
             "## Guía y práctica de salas", "",
             "### Guía del programa", "",
             "Para orientarse antes de estudiar: la malla, las rutas según tu situación, cada bloque explicado "
             "y el glosario.", "", "![El programa en 8 etapas](../img/programa.svg)", "",
             download("00-guia-del-programa"), "",
             "### Manual de salas y protocolo", "",
             "Qué hacer antes, al llegar, durante y al cerrar una entrevista o reunión, presencial o remota. Incluye "
             "las guías rápidas ante comisiones, reuniones ejecutivas, comidas profesionales y accesibilidad, más "
             "un cuaderno de ejercicios.", "", "![El ciclo de una reunión](../img/ciclo-reunion.svg)", "",
             download("espacios-manual"), "",
             "### Atlas de espacios y escenarios", "",
             "Planos de sala comentados y escenarios ficticios con objetivo, roles, problema, alternativas "
             "razonadas, variaciones culturales, accesibilidad y rúbrica de conductas.", "",
             "![Cómo se usa el atlas](../img/atlas-recorrido.svg)", "",
             download("espacios-atlas"), "",
             "## Un PDF por bloque", "",
             "Cada uno trae la guía del bloque, su mapa y todas sus clases con diagramas, ejemplos, ejercicios "
             "y fuentes."]
    for stage, blocks in STAGES:
        lines += ["", f"## Etapa {stage}"]
        for block in blocks:
            count = sum(cid.startswith(block + "-") for cid in rows)
            lines += ["", f"### {block} — {names[block]}", "", block_summary(block), "",
                      f"![Mapa del bloque {block}](../../01-learning-path/{block}/img/mapa.svg)", "",
                      f"{count} clases · " + download(block, f"Descargar {block}")]
    return chr(10).join(lines + [""])


def glossary():
    """Términos de sources/glosario/*.json agrupados sin distinguir mayúsculas."""
    terms = {}
    for path in sorted((ROOT / "sources" / "glosario").glob("*.json")):
        for item in json.loads(path.read_text(encoding="utf-8")):
            entry = terms.setdefault(item["termino"].strip().casefold(),
                                     {"termino": item["termino"].strip(), "definicion": item["definicion"].strip(), "clases": []})
            if item["clase"] not in entry["clases"]:
                entry["clases"].append(item["clase"])
    return terms


def render_glossary():
    def plain(text):
        return unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().casefold()

    entries = sorted(glossary().values(), key=lambda e: plain(e["termino"]))
    letters = {}
    for e in entries:
        letters.setdefault((plain(e["termino"])[:1] or "#").upper(), []).append(e)
    lines = ["# Glosario de términos", "",
             f"{len(entries)} términos usados en el programa, con la clase donde se desarrollan. "
             "Son definiciones de trabajo para estudiar: en materia legal manda el texto oficial vigente.", "",
             "![Cómo usar el glosario](img/glosario.svg)", "",
             " · ".join(f"[{letter}](#{letter.lower()})" for letter in letters), ""]
    for letter, items in letters.items():
        lines += [f"## {letter}", ""]
        for e in items:
            links = ", ".join(f"[{c}](../01-learning-path/{c[:3]}/{c}.md)" for c in e["clases"])
            lines += [f"**{e['termino']}** — {e['definicion']} _Ver {links}._", ""]
    return chr(10).join(lines)


def render_block(block, rows, written, names, stage, sources):
    """Índice de bloque: conserva la guía escrita a mano entre las marcas y genera el resto."""
    path = PATH / block / "README.md"
    old = path.read_text(encoding="utf-8") if path.exists() else ""
    guide = old.split(GUIDE[0], 1)[1].split(GUIDE[1], 1)[0].strip() if GUIDE[0] in old else ""
    ids = [cid for cid in rows if cid.startswith(block + "-")]
    order = list(names)
    at = order.index(block)
    lines = [f"# {block} — {names[block]}", "",
             f"**Etapa {stage}** · {len(ids)} clases, de lo básico a lo avanzado.", "",
             TOP_NAV, f"[▶️ Empezar: {ids[0]}]({ids[0]}.md) · [📋 Índice de clases](#índice-de-clases) · "
             "[🗺️ Malla](../README.md) · [🏠 Portada](../../README.md) · "
             f"[⬇️ Bloque en PDF]({pdf_url(block)})", "",
             GUIDE[0], "", guide, "", GUIDE[1], "",
             "## Índice de clases", "", "| Clase | Tema |", "|---|---|"]
    for cid in ids:
        title = title_of(written[cid]).split("— ", 1)[1]
        lines.append(f"| [{cid}]({cid}.md) | {title} |")
    found = re.search(r"<!-- fuentes: (.+?) -->", guide)
    if found:
        lines += ["", "## Fuentes del bloque", ""]
        lines += [f"- {sources['fuentes'][k]['cita']} <{sources['fuentes'][k]['url']}>"
                  for k in (k.strip() for k in found.group(1).split(","))]
        lines += ["", "Cada clase tiene además su propia sección de fuentes."]
    nav = [f"[← {order[at - 1]}](../{order[at - 1]}/README.md)" if at else "[← Cómo se navega](../../docs/NAVIGATION.md)",
           "[🗺️ Malla](../README.md)", "[🧭 Rutas](../../docs/RUTAS.md)", "[📖 Glosario](../../docs/GLOSARIO.md)",
           "[🏠 Portada](../../README.md)", f"[▶️ Empezar: {ids[0]}]({ids[0]}.md)",
           f"[{order[at + 1]} →](../{order[at + 1]}/README.md)" if at + 1 < len(order)
           else "[🏁 Fin del programa →](../../docs/RUTAS.md)"]
    return chr(10).join(lines + ["", "---", "", " · ".join(nav), ""])


ROUTE_MARKS = ("<!-- rutas: inicio -->", "<!-- rutas: fin -->")


def slug(text):
    """Ancla como la genera GitHub para un encabezado."""
    return re.sub(r"[^\w\- ]", "", text.lower()).replace(" ", "-")


def route_blocks(route):
    return sorted({c[:3] for _, ids in route["fases"] for c in ids})


def render_routes(routes, rows):
    """docs/RUTAS.md: cada ruta con para quién es, fases, clases y señal de avance."""
    groups = {}
    for r in routes:
        groups.setdefault(r["grupo"], []).append(r)
    lines = ["# Rutas según tu situación o tu rol", "",
             f"{len(routes)} recorridos que reutilizan las mismas clases: no son cursos separados. Elige el más cercano, "
             "haz sus tres fases en orden y vuelve a los fundamentos cuando algo no se entienda. "
             "Puedes combinar dos rutas.", "", "![Cómo elegir una ruta](img/rutas.svg)", ""]
    for group, items in groups.items():
        lines += [f"## {group}", ""]
        for r in items:
            lines += [f"### {r['icono']} {r['nombre']}", "", f"**Para quién:** {r['para']}", "",
                      f"**Error que conviene evitar:** {r['riesgo']}", "",
                      "| Fase | Clases, en orden |", "|---|---|"]
            for n, (phase, ids) in enumerate(r["fases"], 1):
                links = " · ".join(f"[{c} {rows[c]['clase']}](../01-learning-path/{c[:3]}/{c}.md)" for c in ids)
                lines.append(f"| {n}. {phase} | {links} |")
            blocks = " · ".join(f"[{b}](../01-learning-path/{b}/README.md)" for b in route_blocks(r))
            lines += ["", f"**Entregable:** {r['resultado']}", "", f"**Señal de que avanzaste:** {r['listo']}", "",
                      f"**Para profundizar, bloques completos:** {blocks}", ""]
    lines += ["---", "", "[← Portada](../README.md) · [Glosario](GLOSARIO.md) · [Malla](../01-learning-path/README.md)", ""]
    return chr(10).join(lines)


def route_summary(routes):
    """Tabla resumida que se inserta en el README principal."""
    lines, group = [], None
    for r in routes:
        if r["grupo"] != group:
            group = r["grupo"]
            lines += ["", f"### {group}", "", "| Si tu situación o rol es… | Empieza por | Bloques | Deberías poder mostrar |",
                      "|---|---|---|---|"]
        first = r["fases"][0][1][0]
        link = f"docs/RUTAS.md#{slug(r['icono'] + ' ' + r['nombre'])}"
        blocks = " · ".join(f"[{b}](01-learning-path/{b}/README.md)" for b in route_blocks(r))
        lines.append(f"| {r['icono']} [**{r['nombre']}**]({link}) | [{first}](01-learning-path/{first[:3]}/{first}.md) | {blocks} | {r['resultado']} |")
    return chr(10).join(lines)


def works(sources):
    """Agrupa las claves por obra (mismo enlace) y da a las normas un título sin artículos."""
    found = {}
    for key, value in sources["fuentes"].items():
        url = value["url"].lower().rstrip("/").replace("//www.", "//")
        law = re.search(r"bcn\.cl.*?(?:idnorma|idley)=(\d+)", url)
        identity = law.group(1) if law else url
        title = value["cita"]
        if law or "articles-95516" in url:
            title = re.split(r",? (?=arts?\. |en particular|\(versi|Libro )|: arts\.|\. (?=BCN|LeyChile|Texto)", title)[0].rstrip(" ,.:") + "."
        work = found.setdefault(identity, {"titulo": title, "url": value["url"], "claves": []})
        work["claves"].append(key)
        if len(title) < len(work["titulo"]):
            work["titulo"] = title
    return found


def outputs():
    """Devuelve {ruta: contenido} de todo lo generado."""
    rows, names = curriculum()
    sources = bibliography()
    out = {}
    developed = sorted(PATH.glob("B*/B*-C*.md"))
    # Una sola secuencia en el orden de la malla: la última clase de un bloque sigue en el bloque siguiente.
    by_id = {p.stem: p for p in developed}
    sequence = [by_id[cid] for cid in rows if cid in by_id]
    for i, f in enumerate(sequence):
        out[f] = render_class(f, sequence[i - 1] if i else None,
                              sequence[i + 1] if i + 1 < len(sequence) else None, sources)
    written = {p.stem: p for p in developed}
    done = {block for block in names if all(cid in written for cid in rows if cid.startswith(block + "-"))}
    stage_of = {block: stage for stage, blocks in STAGES for block in blocks}
    for block in names:
        out[PATH / block / "README.md"] = render_block(block, rows, written, names, stage_of[block], sources)
    out[ROOT / "docs" / "GLOSARIO.md"] = render_glossary()
    out[ROOT / "docs" / "pdf" / "README.md"] = render_downloads(rows, names)
    routes = load_json("tools/rutas.json")
    out[ROOT / "docs" / "RUTAS.md"] = render_routes(routes, rows)

    index = ["# Malla curricular", "",
             f"{len(names)} bloques · {len(rows)} clases ordenadas en {len(STAGES)} etapas. "
             "El número del bloque es su identificador; la etapa indica el orden recomendado.", "",
             "![El programa en 8 etapas](../docs/img/programa.svg)", ""]
    for stage, blocks in STAGES:
        index += [f"## Etapa {stage}", "", "| Bloque | Tema | Clases |", "|---|---|---:|"]
        index += [f"| [{b}]({b}/README.md) | {names[b]} | {sum(c.startswith(b + '-') for c in rows)} |"
                  for b in blocks]
        index.append("")
    out[PATH / "README.md"] = "\n".join(index)

    words = sum(len(strip_nav(out[p]).split()) for p in developed)
    out[ROOT / "STATUS.md"] = "\n".join([
        "# Estado verificable", "", "Generado por `tools/build.py`. No editar a mano.", "",
        "![De dónde sale cada página](docs/img/generacion.svg)", "",
        "| Indicador | Valor |", "|---|---|",
        f"| Bloques en la malla | {len(names)} |",
        f"| Clases en la malla | {len(rows)} |",
        f"| Palabras en las clases | {words} |",
        f"| Términos en el glosario | {len(glossary())} |",
        f"| Rutas por situación o rol | {len(load_json('tools/rutas.json'))} |",
        f"| Obras registradas como fuente | {len(works(sources))} |", ""])
    full = ["# Currículo completo", "", f"{len(rows)} clases en orden de estudio.", "",
            "![El programa en 8 etapas](docs/img/programa.svg)", ""]
    for stage, blocks in STAGES:
        full += [f"## Etapa {stage}", ""]
        for block in blocks:
            full += [f"### {block} — {names[block]}", ""]
            for cid, row in rows.items():
                if cid.split("-")[0] != block:
                    continue
                target = f"01-learning-path/{block}/" + (f"{cid}.md" if cid in written else "README.md")
                full.append(f"- [{cid} · {row['clase']}]({target})")
            full.append("")
    table = "\n".join(["id,bloque,clase"] + [
        ",".join(f'"{v}"' if "," in v else v for v in (r["id"], r["bloque"], r["clase"])) for r in rows.values()])
    out[PATH / "curriculum.csv"] = "\ufeff" + table + "\n"
    out[ROOT / "CURRICULUM.md"] = "\n".join(full)

    catalog = ["# Fuentes", "", f"Registro verificado el {sources['verificado']}. "
               "Los DOI identifican artículos que pueden requerir suscripción. "
               "Las normas se confirman en su texto oficial vigente.", "",
               "**Estado de la verificación:** se comprobaron datos bibliográficos (principalmente en Crossref). "
               "No se leyó el texto completo de todas las obras: lo que cada clase atribuye a una fuente "
               "está pendiente de revisión experta.", "",
               "![De la fuente a la clase](docs/img/fuentes.svg)", "",
               f"{len(works(sources))} obras. Una norma citada por distintos artículos aparece una sola vez; "
               "cada clase indica los artículos que usa.", "",
               "| Obra | Enlace | Claves |", "|---|---|---|"]
    for key, value in sorted(works(sources).items(), key=lambda item: item[1]["titulo"].casefold()):
        ids = " ".join(f"`{k}`" for k in value["claves"])
        catalog.append(f"| {value['titulo']} | [abrir]({value['url']}) | {ids} |")
    out[ROOT / "SOURCES.md"] = "\n".join(catalog + [""])
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    readme = re.sub(r"clases-\d+-", f"clases-{len(developed)}-", readme)
    miles = f"{words:,}".replace(",", ".")
    note = (f"> **{len(rows)} clases · {miles} palabras.** Redactado por completo; "
            "[qué se verificó y qué no](docs/REVISION_PENDIENTE.md).")
    readme = re.sub(r"(\| 📖 términos de glosario \| )[^|]*( \|)", rf"\g<1>{len(glossary())}\g<2>", readme)
    for block in names:
        count = sum(cid.startswith(block + "-") for cid in rows)
        readme = re.sub(rf"(?m)^(\| \[{block}\]\([^)]*\) \|[^|]*\| )[^|]*?( \|)",
                        rf"\g<1>[{count} · C01–C{count:02d}]({'01-learning-path/' + block}/README.md#índice-de-clases)\g<2>", readme)
    # Toda mención del total de clases en la portada sale de la malla.
    for pattern in (r"(\*\*)\d+( clases en \d+ bloques)", r"(malla-)\d+(%20clases)", r"(índice plano con las )\d+( clases)",
                    r"(\| 📚 clases \| )\d+( \|)", r"(malla de )\d+( clases)", r"(\*\*secuencial\*\* de )\d+( clases)"):
        readme = re.sub(pattern, rf"\g<1>{len(rows)}\g<2>", readme)
    readme = re.sub(r"(\| 🧭 rutas por situación y rol \| )\d+( \|)", rf"\g<1>{len(routes)}\g<2>", readme)
    readme = readme.replace("| Bloque | Tema | Desarrolladas | Foco |", "| Bloque | Tema | Clases | Foco |")
    head, rest = readme.split(ROUTE_MARKS[0], 1)
    readme = head + ROUTE_MARKS[0] + chr(10) + route_summary(routes) + chr(10) * 2 + ROUTE_MARKS[1] + rest.split(ROUTE_MARKS[1], 1)[1]
    import atlas
    out.update(atlas.outputs(sources))
    out[ROOT / "README.md"] = re.sub(r"> \*\*(Completo\.|\d+ clases ·)[^\n]*", note, readme)
    add_footers(out)
    return out


# Carpetas cuyas páginas forman una secuencia: reciben anterior y siguiente.
SERIES = ["02-competency-framework", "03-interview-methodologies", "04-professional-cases", "05-question-bank",
          "06-public-sector-chile", "07-private-sector", "08-assessment-laboratory", "09-interview-simulator",
          "10-ai-agents", "11-skills", "12-knowledge-base", "13-evaluation", "14-documents"]
GUIDE_ORDER = ["MANUAL", "antes-de-una-entrevista", "ante-comisiones", "reuniones-remotas",
               "reuniones-ejecutivas", "comidas-profesionales", "accesibilidad-e-inclusion",
               "cuaderno-de-ejercicios"]


def pages_with_footer():
    """Todo Markdown público que no es clase, bloque ni parte del atlas (esos traen su propia barra)."""
    found = set(ROOT.glob("*.md"))
    for folder in (*SERIES, "docs", "sources", "tools", "15-tests"):
        found |= set((ROOT / folder).rglob("*.md"))
    found.add(ROOT / "docs" / "pdf" / "README.md")
    atlas = ROOT / "docs" / "atlas"
    return sorted(p for p in found if not p.is_relative_to(atlas)
                  and not (p.parent == ROOT and p.name in NO_NAV))


def footer(path):
    """Barra de salida de una página: vecinas de su serie, su sección y la portada."""
    def to(target):
        return os.path.relpath(target, path.parent).replace(os.sep, "/")

    previous = following = None
    section = path.parent
    while section != ROOT and (section == path.parent and path.name == "README.md" or not (section / "README.md").exists()):
        section = section.parent
    top = path.relative_to(ROOT).parts[0]
    if path.parent == ROOT / "docs" / "guias" and path.stem in GUIDE_ORDER:
        order = [path.parent / f"{n}.md" for n in GUIDE_ORDER]
    elif path.parent == ROOT / "docs" / "revision" and path.name != "README.md":
        order = sorted(p for p in path.parent.glob("B*.md"))
    elif top in ("10-ai-agents", "11-skills") and path.name != "README.md":
        order = sorted(p for p in (ROOT / top).rglob("*.md") if p.name != "README.md")
    elif top in SERIES and path == ROOT / top / "README.md":
        order = [ROOT / f / "README.md" for f in SERIES if (ROOT / f / "README.md").exists()]
    else:
        order = []
    if path in order:
        at = order.index(path)
        previous = order[at - 1] if at else None
        following = order[at + 1] if at + 1 < len(order) else None

    def label(page):
        """El título de la página; los de las habilidades salen de su carpeta."""
        found = re.search(r"(?m)^# (.+)$", page.read_text(encoding="utf-8-sig"))
        if page.name == "SKILL.md" or not found:
            return page.parent.name if page.name in ("README.md", "SKILL.md") else page.stem
        return found.group(1).strip().replace("[", "").replace("]", "")

    nav = [f"[← {label(previous)}]({to(previous)})"] if previous else []
    if section != ROOT:
        nav.append(f"[📂 {label(section / 'README.md')}]({to(section / 'README.md')})")
    shortcuts = [("🗺️ Malla", PATH / "README.md"), ("🧭 Rutas", ROOT / "docs" / "RUTAS.md"),
                 ("📖 Glosario", ROOT / "docs" / "GLOSARIO.md")]
    if top in ("08-assessment-laboratory", "09-interview-simulator") or path.parent == ROOT / "docs" / "guias":
        shortcuts.append(("📐 Atlas", ROOT / "docs" / "atlas" / "README.md"))
    nav += [f"[{name}]({to(page)})" for name, page in shortcuts if page != path]
    nav.append(f"[🏠 Portada]({to(ROOT / 'README.md')})")
    if following:
        nav.append(f"[{label(following)} →]({to(following)})")
    return " · ".join(nav)


def add_footers(out):
    """Agrega o renueva el pie de navegación, reemplazando barras escritas a mano."""
    for path in pages_with_footer():
        body = out.get(path) or path.read_text(encoding="utf-8")
        body = body.split(FOOT_NAV)[0].rstrip()
        # Una barra final anterior (línea de enlaces tras un separador) queda sustituida por la nueva.
        body = re.sub(r"\n+---\n+(?:\[[^\n]*\]\([^\n)]*\)(?: · )?)+$", "", body)
        out[path] = f"{body}\n\n{FOOT_NAV}\n---\n\n{footer(path)}\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="falla si hay archivos desactualizados")
    check = parser.parse_args().check
    stale = []
    for path, content in outputs().items():
        if path.exists() and path.read_text(encoding="utf-8") == content:
            continue
        stale.append(path.relative_to(ROOT).as_posix())
        if not check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")
    print(f"{'Desactualizados' if check else 'Escritos'}: {len(stale)}")
    if check and stale:
        sys.exit("\n".join(stale))


if __name__ == "__main__":
    main()
