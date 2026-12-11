"""Verifica estructura, profundidad mínima, fuentes, enlaces relativos y datos sensibles."""
import re
import sys
from pathlib import Path

from build import GUIDE, MARK, ROOT, bibliography, glossary, strip_nav, works

SECTIONS = ["Propósito", "Resultados de aprendizaje", "Antes de empezar", "Conceptos centrales",
            "Modelo mental", "Desarrollo", "Ejemplo trabajado", "Práctica y entregable",
            "Errores frecuentes", "Comprueba", "Profundización", "Caso de decisión", "Límites", "Fuentes"]
MIN_WORDS = 3000


def check_class(path, sources):
    text = path.read_text(encoding="utf-8")
    errors = [f"falta sección '{s}'" for s in SECTIONS if f"\n## {s}" not in text]
    words = len(strip_nav(text.split(MARK)[0]).split())
    if words < MIN_WORDS:
        errors.append(f"{words} palabras (mínimo {MIN_WORDS})")
    found = re.search(r"<!-- fuentes: (.+?) -->", text)
    keys = [k.strip() for k in found.group(1).split(",")] if found else []
    if f"](img/{path.stem}.svg)" not in text:
        errors.append("falta diagrama SVG")
    if len(keys) < 3:
        errors.append("menos de 3 fuentes")
    errors += [f"fuente no registrada: {k}" for k in keys if k not in sources]
    return errors


def check_guide(folder, sources, terms):
    """Cada bloque explica sus clases, con diagrama, fuentes y glosario."""
    text = (folder / "README.md").read_text(encoding="utf-8")
    guide = text.split(GUIDE[0], 1)[-1].split(GUIDE[1], 1)[0]
    errors = [f"guía sin explicar {p.stem}" for p in sorted(folder.glob("B*-C*.md")) if f"### [{p.stem}" not in guide]
    if "](img/mapa.svg)" not in guide:
        errors.append("guía sin mapa SVG")
    found = re.search(r"<!-- fuentes: (.+?) -->", guide)
    keys = [k.strip() for k in found.group(1).split(",")] if found else []
    if len(keys) < 4:
        errors.append("guía con menos de 4 fuentes")
    errors += [f"fuente no registrada: {k}" for k in keys if k not in sources]
    errors += [f"glosario apunta a clase inexistente: {c}" for term in terms for c in term["clases"]
               if c.startswith(folder.name + "-") and not (folder / f"{c}.md").exists()]
    return errors


def broken_links(path):
    for target in re.findall(r"\]\((?!https?:|#|mailto:)([^)#]+)", path.read_text(encoding="utf-8")):
        if not (path.parent / target).exists():
            yield f"enlace roto: {target}"


def main():
    sources = bibliography()["fuentes"]
    problems = []
    classes = sorted((ROOT / "01-learning-path").glob("B*/B*-C*.md"))
    for path in classes:
        problems += [f"{path.name}: {e}" for e in check_class(path, sources)]
    # Una obra, una clave. Las normas y códigos admiten varias: cada una cita artículos distintos.
    for work in works(bibliography()).values():
        url = work["url"].lower()
        if len(work["claves"]) > 1 and "bcn.cl" not in url and "articles-95516" not in url:
            problems.append(f"fuente duplicada: {', '.join(work['claves'])}")
    terms = list(glossary().values())
    for folder in sorted((ROOT / "01-learning-path").glob("B*")):
        problems += [f"{folder.name}/README.md: {e}" for e in check_guide(folder, sources, terms)]
    for path in ROOT.rglob("*.md"):
        if {".venv", "private", "site", ".claude"} & set(path.relative_to(ROOT).parts):
            continue
        rel = path.relative_to(ROOT).as_posix()
        problems += [f"{rel}: {e}" for e in broken_links(path)]
        if re.search(r"[\w.+-]+@[\w-]+\.\w{2,}|\b\d{1,2}\.\d{3}\.\d{3}-[\dkK]\b", path.read_text(encoding="utf-8")):
            problems.append(f"{rel}: posible correo o RUT")
    print(f"{len(classes)} clases revisadas · {len(problems)} problemas")
    if problems:
        sys.exit("\n".join(problems))


if __name__ == "__main__":
    main()
