"""Genera un diagrama SVG por clase desarrollada (solo stdlib).

Cada especificación elige la forma que corresponde a la idea: flujo, embudo, matriz,
escalera, barras o ciclo. Uso: uv run python tools/diagrams.py
"""
import json
import textwrap
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "01-learning-path" / "B01" / "img"
W = 880
COLORS = ["#6e40c9", "#1f6feb", "#1a7f5a", "#b35900", "#b4235a", "#4d5b9e"]


def text(x, y, content, size=15, color="#1f2328", width=22, bold=False):
    """Texto centrado en (x, y), partido en líneas."""
    lines = textwrap.wrap(content, width) or [""]
    start = y - (len(lines) - 1) * size * 0.62
    weight = "700" if bold else "400"
    return "".join(
        f'<text x="{x}" y="{start + i * size * 1.25:.1f}" text-anchor="middle" dominant-baseline="middle" '
        f'font-size="{size}" font-weight="{weight}" fill="{color}">{escape(line)}</text>'
        for i, line in enumerate(lines))


def box(x, y, w, h, fill, stroke=None):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke or fill}" stroke-width="2"/>'


def arrow(x1, y1, x2, y2):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#57606a" stroke-width="2.5" marker-end="url(#a)"/>'


def flow(items):
    """Pasos en fila: (título, detalle)."""
    gap, n = 28, len(items)
    w = (W - 40 - gap * (n - 1)) / n
    out = []
    for i, (title, detail) in enumerate(items):
        x = 20 + i * (w + gap)
        out.append(box(x, 90, w, 74, COLORS[i % 6]))
        out.append(text(x + w / 2, 127, title, 15, "#fff", int(w / 9), True))
        out.append(text(x + w / 2, 215, detail, 13, "#1f2328", int(w / 7.2)))
        if i < n - 1:
            out.append(arrow(x + w + 3, 127, x + w + gap - 5, 127))
    return "".join(out), 300


def funnel(items):
    """Franjas decrecientes: (título, detalle)."""
    out = []
    for i, (title, detail) in enumerate(items):
        w = 520 - i * (360 / len(items))
        y = 70 + i * 62
        out.append(box(40 + (520 - w) / 2, y, w, 52, COLORS[i % 6]))
        out.append(text(300, y + 26, title, 15, "#fff", int(w / 9), True))
        out.append(text(720, y + 26, detail, 13, width=36))
    return "".join(out), 90 + len(items) * 62


def matrix(items, axes=None):
    """Cuadrícula 2×2: (título, detalle) ×4; axes = (horizontal, vertical)."""
    out = []
    for i, (title, detail) in enumerate(items):
        x, y = 60 + (i % 2) * 400, 70 + (i // 2) * 130
        out.append(box(x, y, 380, 112, "#f6f8fa", COLORS[i]))
        out.append(text(x + 190, y + 32, title, 16, COLORS[i], 36, True))
        out.append(text(x + 190, y + 76, detail, 13, width=46))
    if axes:
        out.append(text(450, 342, axes[0] + " →", 13, "#57606a", 90))
        out.append(f'<g transform="rotate(-90 30 190)">{text(30, 190, axes[1] + " →", 13, "#57606a", 60)}</g>')
    return "".join(out), 365 if axes else 345


def stairs(items):
    """Niveles que ascienden: (título, detalle)."""
    n = len(items)
    w = (W - 40) / n
    out = []
    for i, (title, detail) in enumerate(items):
        h = 130 + i * 38
        x, y = 20 + i * w, 70 + (n - 1 - i) * 38
        out.append(box(x + 4, y, w - 8, h, COLORS[i % 6]))
        out.append(text(x + w / 2, y + 30, title, 15, "#fff", int(w / 9.5), True))
        out.append(text(x + w / 2, y + 88, detail, 13, "#fff", int(w / 8)))
    return "".join(out), 220 + (n - 1) * 38


def bars(items, note):
    """Barras horizontales comparativas: (rótulo, valor entre 0 y 1)."""
    out = []
    for i, (label, value) in enumerate(items):
        y = 70 + i * 54
        out.append(text(150, y + 18, label, 14, width=30))
        out.append(box(290, y, value * 1000, 36, COLORS[i % 6]))
        out.append(text(320 + value * 1000, y + 18, f"{value:.2f}".replace("0.", "."), 15, bold=True))
    bottom = 80 + len(items) * 54
    out.append(text(440, bottom + 12, note, 12, "#57606a", 110))
    return "".join(out), bottom + 40


def cycle(items):
    """Ciclo de cuatro momentos: (título, detalle)."""
    places = [(250, 70), (500, 190), (250, 310), (0, 190)]
    out = [arrow(520, 120, 600, 182), arrow(600, 282, 522, 345), arrow(358, 345, 280, 282), arrow(280, 182, 358, 120)]
    for i, ((x, y), (title, detail)) in enumerate(zip(places, items)):
        out.append(box(x + 70, y, 240, 86, "#f6f8fa", COLORS[i]))
        out.append(text(x + 190, y + 24, title, 15, COLORS[i], 26, True))
        out.append(text(x + 190, y + 58, detail, 12, width=34))
    return "".join(out), 420


# B01-B17 usan SVG hechos a mano; las especificaciones restantes viven en tools/specs.
SPECS = {}


def render(title, shape, *args):
    body, height = shape(*args)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height}" role="img" '
            f'font-family="system-ui,Segoe UI,sans-serif"><title>{escape(title)}</title>'
            '<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
            '<path d="M0 0L10 5L0 10z" fill="#57606a"/></marker></defs>'
            f'<rect width="{W}" height="{height}" rx="14" fill="#fff" stroke="#d0d7de"/>'
            f'{text(W / 2, 34, title, 20, width=70, bold=True)}{body}</svg>\n')


SHAPES = {"flow": flow, "funnel": funnel, "matrix": matrix, "stairs": stairs, "cycle": cycle}


def from_files():
    """Lee tools/specs/<clase>.json: {"titulo", "forma", "items": [[título, detalle], ...], "ejes"?}."""
    for path in sorted((Path(__file__).parent / "specs").glob("*.json")):
        spec = json.loads(path.read_text(encoding="utf-8"))
        shape, items = spec["forma"], [tuple(i) for i in spec["items"]]
        limits = {"flow": (3, 5), "funnel": (3, 5), "matrix": (4, 4), "stairs": (3, 5), "cycle": (4, 4)}
        low, high = limits[shape]
        if not low <= len(items) <= high:
            raise ValueError(f"{path.name}: {shape} admite de {low} a {high} elementos")
        args = (items, tuple(spec["ejes"])) if shape == "matrix" and spec.get("ejes") else (items,)
        out = path.stem.split("-")[0]
        yield path.stem, out, render(spec["titulo"], SHAPES[shape], *args)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for cid, block, svg in from_files():
        folder = OUT.parents[1] / block / "img"
        folder.mkdir(parents=True, exist_ok=True)
        (folder / f"{cid}.svg").write_text(svg, encoding="utf-8", newline=chr(10))
    for cid, (title, shape, *args) in SPECS.items():
        (OUT / f"{cid}.svg").write_text(render(title, shape, *args), encoding="utf-8", newline="\n")
    print(f"{len(SPECS)} diagramas")


if __name__ == "__main__":
    main()
