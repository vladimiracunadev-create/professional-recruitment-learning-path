"""Genera el atlas de espacios, el laboratorio de salas y los datos del simulador web.

Fuente de verdad: 09-interview-simulator/escenarios/*.json y rubrica-conductas.json.
Lo ejecuta tools/build.py; no se usa por separado.
"""
import json

import espacios

ROOT = espacios.ROOT
SIM = ROOT / "09-interview-simulator"
ATLAS = ROOT / "docs" / "atlas"

CATEGORIES = {
    "individual": "Entrevistas individuales", "comision": "Entrevistas ante comisiones",
    "grupal": "Entrevistas y dinámicas grupales", "espera": "Llegada y salas de espera",
    "ejecutiva": "Reuniones ejecutivas", "autoridades": "Reuniones con autoridades", "tecnica": "Reuniones técnicas",
    "negociacion": "Negociaciones", "presentacion": "Presentaciones", "virtual": "Reuniones virtuales",
    "hibrida": "Reuniones híbridas", "comida": "Comidas profesionales", "networking": "Networking y actos",
    "capacitacion": "Capacitaciones", "conflicto": "Conflictos y situaciones difíciles",
    "accesible": "Espacios y reuniones accesibles",
}
LEVELS = {
    "inicial": ("Nivel inicial", "Reconocer espacios, roles, saludos y ubicaciones."),
    "intermedio": ("Nivel intermedio", "Entrevistas de panel, reuniones colaborativas y dinámicas grupales."),
    "avanzado": ("Nivel avanzado", "Comisiones, reuniones ejecutivas, desacuerdos, negociaciones y exposiciones."),
    "profesional": ("Nivel profesional", "Escenarios cambiantes, ambigüedad, varios interlocutores, contingencias y situaciones interculturales."),
    "integrador": ("Nivel integrador", "Del antes al después: preparación, conducta en la reunión y seguimiento."),
}
# disposición: (nombre, cuándo se encuentra, qué cuidar)
LAYOUTS = {
    "escritorio": ("Oficina individual con escritorio", "Entrevista de una o dos personas en la oficina de quien recibe.", "Esperar a que indiquen la silla y no apoyar cosas en el escritorio ajeno."),
    "rectangular": ("Mesa rectangular", "Sala de reuniones común.", "Las cabeceras suelen usarse para conducir, pero no siempre: pregunta."),
    "cuadrada": ("Mesa cuadrada", "Grupos pequeños que conversan entre sí.", "Cada lado es un frente: nadie queda claramente al mando."),
    "redonda": ("Mesa redonda", "Conversación entre pares y comidas.", "Todos se ven; cuida los turnos porque no hay cabecera que los ordene."),
    "ovalada": ("Mesa ovalada o elíptica", "Directorios y comités.", "Los extremos ven a todos; los costados ven de lado a sus vecinos."),
    "directorio": ("Mesa de directorio", "Alta dirección y órganos colegiados.", "Puede haber lugares fijos por costumbre: no ocupes uno sin preguntar."),
    "u": ("Configuración en U", "Talleres y exposiciones con debate.", "Quien expone entra por la parte abierta; no des la espalda a un brazo."),
    "t": ("Configuración en T", "Una mesa que preside y otra de trabajo.", "La barra superior suele leerse como lugar de quien preside."),
    "l": ("Configuración en L", "Salas irregulares y trabajo en dos frentes.", "Quienes quedan en puntas opuestas se oyen peor."),
    "e": ("Configuración en E", "Capacitaciones numerosas.", "Los brazos interiores pueden quedar de lado: gira la silla para mirar."),
    "herradura": ("Herradura", "Seminarios y consejos.", "El centro abierto es para exponer; evita cruzarlo mientras alguien habla."),
    "separadas": ("Mesas separadas", "Trabajo en grupos y ejercicios simultáneos.", "Habla para tu mesa; no compitas con el volumen de las otras."),
    "enfrentadas": ("Posiciones enfrentadas", "Entrevistas formales y negociación.", "Puede sentirse como oposición; no significa que lo sea."),
    "angular": ("Posiciones angulares", "Conversación con material compartido.", "Facilita mirar o no mirar sin incomodidad."),
    "contiguas": ("Posiciones contiguas", "Revisar juntos un documento o una pantalla.", "La cercanía exige permiso para tomar cosas o tocar el equipo ajeno."),
    "circulo": ("Sillas en círculo sin mesa", "Dinámicas grupales y facilitación.", "El cuerpo queda a la vista: se vale sentarse cómodo y avisar si necesitas apoyo."),
    "semicirculo": ("Semicírculo", "Presentaciones breves y capacitación.", "Quien expone se mueve dentro del arco sin tapar la visión."),
    "auditorio": ("Auditorio", "Charlas, actos y concursos con exposición.", "Micrófono, pasillos y turnos de preguntas ordenan la participación."),
    "aula": ("Sala de capacitación", "Cursos y relatorías.", "Quien llega tarde entra por atrás y sin atravesar la proyección."),
    "recepcion": ("Recepción y sala de espera", "Antes de entrevistas y reuniones.", "Se te ve y se te oye: cuida conversaciones y llamadas."),
    "cafeteria": ("Cafetería o restaurante", "Entrevistas informales y comidas de trabajo.", "No es privado: baja el detalle de lo confidencial."),
    "feria": ("Feria laboral", "Conversaciones breves de pie frente a puestos.", "Respeta la fila y deja el puesto cuando termine tu turno."),
    "coworking": ("Espacio abierto o coworking", "Equipos y reuniones improvisadas.", "Pide permiso antes de interrumpir; busca sala para temas sensibles."),
    "videosala": ("Sala de videoconferencia", "Reunión de una sala con otra sede.", "Habla hacia la cámara y los micrófonos, no solo a la sala."),
    "hibrida": ("Entorno híbrido", "Parte en sala y parte en pantalla.", "Nombra a quienes están en remoto y dales la palabra primero a veces."),
    "virtual": ("Reunión en línea", "Todas las personas por videollamada.", "No existe la posición: importan nombres visibles, turnos y chat."),
    "libre": ("Espacio sin mesas", "Actos, recepciones y conversaciones de pie.", "Deja un hueco para que otra persona pueda sumarse y para circular."),
}


