"""Genera índices, fuentes y navegación a partir de la malla y el registro de fuentes.

Fuentes de verdad: tools/malla.json, sources/bibliography.json y las clases escritas.
Uso: uv run python tools/build.py [--check]
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "01-learning-path"
MARK = "<!-- generado: fuentes y navegación -->"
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
    rows, names = curriculum()
    sources = bibliography()
    out = {}
    developed = sorted(PATH.glob("B*/B*-C*.md"))
    for block_dir in sorted({p.parent for p in developed}):
        files = sorted(block_dir.glob("B*-C*.md"))
        for i, f in enumerate(files):
            out[f] = render_class(f, files[i - 1] if i else None,
                                  files[i + 1] if i + 1 < len(files) else None, sources)
    written = {p.stem: p for p in developed}
    done, partial = set(), set()
    for block, name in names.items():
        ids = [cid for cid in rows if cid.startswith(block + "-")]
        count = sum(cid in written for cid in ids)
        if count == len(ids):
            done.add(block)
            state = f"**Estado: desarrollado** · {count} clases, de lo básico a lo avanzado."
        else:
            if count:
                partial.add(block)
            state = (f"**Estado: en construcción** · {count} de {len(ids)} clases desarrolladas. "
                     "Las marcadas 🚧 tienen tema y objetivo, sin desarrollo todavía.")
        index = [f"# {block} — {name}", "", state, "", "| Clase | Tema | Estado |", "|---|---|---|"]
        for cid in ids:
            if cid in written:
                index.append(f"| [{cid}]({cid}.md) | {title_of(written[cid]).split('— ', 1)[1]} | ✅ |")
            else:
                index.append(f"| {cid} | {rows[cid]['clase']}. {rows[cid]['aporte'].rstrip('.')}. | 🚧 |")
        out[PATH / block / "README.md"] = "\n".join(index + ["", "[← Malla](../README.md)", ""])

    index = ["# Malla curricular", "",
             f"{len(names)} bloques · {len(rows)} clases ordenadas en {len(STAGES)} etapas. "
             "El número del bloque es su identificador; la etapa indica el orden recomendado.", ""]
    for stage, blocks in STAGES:
        index += [f"## Etapa {stage}", "", "| Bloque | Tema | Estado |", "|---|---|---|"]
        index += [f"| [{b}]({b}/README.md) | {names[b]} | {'✅ desarrollado' if b in done else '🟡 parcial' if b in partial else '🚧 itinerario'} |"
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
               "| Id | Referencia | Enlace |", "|---|---|---|"]
    catalog += [f"| `{k}` | {v['cita']} | [abrir]({v['url']}) |" for k, v in sorted(sources["fuentes"].items())]
    out[ROOT / "SOURCES.md"] = "\n".join(catalog + [""])
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    readme = re.sub(r"desarrolladas-\d+-", f"desarrolladas-{len(developed)}-", readme)
    miles = f"{words:,}".replace(",", ".")
    note = (f"> **En construcción.** {len(developed)} de {len(rows)} clases desarrolladas ({miles} palabras); "
            f"{len(done)} de {len(names)} bloques completos. "
            "Las demás tienen tema y objetivo, sin desarrollo todavía.")
    if len(developed) == len(rows):
        note = (f"> **Completo.** {len(developed)} clases desarrolladas, {miles} palabras. "
                "Falta la [revisión experta](docs/REVISION_PENDIENTE.md).")
    readme = re.sub(r"\d+ ya desarrolladas", f"{len(developed)} ya desarrolladas", readme)
    readme = re.sub(r"\d+ de \d+ desarrolladas;", f"{len(developed)} de {len(rows)} desarrolladas;", readme)
    for block in names:
        ids = [cid for cid in rows if cid.startswith(block + "-")]
        count = sum(cid in written for cid in ids)
        readme = re.sub(rf"(?m)^(\| \[{block}\]\([^)]*\) \|[^|]*\| )\d+ de \d+( \|)",
                        rf"\g<1>{count} de {len(ids)}\g<2>", readme)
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
