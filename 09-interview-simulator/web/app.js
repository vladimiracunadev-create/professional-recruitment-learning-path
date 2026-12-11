/* Interfaz del simulador de salas. Todo queda en memoria: sin red, sin almacenamiento. */
(function () {
  "use strict";
  const { escenarios, rubrica } = window.DATOS;
  const $ = (id) => document.getElementById(id);
  const ROLE_FIELDS = ["evaluador", "postulante", "observador", "moderador", "anfitrion", "acompanante", "interprete"];
  const SYMBOL = { recomendable: "✔ Recomendable", aceptable: "≈ Aceptable según el contexto", desaconsejable: "✖ Desaconsejable" };
  let base = null;      // escenario original
  let scene = null;     // copia que se modifica
  let marks = {};       // {yo, interlocutor}
  let origin = null;    // lugar elegido para mover
  let seed = 1;
  let history = [];

  const clone = (value) => JSON.parse(JSON.stringify(value));
  const el = (tag, text, cls) => {
    const node = document.createElement(tag);
    if (text !== undefined) node.textContent = text;
    if (cls) node.className = cls;
    return node;
  };
  const list = (id, items) => $(id).replaceChildren(...items.map((item) => el("li", item)));
  const options = (select, values, label = (v) => v) => {
    select.replaceChildren(...values.map((v) => {
      const option = el("option", label(v));
      option.value = v;
      return option;
    }));
  };

  function fillFilters() {
    options($("f-categoria"), ["todas", ...new Set(escenarios.map((e) => e.categoria))]);
    options($("f-nivel"), ["todos", "inicial", "intermedio", "avanzado", "profesional", "integrador"]);
    options($("disposicion"), Motor.DISPOSICIONES);
  }

  function filtered() {
    const c = $("f-categoria").value, n = $("f-nivel").value;
    return escenarios.filter((e) => (c === "todas" || e.categoria === c) && (n === "todos" || e.nivel === n));
  }

  function fillScenarios() {
    const found = filtered();
    options($("escenario"), found.map((e) => e.id), (id) => {
      const e = escenarios.find((x) => x.id === id);
      return `${e.titulo} (${e.nivel})`;
    });
    if (found.length) load(found[0].id);
    else $("contexto").textContent = "No hay escenarios con esa combinación: cambia un filtro.";
  }

  function fillForm() {
    const space = scene.espacio;
    $("disposicion").value = space.disposicion;
    $("ancho").value = space.ancho;
    $("largo").value = space.largo;
    $("mesas").value = space.mesas || 0;
    $("asientos").value = space.asientos;
    const { taken } = Motor.assignments(scene);
    for (const role of ROLE_FIELDS) $("n-" + role).value = [...taken.values()].filter((r) => r === role).length;
  }

  function load(id) {
    base = escenarios.find((e) => e.id === id);
    scene = clone(base);
    marks = {};
    origin = null;
    const mine = (scene.participantes.find((p) => p.rol === "postulante") || {}).asientos;
    if (mine) marks.yo = mine[0];
    $("contexto").textContent = base.contexto;
    $("objetivo").textContent = base.objetivo;
    $("situacion").textContent = base.situacion;
    $("variaciones").textContent = base.variaciones;
    $("accesibilidad").textContent = base.accesibilidad;
    list("expresiones", base.expresiones);
    list("recomendable", base.recomendable);
    list("desaconsejable", base.desaconsejable);
    list("reflexion", base.reflexion);
    $("decisiones").replaceChildren(...base.decisiones.map((d, i) => {
      const label = el("label"), input = el("input");
      input.type = "radio";
      input.name = "decision";
      input.value = i;
      label.append(input, el("span", d.texto));
      return label;
    }));
    $("retro").replaceChildren();
    $("frase").value = "";
    $("mejora").value = "";
    document.querySelectorAll('input[name="tipo"]').forEach((i) => { i.checked = false; });
    buildRubric();
    history = [];
    fillForm();
    draw();
  }

  /* Vuelve a la sala original sin borrar lo practicado. */
  function restore() {
    scene = clone(base);
    marks = {};
    origin = null;
    const mine = (scene.participantes.find((p) => p.rol === "postulante") || {}).asientos;
    if (mine) marks.yo = mine[0];
    fillForm();
    draw();
  }

  function draw() {
    $("plano").innerHTML = Motor.render(scene, marks); // el motor escapa todo el texto
    const errors = Motor.checkGeometry(scene);
    $("avisos").textContent = errors.length ? "Revisa la configuración: " + errors.slice(0, 4).join("; ") + "." : "";
    const { taken } = Motor.assignments(scene);
    const roles = [...new Set([...taken.values(), ...scene.participantes.map((p) => p.rol)])];
    $("leyenda").replaceChildren(...roles.map((role) => {
      const [symbol, name, color] = Motor.ROLES[role];
      const item = el("span"), badge = el("b", symbol);
      badge.style.background = color;
      item.append(badge, document.createTextNode(name));
      return item;
    }));
    const name = (n) => n ? `${n} (${taken.has(n) ? Motor.ROLES[taken.get(n)][1] : "libre"})` : "sin elegir";
    $("eleccion").textContent = `Tu lugar: ${name(marks.yo)}. Interlocutor: ${name(marks.interlocutor)}.` +
      (origin ? ` Moviendo desde el lugar ${origin}: elige el destino.` : "");
  }

  function seatsByRole() {
    const { taken } = Motor.assignments(scene);
    return taken;
  }

  function setAssignments(taken) {
    const standing = scene.participantes.filter((p) => p.de_pie && p.de_pie.length);
    const grouped = new Map();
    [...taken.keys()].sort((a, b) => a - b).forEach((n) => grouped.set(taken.get(n), (grouped.get(taken.get(n)) || []).concat(n)));
    scene.participantes = [...grouped].map(([rol, asientos]) => ({ rol, asientos }))
      .concat(standing.map((p) => ({ rol: p.rol, de_pie: p.de_pie })));
  }

  function pick(number) {
    const mode = document.querySelector('input[name="modo"]:checked').value;
    if (mode === "mover") {
      const taken = seatsByRole();
      if (origin === null) {
        if (taken.has(number)) origin = number;
      } else {
        const moving = taken.get(origin), there = taken.get(number);
        taken.set(number, moving);
        if (there) taken.set(origin, there); else taken.delete(origin);
        if (marks.yo === origin) marks.yo = number;
        else if (marks.yo === number) marks.yo = origin;
        origin = null;
        setAssignments(taken);
      }
    } else {
      marks[mode] = number;
    }
    draw();
    const again = $("plano").querySelector(`[data-lugar="${number}"]`);
    if (again) again.focus();
  }

  /* Reparte las personas pedidas en las sillas disponibles, en orden. */
  function applyConfig(event) {
    if (event) event.preventDefault();
    const clamp = (id, min, max) => Math.min(max, Math.max(min, Number($(id).value) || min));
    const space = scene.espacio;
    space.disposicion = $("disposicion").value;
    space.ancho = clamp("ancho", 2, 30);
    space.largo = clamp("largo", 2, 30);
    space.asientos = Math.round(clamp("asientos", 1, 80));
    const tables = Math.round(clamp("mesas", 0, 16));
    if (tables) space.mesas = tables; else delete space.mesas;
    const queue = [];
    for (const role of ROLE_FIELDS) {
      for (let i = 0; i < Math.round(clamp("n-" + role, 0, 40)); i++) queue.push(role);
    }
    const taken = new Map();
    queue.slice(0, space.asientos).forEach((role, i) => taken.set(i + 1, role));
    scene.participantes = [];
    scene.reservados = [];
    scene.silla_de_ruedas = (scene.silla_de_ruedas || []).filter((n) => n <= space.asientos);
    setAssignments(taken);
    marks = {};
    const own = [...taken].find(([, role]) => role === "postulante");
    if (own) marks.yo = own[0];
    origin = null;
    draw();
    if (queue.length > space.asientos) {
      $("avisos").textContent = `Hay ${queue.length} personas y ${space.asientos} sillas: ${queue.length - space.asientos} quedaron sin lugar. ` + $("avisos").textContent;
    }
  }

  function another() {
    seed = (seed * 48271) % 2147483647;
    const shapes = ["rectangular", "redonda", "ovalada", "u", "t", "l", "herradura", "enfrentadas", "directorio", "semicirculo"];
    const evaluators = 1 + (seed % 5), applicants = 1 + (Math.floor(seed / 7) % 3);
    $("disposicion").value = shapes[Math.floor(seed / 11) % shapes.length];
    $("ancho").value = 7;
    $("largo").value = 6;
    $("mesas").value = 0;
    $("asientos").value = evaluators + applicants + (Math.floor(seed / 13) % 3);
    $("n-evaluador").value = evaluators;
    $("n-postulante").value = applicants;
    applyConfig();
  }

  function verdict(decision) {
    const box = el("div", undefined, "valor " + decision.valoracion);
    box.append(el("strong", SYMBOL[decision.valoracion]), el("p", decision.texto), el("p", decision.explicacion));
    return box;
  }

  function answer() {
    const chosen = document.querySelector('input[name="decision"]:checked');
    if (!chosen) { $("retro").replaceChildren(el("p", "Elige primero una alternativa.")); return; }
    const decision = base.decisiones[Number(chosen.value)];
    const type = document.querySelector('input[name="tipo"]:checked');
    history.push({ tipo: type ? type.value : "sin indicar", decision, sala: Motor.describe(scene) });
    const others = base.decisiones.filter((d) => d !== decision && d.valoracion !== "desaconsejable");
    const nodes = [verdict(decision)];
    if (others.length) nodes.push(el("p", "También podrían funcionar: " + others.map((d) => d.texto).join(" · ")));
    $("retro").replaceChildren(...nodes);
  }

  function buildRubric() {
    $("escala").textContent = `Escala de ${rubrica.escala}. ${rubrica.aviso}`;
    $("rubrica").replaceChildren(...base.rubrica.map((id) => {
      const item = rubrica.criterios.find((c) => c.id === id);
      const label = el("label", undefined, "criterio"), text = el("span");
      const select = el("select");
      options(select, ["", "0", "1", "2", "3", "4", "5"], (v) => v || "–");
      select.dataset.criterio = id;
      text.append(el("strong", item.nombre), el("small", `${item.se_observa} 0: ${item.cero} 3: ${item.tres} 5: ${item.cinco}`));
      label.append(text, select);
      return label;
    }));
  }

  function report() {
    const lines = [`# Informe privado de práctica`, "", `- Escenario: ${base.id} · ${base.titulo}`,
      `- Fecha: ${new Date().toLocaleDateString("es-CL")}`, `- Sala practicada: ${Motor.describe(scene)}`,
      `- Mi lugar: ${marks.yo || "sin elegir"} · Interlocutor: ${marks.interlocutor || "sin elegir"}`, "", "## Decisiones"];
    if (!history.length) lines.push("- No registré ninguna.");
    for (const h of history) {
      lines.push(`- Primero quise ${h.tipo}. Elegí: ${h.decision.texto} (${h.decision.valoracion}). ${h.decision.explicacion}`);
    }
    lines.push("", "## Mi frase", $("frase").value.trim() || "(sin anotar)", "", "## Autoevaluación");
    document.querySelectorAll("#rubrica select").forEach((s) => {
      const name = rubrica.criterios.find((c) => c.id === s.dataset.criterio).nombre;
      lines.push(`- ${name}: ${s.value === "" ? "sin puntuar" : s.value + "/5"}`);
    });
    lines.push("", "## Plan de mejora", $("mejora").value.trim() || "(sin anotar)", "", `> ${rubrica.aviso}`, "");
    // En la aplicación de Android no hay descargas: el informe se entrega a otra aplicación.
    if (window.AppAndroid) { window.AppAndroid.compartir(`practica-${base.id}.md`, lines.join("\n")); return; }
    const link = el("a");
    link.href = URL.createObjectURL(new Blob([lines.join("\n")], { type: "text/markdown;charset=utf-8" }));
    link.download = `practica-${base.id}.md`;
    document.body.append(link);
    link.click();
    link.remove();
    setTimeout(() => URL.revokeObjectURL(link.href), 1000);
  }

  fillFilters();
  $("f-categoria").addEventListener("change", fillScenarios);
  $("f-nivel").addEventListener("change", fillScenarios);
  $("escenario").addEventListener("change", (e) => load(e.target.value));
  $("config").addEventListener("submit", applyConfig);
  $("otra").addEventListener("click", another);
  $("restaurar").addEventListener("click", restore);
  $("responder").addEventListener("click", answer);
  $("comparar").addEventListener("click", () => $("retro").replaceChildren(...base.decisiones.map(verdict)));
  $("exportar").addEventListener("click", report);
  $("plano").addEventListener("click", (e) => {
    const seat = e.target.closest("[data-lugar]");
    if (seat) pick(Number(seat.dataset.lugar));
  });
  $("plano").addEventListener("keydown", (e) => {
    const seat = e.target.closest("[data-lugar]");
    if (seat && (e.key === "Enter" || e.key === " ")) {
      e.preventDefault();
      pick(Number(seat.dataset.lugar));
    }
  });
  fillScenarios();
})();