def scenarios():
    found = []
    for path in sorted((SIM / "escenarios").glob("*.json")):
        found += json.loads(path.read_text(encoding="utf-8"))
    return sorted(found, key=lambda s: (list(CATEGORIES).index(s["categoria"]), s["id"]))


def rubric():
    return json.loads((SIM / "rubrica-conductas.json").read_text(encoding="utf-8"))


def anchor(scene):
    from build import slug
    return slug(f"{scene['id']} · {scene['titulo']}")


def bullets(items):
    return [f"- {item}" for item in items]


def scene_page(scene, names, sources):
    marks = {"recomendable": "✔ Recomendable", "aceptable": "≈ Aceptable según el contexto",
             "desaconsejable": "✖ Desaconsejable"}
    lines = [f"## {scene['id']} · {scene['titulo']}", "",
             f"**{LEVELS[scene['nivel']][0]}**" + (f" · Perfil: {scene['perfil']}" if scene.get("perfil") else "")
             + (f" · Sector {scene['sector'].replace('publico', 'público')}" if scene.get("sector") else ""), "",
             f"**Contexto.** {scene['contexto']}", "", f"**Objetivo.** {scene['objetivo']}", "",
             f"![{espacios.describe(scene)}](../img/{scene['id']}.svg)", "",
             "**Roles:** " + ", ".join(dict.fromkeys(espacios.ROLES[p["rol"]][1] for p in scene["participantes"])) + "."]
    notes = [f"{espacios.ROLES[p['rol']][1]}" + (f" (lugar {', '.join(map(str, p['asientos']))})" if p.get("asientos") else " (de pie)")
             + f": {p['nota']}" for p in scene["participantes"] if p.get("nota")]
    if notes:
        lines += [""] + bullets(notes)
    for number in scene.get("alternativas_de_ubicacion", []):
        lines += ["", f"**Otra ubicación posible, lugar {number['asiento']}:** {number['motivo']}"]
    if scene.get("restricciones"):
        lines += ["", "**Restricciones:**", ""] + bullets(scene["restricciones"])
    lines += ["", f"**Situación.** {scene['situacion']}", "", "| Alternativa | Valoración | Por qué |", "|---|---|---|"]
    lines += [f"| {d['texto']} | {marks[d['valoracion']]} | {d['explicacion']} |".replace("\n", " ") for d in scene["decisiones"]]
    lines += ["", "**Para decirlo:**", ""] + bullets(f"«{e.strip('«»')}»" for e in scene["expresiones"])
    lines += ["", "**Recomendable:**", ""] + bullets(scene["recomendable"])
    lines += ["", "**Desaconsejable:**", ""] + bullets(scene["desaconsejable"])
    lines += ["", f"**Variaciones culturales e institucionales.** {scene['variaciones']}", "",
              f"**Accesibilidad.** {scene['accesibilidad']}", "", "**Preguntas de reflexión:**", ""]
    lines += bullets(scene["reflexion"])
    labels = {c["id"]: c["nombre"] for c in rubric()["criterios"]}
    lines += ["", "**Rúbrica (0 a 5):** " + " · ".join(labels[c] for c in scene["rubrica"]) + ".", "",
              "**Clases:** " + " · ".join(f"[{c}](../../../01-learning-path/{c[:3]}/{c}.md)" for c in scene["clases"]), "",
              "**Fuentes:**", ""]
    lines += [f"- {sources['fuentes'][k]['cita']} <{sources['fuentes'][k]['url']}>" for k in scene["fuentes"]]
    return lines + [""]


