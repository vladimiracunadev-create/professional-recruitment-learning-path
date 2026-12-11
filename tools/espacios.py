"""Motor de diagramas de espacios: definición JSON -> distribución -> validación -> SVG.

Es determinista (misma entrada, mismo SVG) y no usa dependencias externas.
Los dibujos son esquemas pedagógicos: no certifican arquitectura, evacuación ni cumplimiento normativo.

Uso: uv run python tools/espacios.py ruta/escenario.json [carpeta_salida]
El navegador usa la versión equivalente de 09-interview-simulator/web/motor.js (hay una prueba de paridad).
"""
import json
import math
import re
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "09-interview-simulator" / "esquema-escenario.json"

SEAT = 0.25          # radio de una silla, en metros
GAP = 0.75           # separación de reparto entre sillas contiguas
MIN_SEATS_GAP = 0.5  # distancia mínima entre centros de dos sillas
WHEEL = 0.7          # distancia mínima alrededor de un lugar para silla de ruedas

# rol: (símbolo, nombre, color). El símbolo repite la información del color.
ROLES = {
    "postulante": ("P", "Postulante", "#2563eb"),
    "evaluador": ("E", "Evaluador", "#7c3aed"),
    "presidencia": ("PC", "Preside", "#6d28d9"),
    "secretaria": ("S", "Secretaría / actas", "#a855f7"),
    "moderador": ("M", "Moderación", "#d97706"),
    "observador": ("O", "Observador", "#64748b"),
    "anfitrion": ("H", "Anfitrión", "#0d9488"),
    "acompanante": ("A", "Acompañante", "#db2777"),
    "interprete": ("I", "Intérprete", "#ea580c"),
    "colaborador": ("C", "Colega / equipo", "#0f766e"),
    "jefatura": ("J", "Jefatura", "#4338ca"),
    "autoridad": ("AU", "Autoridad", "#9f1239"),
    "cliente": ("CL", "Contraparte / cliente", "#b45309"),
    "asistente": ("R", "Recepción / apoyo", "#047857"),
    "participante": ("N", "Participante", "#475569"),
}

DISPOSICIONES = [
    "escritorio", "rectangular", "cuadrada", "redonda", "ovalada", "directorio", "u", "t", "l", "e",
    "herradura", "separadas", "enfrentadas", "angular", "contiguas", "circulo", "semicirculo", "auditorio",
    "aula", "recepcion", "cafeteria", "feria", "coworking", "videosala", "hibrida", "virtual", "libre",
]
SIDES = ["arriba", "abajo", "izquierda", "derecha"]
ELEMENTS = {"pantalla": "Pantalla", "pizarra": "Pizarra", "camara": "Cámara", "proyector": "Proyector",
            "mostrador": "Mostrador", "agua": "Agua / café", "percha": "Percha"}


def r(value):
    """Redondeo estable (igual en Python y en el navegador)."""
    return math.floor(value * 1000 + 0.5) / 1000 + 0.0


def seat(x, y, tx, ty):
    """Silla en (x, y) mirando hacia (tx, ty)."""
    return {"x": x, "y": y, "a": math.atan2(ty - y, tx - x)}


def rect(x, y, w, h, group=0):
    return {"forma": "rect", "x": x, "y": y, "w": w, "h": h, "g": group}


def ellipse(cx, cy, rx, ry, group=0):
    return {"forma": "elipse", "cx": cx, "cy": cy, "rx": rx, "ry": ry, "g": group}


def line_seats(n, x1, y1, x2, y2, dx, dy):
    """n sillas repartidas sobre un segmento; miran en la dirección (dx, dy)."""
    out = []
    for i in range(n):
        t = (i + 0.5) / n
        x, y = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
        out.append(seat(x, y, x + dx, y + dy))
    return out


