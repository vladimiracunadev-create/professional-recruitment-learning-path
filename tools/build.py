"""Genera índices, fuentes y navegación a partir de la malla y el registro de fuentes.

Fuentes de verdad: tools/expansion.json, sources/bibliography.json y las clases escritas.
Uso: uv run python tools/build.py [--check]
"""
import argparse
import csv
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "01-learning-path"
MARK = "<!-- generado: fuentes y navegación -->"
STAGES = [
    ("1 · Comprender el sistema", ["B01", "B02", "B03"]),
    ("2 · Conocerse y ordenar evidencia", ["B04", "B05", "B06", "B07"]),
    ("3 · Responder y comunicar", ["B08", "B09", "B10", "B11", "B12"]),
    ("4 · Demostrar en evaluaciones", ["B13", "B14", "B15", "B16"]),
    ("5 · Contextos y derechos", ["B17", "B18", "B19"]),
    ("6 · Decidir, ingresar y evolucionar", ["B20", "B21", "B22", "B23", "B24", "B25", "B26"]),
]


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


def curriculum():
    """Malla base (CSV) más la ampliación declarada en expansion.json."""
    text = (PATH / "curriculum.csv").read_text(encoding="utf-8-sig")
    rows = {r["id"]: r for r in csv.DictReader(io.StringIO(text))}
    extra = load_json("tools/expansion.json")
    for block, data in extra.items():
        for number, item in enumerate(data["clases"], data["desde"]):
            cid = f"{block}-C{number:02d}"
            rows[cid] = {"id": cid, "bloque": data["titulo"], "clase": item[0]}
    return dict(sorted(rows.items())), extra


def title_of(path):
    return path.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()


def render_class(path, previous, following, sources):
    body = path.read_text(encoding="utf-8").split(MARK)[0].rstrip()
    keys = [k.strip() for k in re.search(r"<!-- fuentes: (.+?) -->", body).group(1).split(",")]
    image = f"img/{path.stem}.svg"
    if (path.parent / image).exists() and image not in body:
        figure = f"![Diagrama de {title_of(path)}]({image})"
        body = body.replace("## Modelo mental" + chr(10), chr(10).join(["## Modelo mental", figure, "", ""]), 1)
    lines = [body, "", MARK, "## Fuentes",
             f"Registro verificado el {sources['verificado']}. Lee la fuente antes de citar una cifra.", ""]
    lines += [f"- {sources['fuentes'][k]['cita']} <{sources['fuentes'][k]['url']}>" for k in keys]
    nav = [f"[← Anterior]({previous.name})" if previous else "Inicio del bloque",
           "[Índice](README.md)",
           f"[Siguiente →]({following.name})" if following else "Fin del bloque"]
    return "\n".join(lines + ["", "---", "", " · ".join(nav), ""])