def sample(layout):
    """Escenario mínimo para el catálogo de configuraciones."""
    seats = {"escritorio": 3, "enfrentadas": 4, "contiguas": 2, "angular": 3, "auditorio": 21, "aula": 13,
             "recepcion": 7, "feria": 9, "separadas": 12, "cafeteria": 6, "coworking": 12, "e": 14, "u": 11}.get(layout, 8)
    scene = {"titulo": LAYOUTS[layout][0], "participantes": [],
             "espacio": {"ancho": 8, "largo": 7, "disposicion": layout, "asientos": seats,
                         "puerta": {"lado": "abajo", "pos": 0.95}}}
    if layout == "virtual":
        scene["espacio"] = {"ancho": 6, "largo": 4, "disposicion": layout, "asientos": 8}
    return scene


def outputs(sources):
    """{ruta: contenido} del atlas, el laboratorio de salas y datos.js."""
    out, all_scenes = {}, scenarios()
    by_category = {c: [s for s in all_scenes if s["categoria"] == c] for c in CATEGORIES}
    for scene in all_scenes:
        out[ATLAS / "img" / f"{scene['id']}.svg"] = espacios.render(scene)
    used = [c for c in CATEGORIES if by_category[c]]
    for category in used:
        index = used.index(category)
        nav = ["[📐 Atlas](../README.md)", "[🗺️ Malla](../../../01-learning-path/README.md)",
               "[🏠 Portada](../../../README.md)"]
        if index:
            nav.insert(0, f"[← {CATEGORIES[used[index - 1]]}]({used[index - 1]}.md)")
        if index + 1 < len(used):
            nav.append(f"[{CATEGORIES[used[index + 1]]} →]({used[index + 1]}.md)")
        lines = [f"# {CATEGORIES[category]}", "",
                 f"{len(by_category[category])} escenarios ficticios. Ninguna alternativa es la única válida en todo lugar: "
                 "revisa las variaciones y pregunta cuando no sepas la costumbre.", ""]
        lines += [f"- [{s['id']} · {s['titulo']}](#{anchor(s)})" for s in by_category[category]] + [""]
        for scene in by_category[category]:
            lines += scene_page(scene, CATEGORIES, sources)
        out[ATLAS / "escenarios" / f"{category}.md"] = "\n".join(lines + ["---", "", " · ".join(nav), ""])

    catalog = ["# Catálogo de configuraciones", "",
               f"{len(LAYOUTS)} disposiciones que genera el [motor de salas](../../09-interview-simulator/README.md). "
               "Son esquemas pedagógicos: no son planos ni certifican accesibilidad o evacuación. Lo que cada "
               "disposición «suele» comunicar es una convención que cambia entre culturas e instituciones.", ""]
    for layout, (name, where, care) in LAYOUTS.items():
        out[ATLAS / "img" / f"disp-{layout}.svg"] = espacios.render(sample(layout))
        catalog += [f"## {name}", "", f"![{name}](img/disp-{layout}.svg)", "",
                    f"**Dónde aparece:** {where}", "", f"**Qué cuidar:** {care}", ""]
    out[ATLAS / "configuraciones.md"] = "\n".join(catalog + ["---", "", "[📐 Atlas](README.md) · [📚 Guías](../guias/README.md) · "
        "[🗺️ Malla](../../01-learning-path/README.md) · [🏠 Portada](../../README.md)", ""])

    levels = {level: sum(s["nivel"] == level for s in all_scenes) for level in LEVELS}
    home = ["# Atlas de espacios, protocolo y comportamiento profesional", "",
            f"{len(all_scenes)} escenarios ficticios con diagrama propio, {len(LAYOUTS)} configuraciones de sala, "
            "alternativas razonadas y rúbrica de conductas.", "", "![Cómo se usa el atlas](../img/atlas-recorrido.svg)", "",
            "- [Catálogo de configuraciones](configuraciones.md)",
            "- [Manual integral y guías](../guias/README.md)",
            "- [Laboratorio por niveles](../../08-assessment-laboratory/ESPACIOS.md)",
            "- [Simulador interactivo](../../09-interview-simulator/README.md)", "",
            "## Por situación", "", "| Categoría | Escenarios |", "|---|---:|"]
    home += [f"| [{CATEGORIES[c]}](escenarios/{c}.md) | {len(by_category[c])} |" for c in used]
    home += ["", "## Índice completo", ""]
    for category in used:
        home += [f"### {CATEGORIES[category]}", "", "| Escenario | Nivel | Perfil |", "|---|---|---|"]
        home += [f"| [{s['id']} · {s['titulo']}](escenarios/{category}.md#{anchor(s)}) | {s['nivel']} | {s.get('perfil', 'general')} |"
                 for s in by_category[category]]
        home.append("")
    out[ATLAS / "README.md"] = "\n".join(home + ["---", "", "[📚 Guías](../guias/README.md) · [🗺️ Malla](../../01-learning-path/README.md) · "
        "[🧭 Rutas](../RUTAS.md) · [🏠 Portada](../../README.md)", ""])

    lab = ["# Laboratorio de salas, protocolo y reuniones", "",
           f"{len(all_scenes)} ejercicios de dificultad progresiva sobre los escenarios del [atlas](../docs/atlas/README.md).", "",
           "![Cinco niveles del laboratorio](../docs/img/laboratorio-salas.svg)", "",
           "Para cada ejercicio: mira el plano, decide qué harías antes de leer las alternativas, dilo en voz alta, "
           "compara y puntúa solo los criterios indicados. Repite cambiando la sala o la cantidad de personas en el "
           "[simulador](../09-interview-simulator/README.md).", ""]
    for level, (name, goal) in LEVELS.items():
        lab += [f"## {name} ({levels[level]})", "", goal, "", "| Escenario | Personas | Perfil |", "|---|---:|---|"]
        for s in all_scenes:
            if s["nivel"] == level:
                people = sum(len(p.get("asientos", [])) + len(p.get("de_pie", [])) for p in s["participantes"])
                lab.append(f"| [{s['id']} · {s['titulo']}](../docs/atlas/escenarios/{s['categoria']}.md#{anchor(s)}) "
                           f"| {people} | {s.get('perfil', 'general')} |")
        lab.append("")
    out[ROOT / "08-assessment-laboratory" / "ESPACIOS.md"] = "\n".join(lab + ["---", "", "[← Laboratorio](README.md)", ""])

    data = json.dumps({"escenarios": all_scenes, "rubrica": rubric()}, ensure_ascii=False, separators=(",", ":"))
    out[SIM / "web" / "datos.js"] = "// Generado por tools/build.py: no editar.\nwindow.DATOS=" + data + ";\n"
    return out