def split(n, parts):
    """Reparte n en partes lo más iguales posible, cargando las primeras."""
    return [n // parts + (1 if i < n % parts else 0) for i in range(parts)]


def around_ellipse(n, cx, cy, rx, ry, start=math.pi / 2):
    """n sillas a igual longitud de arco alrededor de una elipse."""
    steps = 720
    points, total = [], 0.0
    previous = (cx + rx * math.cos(start), cy + ry * math.sin(start))
    for i in range(steps + 1):
        a = start + 2 * math.pi * i / steps
        p = (cx + rx * math.cos(a), cy + ry * math.sin(a))
        total += math.hypot(p[0] - previous[0], p[1] - previous[1])
        points.append((total, p))
        previous = p
    out, j = [], 0
    for i in range(n):
        goal = total * i / n
        while points[j][0] < goal - 1e-9:  # tolerancia: igual resultado en el navegador
            j += 1
        x, y = points[j][1]
        out.append(seat(x, y, cx, cy))
    return out


def layout(space):
    """Devuelve {'mesas': [...], 'sillas': [...]} en metros, con el origen en la esquina superior izquierda."""
    kind = space["disposicion"]
    n = space["asientos"]
    tables = space.get("mesas") or 0
    w, h = space["ancho"], space["largo"]
    cx, cy = w / 2, h / 2
    side = SEAT + 0.12  # distancia del borde de la mesa al centro de la silla
    mesas, sillas = [], []

    if kind in ("rectangular", "directorio", "videosala", "hibrida"):
        screen = kind in ("videosala", "hibrida")
        ends = 0 if screen else (2 if n >= 7 or (kind == "directorio" and n >= 3) else 0)
        if screen and n >= 7:
            ends = 1  # solo la cabecera opuesta a la pantalla
        top, bottom = split(n - ends, 2)
        tw = max(1.4, top * GAP)
        th = 1.2 if kind == "directorio" else 1.0
        x0, y0 = cx - tw / 2, cy - th / 2
        mesas.append(rect(x0, y0, tw, th))
        sillas += line_seats(bottom, x0, y0 + th + side, x0 + tw, y0 + th + side, 0, -1)
        if ends:
            sillas.append(seat(x0 - side, cy, cx, cy))
        sillas += line_seats(top, x0, y0 - side, x0 + tw, y0 - side, 0, 1)
        if ends == 2:
            sillas.append(seat(x0 + tw + side, cy, cx, cy))
    elif kind in ("enfrentadas", "contiguas", "angular"):
        if kind == "contiguas":
            tw = max(1.4, n * GAP)
            mesas.append(rect(cx - tw / 2, cy - 0.4, tw, 0.8))
            sillas += line_seats(n, cx - tw / 2, cy + 0.4 + side, cx + tw / 2, cy + 0.4 + side, 0, -1)
        elif kind == "enfrentadas":
            bottom, top = split(n, 2)
            tw = max(1.2, bottom * GAP)
            mesas.append(rect(cx - tw / 2, cy - 0.45, tw, 0.9))
            sillas += line_seats(bottom, cx - tw / 2, cy + 0.45 + side, cx + tw / 2, cy + 0.45 + side, 0, -1)
            sillas += line_seats(top, cx - tw / 2, cy - 0.45 - side, cx + tw / 2, cy - 0.45 - side, 0, 1)
        else:
            bottom, right = split(n, 2)
            s = max(1.0, bottom * GAP)
            mesas.append(rect(cx - s / 2, cy - s / 2, s, s))
            sillas += line_seats(bottom, cx - s / 2, cy + s / 2 + side, cx + s / 2, cy + s / 2 + side, 0, -1)
            sillas += line_seats(right, cx + s / 2 + side, cy + s / 2, cx + s / 2 + side, cy - s / 2, -1, 0)
    elif kind == "escritorio":
        # Silla 1: titular detrás del escritorio. El resto, frente a él.
        mesas.append(rect(cx - 0.8, cy - 0.4, 1.6, 0.8))
        sillas.append(seat(cx, cy - 0.4 - side, cx, cy))
        front = n - 1
        if front:
            span = max(1.4, front * GAP)
            sillas += line_seats(front, cx - span / 2, cy + 0.4 + side, cx + span / 2, cy + 0.4 + side, 0, -1)
    elif kind == "cuadrada":
        per = split(n, 4)
        s = max(1.0, per[0] * GAP)
        x0, y0 = cx - s / 2, cy - s / 2
        mesas.append(rect(x0, y0, s, s))
        sillas += line_seats(per[0], x0, y0 + s + side, x0 + s, y0 + s + side, 0, -1)
        sillas += line_seats(per[1], x0 - side, y0 + s, x0 - side, y0, 1, 0)
        sillas += line_seats(per[2], x0, y0 - side, x0 + s, y0 - side, 0, 1)
        sillas += line_seats(per[3], x0 + s + side, y0, x0 + s + side, y0 + s, -1, 0)
    elif kind == "redonda":
        radius = max(0.55, n * GAP / (2 * math.pi) - side)
        mesas.append(ellipse(cx, cy, radius, radius))
        sillas += around_ellipse(n, cx, cy, radius + side, radius + side)
    elif kind == "ovalada":
        rx = max(0.9, n * GAP / 5.1 - side)
        ry = max(0.55, rx * 0.6)
        mesas.append(ellipse(cx, cy, rx, ry))
        sillas += around_ellipse(n, cx, cy, rx + side, ry + side)
    elif kind == "u":
        # Base abajo y dos brazos; el frente (arriba) queda libre para exponer.
        base, left, right = split(n, 3)
        bw = max(2.4, base * GAP)
        arm = max(1.6, left * GAP)
        d = 0.7
        x0, y0 = cx - bw / 2, cy - (arm + d) / 2
        mesas += [rect(x0, y0 + arm, bw, d, 1), rect(x0, y0, d, arm, 1), rect(x0 + bw - d, y0, d, arm, 1)]
        sillas += line_seats(left, x0 - side, y0, x0 - side, y0 + arm, 1, 0)
        sillas += line_seats(base, x0, y0 + arm + d + side, x0 + bw, y0 + arm + d + side, 0, -1)
        sillas += line_seats(right, x0 + bw + side, y0 + arm, x0 + bw + side, y0, -1, 0)
    elif kind == "t":
        head = max(1, round(n / 3))
        left, right = split(n - head, 2)
        hw = max(1.8, head * GAP)
        stem = max(1.4, left * GAP)
        d = 0.8
        y0 = cy - (stem + d) / 2
        mesas += [rect(cx - hw / 2, y0, hw, d, 1), rect(cx - d / 2, y0 + d, d, stem, 1)]
        sillas += line_seats(head, cx - hw / 2, y0 - side, cx + hw / 2, y0 - side, 0, 1)
        sillas += line_seats(left, cx - d / 2 - side, y0 + d + 0.15, cx - d / 2 - side, y0 + d + stem + 0.15, 1, 0)
        sillas += line_seats(right, cx + d / 2 + side, y0 + d + stem + 0.15, cx + d / 2 + side, y0 + d + 0.15, -1, 0)
    elif kind == "l":
        a, b = split(n, 2)
        aw = max(1.8, a * GAP)
        bh = max(1.4, b * GAP)
        d = 0.8
        x0, y0 = cx - aw / 2, cy - (bh + d) / 2
        mesas += [rect(x0, y0 + bh, aw, d, 1), rect(x0, y0, d, bh, 1)]
        sillas += line_seats(b, x0 - side, y0, x0 - side, y0 + bh, 1, 0)
        sillas += line_seats(a, x0, y0 + bh + d + side, x0 + aw, y0 + bh + d + side, 0, -1)
    elif kind == "e":
        spine, a1, a2, a3 = split(n, 4)
        arm = max(1.5, max(a1, a2, a3) * GAP)
        d, aisle = 0.6, 1.5
        sh = 3 * d + 2 * aisle
        x0, y0 = cx - (d + arm) / 2, cy - sh / 2
        mesas.append(rect(x0, y0, d, sh, 1))
        for i in range(3):
            mesas.append(rect(x0 + d, y0 + i * (d + aisle), arm, d, 1))
        sillas += line_seats(spine, x0 - side, y0, x0 - side, y0 + sh, 1, 0)
        for i, count in enumerate((a1, a2, a3)):
            top = y0 + i * (d + aisle)
            # El brazo superior se ocupa por abajo; los demás, por arriba.
            if i == 0:
                sillas += line_seats(count, x0 + d + 0.15, top + d + side, x0 + d + arm + 0.15, top + d + side, 0, -1)
            else:
                sillas += line_seats(count, x0 + d + 0.15, top - side, x0 + d + arm + 0.15, top - side, 0, 1)
    elif kind == "herradura":
        radius = max(1.2, n * GAP / (math.radians(260)) - 0.3)
        mesas.append({"forma": "arco", "cx": cx, "cy": cy, "r1": radius - 0.55, "r2": radius,
                      "a1": -50.0, "a2": 230.0, "g": 0})
        for i in range(n):
            ang = math.radians(-40 + 260 * (i + 0.5) / n)
            x, y = cx + (radius + side) * math.cos(ang), cy + (radius + side) * math.sin(ang)
            sillas.append(seat(x, y, cx, cy))
    elif kind in ("separadas", "cafeteria"):
        count = tables or max(2, math.ceil(n / 4))
        cols = math.ceil(math.sqrt(count * w / h))
        cols = min(max(cols, 1), count)
        rows = math.ceil(count / cols)
        per = split(n, count)
        for i in range(count):
            tx = w * (i % cols + 0.5) / cols
            ty = h * (i // cols + 0.5) / rows
            if kind == "cafeteria":
                radius = 0.4
                mesas.append(ellipse(tx, ty, radius, radius, i))
                sillas += around_ellipse(per[i], tx, ty, radius + side, radius + side) if per[i] else []
            else:
                mesas.append(rect(tx - 0.45, ty - 0.45, 0.9, 0.9, i))
                spots = [(tx, ty + 0.45 + side), (tx, ty - 0.45 - side), (tx - 0.45 - side, ty), (tx + 0.45 + side, ty)]
                for k in range(per[i]):
                    x, y = spots[k % 4]
                    sillas.append(seat(x, y, tx, ty))
    elif kind == "coworking":
        count = tables or max(1, math.ceil(n / 4))
        cols = min(max(math.ceil(math.sqrt(count * w / h)), 1), count)
        rows = math.ceil(count / cols)
        per = split(n, count)
        for i in range(count):
            tx = w * (i % cols + 0.5) / cols
            ty = h * (i // cols + 0.5) / rows
            low, high = split(per[i], 2)
            tw = max(1.4, low * GAP)
            mesas.append(rect(tx - tw / 2, ty - 0.45, tw, 0.9, i))
            sillas += line_seats(low, tx - tw / 2, ty + 0.45 + side, tx + tw / 2, ty + 0.45 + side, 0, -1)
            sillas += line_seats(high, tx - tw / 2, ty - 0.45 - side, tx + tw / 2, ty - 0.45 - side, 0, 1)
    elif kind in ("circulo", "libre"):
        radius = max(0.8, n * 0.85 / (2 * math.pi))
        sillas += around_ellipse(n, cx, cy, radius, radius)
    elif kind == "semicirculo":
        radius = max(1.2, n * 0.8 / math.pi)
        yc = cy - radius / 2
        for i in range(n):
            ang = math.pi * (i + 0.5) / n
            sillas.append(seat(cx + radius * math.cos(ang), yc + radius * math.sin(ang), cx, yc))
    elif kind == "auditorio":
        # Silla 1: quien expone, de frente al público. El resto, en filas con pasillo central.
        sillas.append(seat(cx, 0.8, cx, cy))
        rest = n - 1
        per_side = max(1, min(int((w / 2 - 0.9) / 0.72), math.ceil(rest / 2)))
        done, row = 0, 0
        while done < rest:
            y = 2.2 + row * 0.9
            xs = [cx - 0.6 - 0.72 * k for k in range(per_side - 1, -1, -1)] + \
                 [cx + 0.6 + 0.72 * k for k in range(per_side)]
            for x in xs[:rest - done]:
                sillas.append(seat(x, y, x, 0))
            done += min(rest - done, len(xs))
            row += 1
    elif kind == "aula":
        sillas.append(seat(cx, 0.8, cx, cy))
        rest = n - 1
        cols = tables or max(1, min(int(w / 2.1), math.ceil(rest / 2)))
        rows = math.ceil(rest / (cols * 2))
        done = 0
        for row in range(rows):
            for col in range(cols):
                tx = w * (col + 0.5) / cols
                ty = 1.9 + row * 1.35
                mesas.append(rect(tx - 0.75, ty, 1.5, 0.5, len(mesas)))
                for dx in (-0.38, 0.38):
                    if done < rest:
                        sillas.append(seat(tx + dx, ty + 0.5 + side, tx + dx, 0))
                        done += 1
    elif kind == "recepcion":
        # Silla 1: recepción, tras el mostrador. El resto, en espera junto a los muros laterales.
        mesas.append(rect(cx - 1.0, 1.1, 2.0, 0.6))
        sillas.append(seat(cx, 1.1 - side, cx, cy))
        left, right = split(n - 1, 2)
        sillas += line_seats(left, 0.45, 2.1, 0.45, 2.1 + left * GAP, 1, 0)
        sillas += line_seats(right, w - 0.45, 2.1, w - 0.45, 2.1 + right * GAP, -1, 0)
    elif kind == "feria":
        # Puestos junto al muro superior; cada silla es un punto de pie frente a un puesto.
        count = tables or 3
        per = split(n, count)
        for i in range(count):
            tx = w * (i + 0.5) / count
            mesas.append(rect(tx - 0.7, 0.9, 1.4, 0.6, i))
            if per[i]:
                sillas.append(seat(tx, 0.9 - side, tx, h))
            rest = per[i] - 1
            if rest > 0:
                span = min(w / count - 0.1, rest * 0.75)
                sillas += line_seats(rest, tx - span / 2, 2.1, tx + span / 2, 2.1, 0, -1)
    elif kind == "virtual":
        cols = math.ceil(math.sqrt(n))
        rows = math.ceil(n / cols)
        for i in range(n):
            x = w * (i % cols + 0.5) / cols
            y = h * (i // cols + 0.5) / rows
            sillas.append(seat(x, y, x, h))
    else:
        raise ValueError(f"disposición desconocida: {kind}")

    for s in sillas:
        s["x"], s["y"], s["a"] = r(s["x"]), r(s["y"]), r(s["a"])
    for m in mesas:
        for key in ("x", "y", "w", "h", "cx", "cy", "rx", "ry", "r1", "r2"):
            if key in m:
                m[key] = r(m[key])
    return {"mesas": mesas, "sillas": sillas}


def door_zone(space):
    """Cuadrado libre que necesita la puerta, dentro de la sala."""
    door = space.get("puerta")
    if not door:
        return None
    size = door.get("ancho", 0.9)
    w, h = space["ancho"], space["largo"]
    pos, side = door.get("pos", 0.5), door["lado"]
    if side in ("arriba", "abajo"):
        x = min(max(pos * w - size / 2, 0), w - size)
        return (x, 0 if side == "arriba" else h - size, size, size)
    y = min(max(pos * h - size / 2, 0), h - size)
    return (0 if side == "izquierda" else w - size, y, size, size)


def inside_table(table, x, y, margin):
    if table["forma"] == "rect":
        dx = max(table["x"] - x, 0, x - table["x"] - table["w"])
        dy = max(table["y"] - y, 0, y - table["y"] - table["h"])
        return math.hypot(dx, dy) < margin
    if table["forma"] == "elipse":
        return ((x - table["cx"]) / (table["rx"] + margin)) ** 2 + ((y - table["cy"]) / (table["ry"] + margin)) ** 2 < 1
    d = math.hypot(x - table["cx"], y - table["cy"])
    ang = math.degrees(math.atan2(y - table["cy"], x - table["cx"])) % 360
    if ang > table["a2"]:
        ang -= 360
    return table["r1"] - margin < d < table["r2"] + margin and table["a1"] <= ang <= table["a2"]


def box(table):
    if table["forma"] == "rect":
        return table["x"], table["y"], table["x"] + table["w"], table["y"] + table["h"]
    rx = table.get("rx", table.get("r2"))
    ry = table.get("ry", table.get("r2"))
    return table["cx"] - rx, table["cy"] - ry, table["cx"] + rx, table["cy"] + ry


def assignments(scene):
    """{número de silla: rol} y lista de errores de asignación."""
    taken, errors = {}, []
    total = scene["espacio"]["asientos"]
    for person in scene.get("participantes", []):
        if person["rol"] not in ROLES:
            errors.append(f"rol desconocido: {person['rol']}")
        if not person.get("asientos") and not person.get("de_pie"):
            errors.append(f"participante sin posición: {person['rol']}")
        for number in person.get("asientos", []):
            if not 1 <= number <= total:
                errors.append(f"asiento inexistente: {number}")
            elif number in taken:
                errors.append(f"asiento duplicado: {number}")
            taken[number] = person["rol"]
    for key in ("reservados", "silla_de_ruedas"):
        errors += [f"{key}: asiento inexistente: {i}" for i in scene.get(key, []) if not 1 <= i <= total]
    return taken, errors


def check_geometry(scene):
    """Errores de geometría y de referencias. Lista vacía si la configuración es posible."""
    space = scene["espacio"]
    if space["disposicion"] not in DISPOSICIONES:
        return [f"disposición desconocida: {space['disposicion']}"]
    plan = layout(space)
    _, errors = assignments(scene)
    w, h = space["ancho"], space["largo"]
    chairs = plan["sillas"]
    if len(chairs) != space["asientos"]:
        errors.append(f"la disposición genera {len(chairs)} sillas y se pidieron {space['asientos']}")
    virtual = space["disposicion"] == "virtual"
    zone = None if virtual else door_zone(space)
    for i, s in enumerate(chairs, 1):
        if not (SEAT <= s["x"] <= w - SEAT and SEAT <= s["y"] <= h - SEAT):
            errors.append(f"silla {i} fuera de la sala")
        for j in range(i, len(chairs)):
            if math.hypot(s["x"] - chairs[j]["x"], s["y"] - chairs[j]["y"]) < MIN_SEATS_GAP:
                errors.append(f"sillas {i} y {j + 1} superpuestas")
        if any(inside_table(m, s["x"], s["y"], 0.2) for m in plan["mesas"]):
            errors.append(f"silla {i} dentro de una mesa")
        if zone and zone[0] < s["x"] < zone[0] + zone[2] and zone[1] < s["y"] < zone[1] + zone[3]:
            errors.append(f"circulación obstruida: silla {i} en el paso de la puerta")
    for number in scene.get("silla_de_ruedas", []):
        if not 1 <= number <= len(chairs):
            continue
        a = chairs[number - 1]
        for j, b in enumerate(chairs, 1):
            if j != number and math.hypot(a["x"] - b["x"], a["y"] - b["y"]) < WHEEL:
                errors.append(f"poco espacio junto al lugar {number} para silla de ruedas")
    for i, m in enumerate(plan["mesas"]):
        x1, y1, x2, y2 = box(m)
        if x1 < 0 or y1 < 0 or x2 > w or y2 > h:
            errors.append(f"mesa {i + 1} fuera de la sala")
        if zone and x1 < zone[0] + zone[2] and x2 > zone[0] and y1 < zone[1] + zone[3] and y2 > zone[1]:
            errors.append(f"circulación obstruida: mesa {i + 1} en el paso de la puerta")
        for j in range(i + 1, len(plan["mesas"])):
            other = plan["mesas"][j]
            if other["g"] != m["g"]:
                a1, b1, a2, b2 = box(other)
                if x1 < a2 and x2 > a1 and y1 < b2 and y2 > b1:
                    errors.append(f"mesas {i + 1} y {j + 1} superpuestas")
    for person in scene.get("participantes", []):
        for x, y in person.get("de_pie", []):
            if not (SEAT <= x <= w - SEAT and SEAT <= y <= h - SEAT):
                errors.append(f"{person['rol']} de pie fuera de la sala")
            elif any(inside_table(m, x, y, 0.15) for m in plan["mesas"]):
                errors.append(f"{person['rol']} de pie sobre una mesa")
    return errors


def check_schema(data, schema, where="escenario"):
    """Subconjunto de JSON Schema que usa el proyecto: tipos, requeridos, enumeraciones, patrones y mínimos."""
    kinds = {"object": dict, "array": list, "string": str, "integer": int, "number": (int, float), "boolean": bool}
    kind = schema.get("type")
    if kind and (not isinstance(data, kinds[kind]) or (isinstance(data, bool) and kind != "boolean")):
        return [f"{where}: se esperaba {kind}"]
    errors = []
    if "enum" in schema and data not in schema["enum"]:
        errors.append(f"{where}: valor no permitido: {data}")
    if "pattern" in schema and isinstance(data, str) and not re.search(schema["pattern"], data):
        errors.append(f"{where}: formato inválido: {data}")
    if "minLength" in schema and isinstance(data, str) and len(data) < schema["minLength"]:
        errors.append(f"{where}: texto demasiado corto")
    for key, op in (("minimum", lambda a, b: a < b), ("maximum", lambda a, b: a > b)):
        if key in schema and isinstance(data, (int, float)) and op(data, schema[key]):
            errors.append(f"{where}: fuera de rango ({data})")
    if isinstance(data, list):
        if len(data) < schema.get("minItems", 0) or len(data) > schema.get("maxItems", len(data)):
            errors.append(f"{where}: cantidad de elementos fuera de rango")
        for i, item in enumerate(data):
            errors += check_schema(item, schema.get("items", {}), f"{where}[{i}]")
    if isinstance(data, dict):
        props = schema.get("properties", {})
        errors += [f"{where}: falta '{k}'" for k in schema.get("required", []) if k not in data]
        if schema.get("additionalProperties") is False:
            errors += [f"{where}: propiedad no prevista '{k}'" for k in data if k not in props]
        for key, value in data.items():
            if key in props:
                errors += check_schema(value, props[key], f"{where}.{key}")
    return errors


def unsafe_svg(text):
    """Motivos por los que un SVG no es publicable (contenido activo o recursos externos)."""
    rules = {
        "script": r"<\s*script", "evento": r"\son[a-z]+\s*=", "foreignObject": r"<\s*foreignObject",
        "imagen incrustada": r"<\s*image[\s/>]|data:", "enlace": r"\b(?:xlink:)?href\s*=\s*[\"'](?!#)",
        "recurso externo": r"url\(\s*[\"']?(?!#)|@import|<\s*!ENTITY|javascript:",
    }
    return [name for name, pattern in rules.items() if re.search(pattern, text, re.I)]


def describe(scene):
    """Descripción textual del diagrama, para lectores de pantalla."""
    space = scene["espacio"]
    taken, _ = assignments(scene)
    by_role = {}
    for number, role in sorted(taken.items()):
        by_role.setdefault(role, []).append(str(number))
    parts = [f"Espacio de {space['ancho']:g} por {space['largo']:g} metros, disposición {space['disposicion']}, "
             f"{space['asientos']} lugares."]
    parts += [f"{ROLES[role][1]} en {', '.join(nums)}." for role, nums in by_role.items()]
    standing = [ROLES[p["rol"]][1] for p in scene.get("participantes", []) if p.get("de_pie")]
    if standing:
        parts.append(f"De pie: {', '.join(standing)}.")
    free = [str(i) for i in range(1, space["asientos"] + 1) if i not in taken and i not in scene.get("reservados", [])]
    if free:
        parts.append(f"Libres: {', '.join(free)}.")
    if space.get("puerta") and space["disposicion"] != "virtual":
        parts.append(f"Puerta en el muro de {space['puerta']['lado']}.")
    return " ".join(parts)


STYLE = (".bg{fill:#ffffff}.sala{fill:#f8fafc;stroke:#334155}.mesa{fill:#e2e8f0;stroke:#64748b}"
         ".txt{fill:#0f172a}.sub{fill:#475569}.libre{fill:#ffffff;stroke:#64748b}.linea{stroke:#475569}"
         ".paso{fill:#fef3c7;stroke:#b45309}.elem{fill:#cbd5e1;stroke:#334155}"
         "@media (prefers-color-scheme:dark){.bg{fill:#0d1117}.sala{fill:#161b22;stroke:#8b949e}"
         ".mesa{fill:#30363d;stroke:#8b949e}.txt{fill:#e6edf3}.sub{fill:#9da7b3}.libre{fill:#0d1117;stroke:#8b949e}"
         ".linea{stroke:#9da7b3}.paso{fill:#3b2f0b;stroke:#d29922}.elem{fill:#484f58;stroke:#c9d1d9}}")


def num(value):
    """Número corto y estable para el SVG."""
    text = f"{value:.1f}"
    return text[:-2] if text.endswith(".0") else text


def render(scene):
    """SVG accesible del escenario."""
    space = scene["espacio"]
    plan = layout(space)
    taken, _ = assignments(scene)
    w, h = space["ancho"], space["largo"]
    k = min(620 / w, 500 / h)  # píxeles por metro
    ox, oy = 20, 60
    height = int(max(oy + h * k + 56, 130 + 26 * (len(set(taken.values())) + 5)))

    def px(x):
        return num(ox + x * k)

    def py(y):
        return num(oy + y * k)

    virtual = space["disposicion"] == "virtual"
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {height}" font-family="system-ui,Segoe UI,sans-serif" role="img" aria-labelledby="t d">',
           f'<title id="t">{escape(scene["titulo"])}</title>', f'<desc id="d">{escape(describe(scene))}</desc>',
           f"<style>{STYLE}</style>", f'<rect class="bg" width="900" height="{height}"/>',
           f'<text class="txt" x="20" y="28" font-size="19" font-weight="700">{escape(scene["titulo"])}</text>',
           f'<text class="sub" x="20" y="48" font-size="13">{w:g} × {h:g} m · {escape(space["disposicion"])} · {space["asientos"]} lugares</text>',
           f'<rect class="sala" x="{ox}" y="{oy}" width="{num(w * k)}" height="{num(h * k)}" stroke-width="2"/>']

    zone = None if virtual else door_zone(space)
    if zone:
        x, y, size, _ = zone
        side = space["puerta"]["lado"]
        out.append(f'<rect class="paso" x="{px(x)}" y="{py(y)}" width="{num(size * k)}" height="{num(size * k)}" stroke-dasharray="4 3" fill-opacity="0.7"/>')
        arrow = {"abajo": "↑", "arriba": "↓", "izquierda": "→", "derecha": "←"}[side]
        out.append(f'<text class="txt" x="{px(x + size / 2)}" y="{py(y + size / 2)}" font-size="13" text-anchor="middle" dominant-baseline="middle">{arrow} puerta</text>')
    for side in space.get("ventanas", []):
        x1, y1, x2, y2 = {"arriba": (0.25, 0, 0.75, 0), "abajo": (0.25, 1, 0.75, 1),
                          "izquierda": (0, 0.25, 0, 0.75), "derecha": (1, 0.25, 1, 0.75)}[side]
        out.append(f'<line x1="{px(x1 * w)}" y1="{py(y1 * h)}" x2="{px(x2 * w)}" y2="{py(y2 * h)}" stroke="#38bdf8" stroke-width="7"><title>Ventana</title></line>')
    used = {}
    for item in space.get("elementos", []):
        side, kind = item["lado"], item["tipo"]
        offset = used.get(side, 0)
        used[side] = offset + 1
        pos = 0.5 + (0.3 * ((offset + 1) // 2) * (1 if offset % 2 else -1))
        label = ELEMENTS[kind]
        if side in ("arriba", "abajo"):
            x, y, bw, bh = pos * w * k - 55, 3 if side == "arriba" else h * k - 21, 110, 18
        else:
            x, y, bw, bh = 3 if side == "izquierda" else w * k - 21, pos * h * k - 55, 18, 110
        out.append(f'<rect class="elem" x="{num(ox + x)}" y="{num(oy + y)}" width="{bw}" height="{bh}" rx="3"/>')
        tx, ty = ox + x + bw / 2, oy + y + bh / 2
        turn = "" if bw > bh else f' transform="rotate(-90 {num(tx)} {num(ty)})"'
        out.append(f'<text class="txt" x="{num(tx)}" y="{num(ty)}" font-size="12" text-anchor="middle" dominant-baseline="middle"{turn}>{label}</text>')
    for m in plan["mesas"]:
        if m["forma"] == "rect":
            out.append(f'<rect class="mesa" x="{px(m["x"])}" y="{py(m["y"])}" width="{num(m["w"] * k)}" height="{num(m["h"] * k)}" rx="4" stroke-width="1.5"/>')
        elif m["forma"] == "elipse":
            out.append(f'<ellipse class="mesa" cx="{px(m["cx"])}" cy="{py(m["cy"])}" rx="{num(m["rx"] * k)}" ry="{num(m["ry"] * k)}" stroke-width="1.5"/>')
        else:
            def point(radius, deg):
                a = math.radians(deg)
                return f"{px(m['cx'] + radius * math.cos(a))} {py(m['cy'] + radius * math.sin(a))}"
            outer, inner = num(m["r2"] * k), num(m["r1"] * k)
            out.append(f'<path class="mesa" d="M{point(m["r2"], m["a1"])} A{outer} {outer} 0 1 1 {point(m["r2"], m["a2"])} '
                       f'L{point(m["r1"], m["a2"])} A{inner} {inner} 0 1 0 {point(m["r1"], m["a1"])} Z" stroke-width="1.5"/>')
    chairs = plan["sillas"]
    radius = min(SEAT * k, 24)
    if scene.get("lineas_de_vision"):
        sources = [i for i, role in taken.items() if role == "postulante"]
        targets = [i for i, role in taken.items() if role in ("evaluador", "presidencia")]
        for a in sources[:2]:
            for b in targets:
                out.append(f'<line class="linea" x1="{px(chairs[a - 1]["x"])}" y1="{py(chairs[a - 1]["y"])}" x2="{px(chairs[b - 1]["x"])}" y2="{py(chairs[b - 1]["y"])}" stroke-dasharray="2 5"/>')

    def person(x, y, angle, role, label, wheel=False, reserved=False, standing=False):
        group = []
        name = ROLES[role][1] if role else ("Reservado" if reserved else "Libre")
        if not virtual and angle is not None:
            tip = (x * k + math.cos(angle) * (radius + 9), y * k + math.sin(angle) * (radius + 9))
            left = (x * k + math.cos(angle + 0.45) * radius, y * k + math.sin(angle + 0.45) * radius)
            right = (x * k + math.cos(angle - 0.45) * radius, y * k + math.sin(angle - 0.45) * radius)
            pts = " ".join(f"{num(ox + a)},{num(oy + b)}" for a, b in (tip, left, right))
            group.append(f'<polygon class="sub" points="{pts}"/>')
        paint = f'fill="{ROLES[role][2]}" stroke="#0f172a"' if role else 'class="libre"'
        dash = ' stroke-dasharray="4 3"' if reserved else ""
        if virtual:
            bw, bh = num(w * k / math.ceil(math.sqrt(space["asientos"])) - 16), num(radius * 3)
            group.append(f'<rect {paint}{dash} x="{num(ox + x * k - float(bw) / 2)}" y="{num(oy + y * k - radius * 1.5)}" width="{bw}" height="{bh}" rx="8"/>')
        elif standing:
            group.append(f'<rect {paint} x="{num(ox + x * k - radius)}" y="{num(oy + y * k - radius)}" width="{num(radius * 2)}" height="{num(radius * 2)}" rx="3"/>')
        else:
            group.append(f'<circle {paint}{dash} cx="{px(x)}" cy="{py(y)}" r="{num(radius)}" stroke-width="1.5"/>')
        if wheel:
            group.append(f'<circle fill="none" stroke="#0891b2" stroke-width="3" stroke-dasharray="6 4" cx="{px(x)}" cy="{py(y)}" r="{num(radius + 6)}"/>')
        symbol = ROLES[role][0] if role else ("res" if reserved else "")
        color = 'fill="#ffffff"' if role else 'class="txt"'
        text = f"{symbol} {label}".strip()
        group.append(f'<text {color} x="{px(x)}" y="{py(y)}" font-size="12" font-weight="700" text-anchor="middle" dominant-baseline="central">{escape(text)}</text>')
        tip_text = f"{'Lugar ' + label + ': ' if label else ''}{name}"
        return f"<g><title>{escape(tip_text)}</title>{''.join(group)}</g>"

    for i, s in enumerate(chairs, 1):
        out.append(person(s["x"], s["y"], s["a"], taken.get(i), str(i),
                          wheel=i in scene.get("silla_de_ruedas", []), reserved=i in scene.get("reservados", [])))
    for p in scene.get("participantes", []):
        for x, y in p.get("de_pie", []):
            out.append(person(x, y, None, p["rol"], "", standing=True))

    # Leyenda: color, símbolo y nombre.
    ly = 76
    out.append('<text class="txt" x="662" y="66" font-size="14" font-weight="700">Leyenda</text>')
    roles = [role for role in ROLES if role in set(taken.values()) | {p["rol"] for p in scene.get("participantes", [])}]
    for role in roles:
        symbol, name, color = ROLES[role]
        out.append(f'<circle cx="674" cy="{ly + 10}" r="11" fill="{color}"/><text x="674" y="{ly + 10}" font-size="10" fill="#ffffff" font-weight="700" text-anchor="middle" dominant-baseline="central">{symbol}</text>'
                   f'<text class="txt" x="692" y="{ly + 15}" font-size="13">{name}</text>')
        ly += 26
    notes = ["número: lugar"]
    if not virtual:
        notes.append("punta: hacia dónde mira")
    if len(taken) < space["asientos"]:
        notes.append("círculo vacío: libre")
    if any(p.get("de_pie") for p in scene.get("participantes", [])):
        notes.append("cuadrado: de pie")
    if scene.get("silla_de_ruedas"):
        notes.append("anillo cian: silla de ruedas")
    if scene.get("reservados"):
        notes.append("res: reservado")
    if scene.get("lineas_de_vision"):
        notes.append("punteado: línea de visión")
    for note in notes:
        out.append(f'<text class="sub" x="662" y="{ly + 15}" font-size="12">{note}</text>')
        ly += 18
    if not virtual:
        by = oy + h * k + 18
        out.append(f'<path class="linea" d="M{ox} {num(by)}h{num(k)}M{ox} {num(by - 5)}v10M{num(ox + k)} {num(by - 5)}v10" fill="none" stroke-width="2"/>'
                   f'<text class="sub" x="{num(ox + k + 8)}" y="{num(by + 4)}" font-size="12">1 m</text>')
    out.append(f'<text class="sub" x="20" y="{height - 10}" font-size="12">Esquema pedagógico: no es un plano ni certifica accesibilidad, evacuación o norma alguna.</text></svg>')
    return "\n".join(out) + "\n"


def check(scene, schema=None):
    """Esquema, geometría y seguridad del SVG."""
    schema = schema or json.loads(SPEC.read_text(encoding="utf-8"))
    errors = check_schema(scene, schema)
    if errors:
        return errors
    errors = check_geometry(scene)
    return errors or [f"SVG inseguro: {m}" for m in unsafe_svg(render(scene))]


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    scenes = data if isinstance(data, list) else [data]
    failed = 0
    for scene in scenes:
        errors = check(scene)
        for error in errors:
            print(f"{scene.get('id', '?')}: {error}")
        failed += bool(errors)
        if not errors and len(sys.argv) > 2:
            target = Path(sys.argv[2])
            target.mkdir(parents=True, exist_ok=True)
            (target / f"{scene['id']}.svg").write_text(render(scene), encoding="utf-8", newline="\n")
    print(f"{len(scenes)} escenarios · {failed} con errores")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
