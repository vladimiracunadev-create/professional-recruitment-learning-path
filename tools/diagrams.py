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


SPECS = {
 "B01-C01": ("El proceso es un embudo de decisiones", funnel, [
    ("Postulaciones", "¿Quién se enteró y decidió postular?"), ("Preselección", "¿Cumple lo esencial?"),
    ("Evaluaciones", "¿Qué puede demostrar?"), ("Finalistas", "¿Qué evidencia compara?"), ("Oferta", "¿Hay acuerdo en condiciones?")]),
 "B01-C03": ("Importancia y frecuencia de las tareas", matrix, [
    ("Rara y grave", "No descartar: evaluar o entrenar con respaldo"), ("Frecuente y grave", "Núcleo del cargo: evaluar siempre"),
    ("Rara y leve", "Se aprende en el puesto"), ("Frecuente y leve", "Verificar de forma simple")], ("Frecuencia", "Consecuencia del error")),
 "B01-C04": ("De la tarea a la evidencia", flow, [
    ("Tarea", "Diagnosticar fallas de pago"), ("Competencia", "Resolución de problemas"),
    ("Indicador", "Aísla la causa antes de cambiar el sistema"), ("Evidencia", "Ejercicio práctico y caso propio")]),
 "B01-C05": ("Clasificar un requisito", matrix, [
    ("Legal", "Una norma lo exige: excluyente"), ("Funcional", "Necesario desde el día 1 y no se aprende a tiempo"),
    ("Entrenable", "Necesario, pero se aprende en plazo razonable"), ("Deseable", "Suma; su ausencia no impide el trabajo")]),
 "B01-C06": ("El canal decide quién se entera", flow, [
    ("Canal", "Portal, referido, comunidad o contacto"), ("Alcance", "Quién ve la vacante"),
    ("Información", "Qué sabe antes de postular"), ("Postulación", "Quién decide avanzar"), ("Medición", "Entrevistas por hora invertida")]),
 "B01-C07": ("Preselección con regla previa", funnel, [
    ("Todas las postulaciones", "Criterios escritos antes de leer"), ("Excluyentes", "Sí o no, con motivo registrado"),
    ("Puntaje ponderado", "Misma pauta para todos"), ("Revisión de rechazos", "Muestra revisada por otra persona")]),
 "B01-C08": ("Presente, prueba y puente", flow, [
    ("Presente", "Qué hago hoy, en una frase"), ("Prueba", "Un logro verificable y pertinente"),
    ("Puente", "Por qué este cargo"), ("Pregunta", "Qué necesito saber del puesto")]),
 "B01-C09": ("Validez estimada según Sackett y colegas (2022)", bars, [
    ("Entrevista estructurada", 0.42), ("Muestra de trabajo", 0.33), ("Capacidad cognitiva", 0.31), ("Entrevista no estructurada", 0.19)],
    "Correlaciones metaanalíticas con desempeño; no son porcentajes de acierto."),
 "B01-C10": ("Decidir en cuatro pasos", flow, [
    ("Puntuar", "Cada evaluador por separado"), ("Sumar", "Regla y pesos fijados antes"),
    ("Deliberar", "Desacuerdos con evidencia"), ("Registrar", "Decisión que se puede reconstruir")]),
 "B01-C11": ("El seguimiento como ciclo de aprendizaje", cycle, [
    ("Conversación", "Preguntar el plazo"), ("Seguimiento", "Agradecer y consultar a tiempo"),
    ("Resultado", "Responder y pedir un dato concreto"), ("Ajuste", "Anotar y practicar")]),
 "B01-C13": ("Fiabilidad y validez", matrix, [
    ("Fiable, no válida", "Repite el mismo resultado, pero no mide lo que se necesita"), ("Fiable y con respaldo", "Consistente y ligada al uso previsto"),
    ("Ni fiable ni válida", "No sirve para decidir"), ("Válida sin fiabilidad", "No se sostiene: el ruido impide respaldar el uso")], ("Respaldo de validez", "Consistencia")),
 "B01-C14": ("Tres preguntas en cada etapa", flow, [
    ("¿Mide el trabajo?", "Criterio ligado a una tarea"), ("¿A quién excluye?", "Barreras, proxies y tasas por etapa"),
    ("¿Qué dato guarda?", "Finalidad, acceso y plazo de borrado"), ("¿Cómo se corrige?", "Ajuste, responsable y revisión")]),
 "B01-C15": ("Plan de incorporación", stairs, [
    ("Oferta", "Revisar por escrito y negociar"), ("30 días", "Aprender y acordar expectativas"),
    ("60 días", "Contribuir con apoyo mínimo"), ("90 días", "Responder por un resultado")]),
}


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