def outputs():
    """Devuelve {ruta: contenido} de todo lo generado."""
    rows, extra = curriculum()
    sources = bibliography()
    out = {}
    developed = sorted(PATH.glob("B*/B*-C*.md"))
    for block_dir in sorted({p.parent for p in developed}):
        files = sorted(block_dir.glob("B*-C*.md"))
        for i, f in enumerate(files):
            out[f] = render_class(f, files[i - 1] if i else None,
                                  files[i + 1] if i + 1 < len(files) else None, sources)
        name = rows[files[0].stem]["bloque"]
        index = [f"# {block_dir.name} — {name}", "",
                 f"**Estado: desarrollado** · {len(files)} clases, de lo básico a lo avanzado.", "",
                 "| Clase | Tema |", "|---|---|"]
        index += [f"| [{f.stem}]({f.name}) | {title_of(f).split('— ', 1)[1]} |" for f in files]
        out[block_dir / "README.md"] = "\n".join(index + ["", "[← Malla](../README.md)", ""])

    for block, data in extra.items():
        if data["desde"] != 1 or (PATH / block / f"{block}-C01.md").exists():
            continue
        lines = [f"# {block} — {data['titulo']}", "",
                 "**Estado: en construcción.** Objetivos definidos; las clases aún no están desarrolladas.", ""]
        for number, (name, goal) in enumerate(data["clases"], 1):
            lines += [f"## {block}-C{number:02d} — {name}", f"**Objetivo:** {goal}", ""]
        out[PATH / block / "README.md"] = "\n".join(lines + ["[← Malla](../README.md)", ""])

    names = {cid.split("-")[0]: r["bloque"] for cid, r in rows.items()}
    done = {p.parent.name for p in developed}
    index = ["# Malla curricular", "",
             f"{len(names)} bloques · {len(rows)} clases ordenadas en {len(STAGES)} etapas. "
             "El número del bloque es su identificador; la etapa indica el orden recomendado.", ""]
    for stage, blocks in STAGES:
        index += [f"## Etapa {stage}", "", "| Bloque | Tema | Estado |", "|---|---|---|"]
        index += [f"| [{b}]({b}/README.md) | {names[b]} | {'✅ desarrollado' if b in done else '🚧 itinerario'} |"
                  for b in blocks]
        index.append("")
    out[PATH / "README.md"] = "\n".join(index)

    words = sum(len(out[p].split()) for p in developed)
    out[ROOT / "STATUS.md"] = "\n".join([
        "# Estado verificable", "", "Generado por `tools/build.py`. No editar a mano.", "",
        "| Indicador | Valor |", "|---|---|",
        f"| Bloques en la malla | {len(names)} |",
        f"| Clases en la malla | {len(rows)} |",
        f"| Clases desarrolladas | {len(developed)} |",
        f"| Clases pendientes | {len(rows) - len(developed)} |",
        f"| Palabras en clases desarrolladas | {words} |",
        f"| Fuentes registradas | {len(sources['fuentes'])} |", ""])
    full = ["# Currículo completo", "", f"{len(rows)} clases. ✅ desarrollada · 🚧 itinerario.", ""]
    written = {p.stem: p for p in developed}
    for stage, blocks in STAGES:
        full += [f"## Etapa {stage}", ""]
        for block in blocks:
            full += [f"### {block} — {names[block]}", ""]
            for cid, row in rows.items():
                if cid.split("-")[0] != block:
                    continue
                target = f"01-learning-path/{block}/" + (f"{cid}.md" if cid in written else "README.md")
                full.append(f"- {'✅' if cid in written else '🚧'} [{cid} · {row['clase']}]({target})")
            full.append("")
    out[ROOT / "CURRICULUM.md"] = "\n".join(full)

    catalog = ["# Fuentes", "", f"Registro verificado el {sources['verificado']}. "
               "Los DOI identifican artículos que pueden requerir suscripción. "
               "Las normas se confirman en su texto oficial vigente.", "",
               "**Estado de la verificación:** se comprobaron datos bibliográficos (principalmente en Crossref). "
               "No se leyó el texto completo de todas las obras: lo que cada clase atribuye a una fuente "
               "está pendiente de revisión experta.", "",
               "| Id | Referencia | Enlace |", "|---|---|---|"]
    catalog += [f"| `{k}` | {v['cita']} | [abrir]({v['url']}) |" for k, v in sorted(sources["fuentes"].items())]
    out[ROOT / "SOURCES.md"] = "\n".join(catalog + [""])
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    readme = re.sub(r"desarrolladas-\d+-", f"desarrolladas-{len(developed)}-", readme)
    blocks = ", ".join(sorted(done))
    miles = f"{words:,}".replace(",", ".")
    note = (f"> **En construcción.** Desarrollados: {blocks} ({len(developed)} clases, {miles} palabras). "
            "El resto es itinerario: tema y objetivo, sin desarrollo todavía.")
    if len(developed) == len(rows):
        note = (f"> **Completo.** {len(developed)} clases desarrolladas, {miles} palabras. "
                "Falta la [revisión experta](docs/REVISION_PENDIENTE.md).")
    out[ROOT / "README.md"] = re.sub(r"> \*\*(En construcción|Completo)\.\*\*.*", note, readme)
    return out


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
