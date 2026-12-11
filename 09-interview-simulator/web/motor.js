/* Motor de salas para el navegador. Es la versión equivalente de tools/espacios.py:
 * misma entrada, mismas sillas y mismos avisos (15-tests/test_espacios.py comprueba la paridad con Node).
 * Sin dependencias ni red. Los dibujos son esquemas pedagógicos, no planos. */
(function (global) {
  "use strict";
  const SEAT = 0.25, GAP = 0.75, MIN_SEATS_GAP = 0.5, WHEEL = 0.7;
  const ROLES = {
    postulante: ["P", "Postulante", "#2563eb"], evaluador: ["E", "Evaluador", "#7c3aed"],
    presidencia: ["PC", "Preside", "#6d28d9"], secretaria: ["S", "Secretaría / actas", "#a855f7"],
    moderador: ["M", "Moderación", "#d97706"], observador: ["O", "Observador", "#64748b"],
    anfitrion: ["H", "Anfitrión", "#0d9488"], acompanante: ["A", "Acompañante", "#db2777"],
    interprete: ["I", "Intérprete", "#ea580c"], colaborador: ["C", "Colega / equipo", "#0f766e"],
    jefatura: ["J", "Jefatura", "#4338ca"], autoridad: ["AU", "Autoridad", "#9f1239"],
    cliente: ["CL", "Contraparte / cliente", "#b45309"], asistente: ["R", "Recepción / apoyo", "#047857"],
    participante: ["N", "Participante", "#475569"],
  };
  const DISPOSICIONES = ["escritorio", "rectangular", "cuadrada", "redonda", "ovalada", "directorio", "u", "t", "l", "e",
    "herradura", "separadas", "enfrentadas", "angular", "contiguas", "circulo", "semicirculo", "auditorio",
    "aula", "recepcion", "cafeteria", "feria", "coworking", "videosala", "hibrida", "virtual", "libre"];
  const SIDES = ["arriba", "abajo", "izquierda", "derecha"];
  const ELEMENTS = { pantalla: "Pantalla", pizarra: "Pizarra", camara: "Cámara", proyector: "Proyector",
    mostrador: "Mostrador", agua: "Agua / café", percha: "Percha" };
  const PI = Math.PI;
  const r = (v) => Math.floor(v * 1000 + 0.5) / 1000 + 0;
  const rad = (d) => (d * PI) / 180;
  const seat = (x, y, tx, ty) => ({ x, y, a: Math.atan2(ty - y, tx - x) });
  const rect = (x, y, w, h, g = 0) => ({ forma: "rect", x, y, w, h, g });
  const ellipse = (cx, cy, rx, ry, g = 0) => ({ forma: "elipse", cx, cy, rx, ry, g });
  const split = (n, parts) => Array.from({ length: parts }, (_, i) => Math.floor(n / parts) + (i < n % parts ? 1 : 0));

  function lineSeats(n, x1, y1, x2, y2, dx, dy) {
    const out = [];
    for (let i = 0; i < n; i++) {
      const t = (i + 0.5) / n, x = x1 + (x2 - x1) * t, y = y1 + (y2 - y1) * t;
      out.push(seat(x, y, x + dx, y + dy));
    }
    return out;
  }

  function aroundEllipse(n, cx, cy, rx, ry, start = PI / 2) {
    const steps = 720, points = [];
    let total = 0;
    let previous = [cx + rx * Math.cos(start), cy + ry * Math.sin(start)];
    for (let i = 0; i <= steps; i++) {
      const a = start + (2 * PI * i) / steps;
      const p = [cx + rx * Math.cos(a), cy + ry * Math.sin(a)];
      total += Math.hypot(p[0] - previous[0], p[1] - previous[1]);
      points.push([total, p]);
      previous = p;
    }
    const out = [];
    let j = 0;
    for (let i = 0; i < n; i++) {
      const goal = (total * i) / n;
      while (points[j][0] < goal - 1e-9) j++;
      out.push(seat(points[j][1][0], points[j][1][1], cx, cy));
    }
    return out;
  }

  function layout(space) {
    const kind = space.disposicion, n = space.asientos, tables = space.mesas || 0;
    const w = space.ancho, h = space.largo, cx = w / 2, cy = h / 2, side = SEAT + 0.12;
    const mesas = [];
    let sillas = [];
    const add = (list) => { sillas = sillas.concat(list); };

    if (["rectangular", "directorio", "videosala", "hibrida"].includes(kind)) {
      const screen = kind === "videosala" || kind === "hibrida";
      let ends = screen ? 0 : (n >= 7 || (kind === "directorio" && n >= 3) ? 2 : 0);
      if (screen && n >= 7) ends = 1;
      const [top, bottom] = split(n - ends, 2);
      const tw = Math.max(1.4, top * GAP), th = kind === "directorio" ? 1.2 : 1.0;
      const x0 = cx - tw / 2, y0 = cy - th / 2;
      mesas.push(rect(x0, y0, tw, th));
      add(lineSeats(bottom, x0, y0 + th + side, x0 + tw, y0 + th + side, 0, -1));
      if (ends) sillas.push(seat(x0 - side, cy, cx, cy));
      add(lineSeats(top, x0, y0 - side, x0 + tw, y0 - side, 0, 1));
      if (ends === 2) sillas.push(seat(x0 + tw + side, cy, cx, cy));
    } else if (["enfrentadas", "contiguas", "angular"].includes(kind)) {
      if (kind === "contiguas") {
        const tw = Math.max(1.4, n * GAP);
        mesas.push(rect(cx - tw / 2, cy - 0.4, tw, 0.8));
        add(lineSeats(n, cx - tw / 2, cy + 0.4 + side, cx + tw / 2, cy + 0.4 + side, 0, -1));
      } else if (kind === "enfrentadas") {
        const [bottom, top] = split(n, 2);
        const tw = Math.max(1.2, bottom * GAP);
        mesas.push(rect(cx - tw / 2, cy - 0.45, tw, 0.9));
        add(lineSeats(bottom, cx - tw / 2, cy + 0.45 + side, cx + tw / 2, cy + 0.45 + side, 0, -1));
        add(lineSeats(top, cx - tw / 2, cy - 0.45 - side, cx + tw / 2, cy - 0.45 - side, 0, 1));
      } else {
        const [bottom, right] = split(n, 2);
        const s = Math.max(1.0, bottom * GAP);
        mesas.push(rect(cx - s / 2, cy - s / 2, s, s));
        add(lineSeats(bottom, cx - s / 2, cy + s / 2 + side, cx + s / 2, cy + s / 2 + side, 0, -1));
        add(lineSeats(right, cx + s / 2 + side, cy + s / 2, cx + s / 2 + side, cy - s / 2, -1, 0));
      }
    } else if (kind === "escritorio") {
      mesas.push(rect(cx - 0.8, cy - 0.4, 1.6, 0.8));
      sillas.push(seat(cx, cy - 0.4 - side, cx, cy));
      const front = n - 1;
      if (front) {
        const span = Math.max(1.4, front * GAP);
        add(lineSeats(front, cx - span / 2, cy + 0.4 + side, cx + span / 2, cy + 0.4 + side, 0, -1));
      }
    } else if (kind === "cuadrada") {
      const per = split(n, 4), s = Math.max(1.0, per[0] * GAP), x0 = cx - s / 2, y0 = cy - s / 2;
      mesas.push(rect(x0, y0, s, s));
      add(lineSeats(per[0], x0, y0 + s + side, x0 + s, y0 + s + side, 0, -1));
      add(lineSeats(per[1], x0 - side, y0 + s, x0 - side, y0, 1, 0));
      add(lineSeats(per[2], x0, y0 - side, x0 + s, y0 - side, 0, 1));
      add(lineSeats(per[3], x0 + s + side, y0, x0 + s + side, y0 + s, -1, 0));
    } else if (kind === "redonda") {
      const radius = Math.max(0.55, (n * GAP) / (2 * PI) - side);
      mesas.push(ellipse(cx, cy, radius, radius));
      add(aroundEllipse(n, cx, cy, radius + side, radius + side));
    } else if (kind === "ovalada") {
      const rx = Math.max(0.9, (n * GAP) / 5.1 - side), ry = Math.max(0.55, rx * 0.6);
      mesas.push(ellipse(cx, cy, rx, ry));
      add(aroundEllipse(n, cx, cy, rx + side, ry + side));
    } else if (kind === "u") {
      const [base, left, right] = split(n, 3);
      const bw = Math.max(2.4, base * GAP), arm = Math.max(1.6, left * GAP), d = 0.7;
      const x0 = cx - bw / 2, y0 = cy - (arm + d) / 2;
      mesas.push(rect(x0, y0 + arm, bw, d, 1), rect(x0, y0, d, arm, 1), rect(x0 + bw - d, y0, d, arm, 1));
      add(lineSeats(left, x0 - side, y0, x0 - side, y0 + arm, 1, 0));
      add(lineSeats(base, x0, y0 + arm + d + side, x0 + bw, y0 + arm + d + side, 0, -1));
      add(lineSeats(right, x0 + bw + side, y0 + arm, x0 + bw + side, y0, -1, 0));
    } else if (kind === "t") {
      const head = Math.max(1, Math.round(n / 3));
      const [left, right] = split(n - head, 2);
      const hw = Math.max(1.8, head * GAP), stem = Math.max(1.4, left * GAP), d = 0.8, y0 = cy - (stem + d) / 2;
      mesas.push(rect(cx - hw / 2, y0, hw, d, 1), rect(cx - d / 2, y0 + d, d, stem, 1));
      add(lineSeats(head, cx - hw / 2, y0 - side, cx + hw / 2, y0 - side, 0, 1));
      add(lineSeats(left, cx - d / 2 - side, y0 + d + 0.15, cx - d / 2 - side, y0 + d + stem + 0.15, 1, 0));
      add(lineSeats(right, cx + d / 2 + side, y0 + d + stem + 0.15, cx + d / 2 + side, y0 + d + 0.15, -1, 0));
    } else if (kind === "l") {
      const [a, b] = split(n, 2);
      const aw = Math.max(1.8, a * GAP), bh = Math.max(1.4, b * GAP), d = 0.8;
      const x0 = cx - aw / 2, y0 = cy - (bh + d) / 2;
      mesas.push(rect(x0, y0 + bh, aw, d, 1), rect(x0, y0, d, bh, 1));
      add(lineSeats(b, x0 - side, y0, x0 - side, y0 + bh, 1, 0));
      add(lineSeats(a, x0, y0 + bh + d + side, x0 + aw, y0 + bh + d + side, 0, -1));
    } else if (kind === "e") {
      const [spine, a1, a2, a3] = split(n, 4);
      const arm = Math.max(1.5, Math.max(a1, a2, a3) * GAP), d = 0.6, aisle = 1.5, sh = 3 * d + 2 * aisle;
      const x0 = cx - (d + arm) / 2, y0 = cy - sh / 2;
      mesas.push(rect(x0, y0, d, sh, 1));
      for (let i = 0; i < 3; i++) mesas.push(rect(x0 + d, y0 + i * (d + aisle), arm, d, 1));
      add(lineSeats(spine, x0 - side, y0, x0 - side, y0 + sh, 1, 0));
      [a1, a2, a3].forEach((count, i) => {
        const top = y0 + i * (d + aisle);
        if (i === 0) add(lineSeats(count, x0 + d + 0.15, top + d + side, x0 + d + arm + 0.15, top + d + side, 0, -1));
        else add(lineSeats(count, x0 + d + 0.15, top - side, x0 + d + arm + 0.15, top - side, 0, 1));
      });
    } else if (kind === "herradura") {
      const radius = Math.max(1.2, (n * GAP) / rad(260) - 0.3);
      mesas.push({ forma: "arco", cx, cy, r1: radius - 0.55, r2: radius, a1: -50, a2: 230, g: 0 });
      for (let i = 0; i < n; i++) {
        const ang = rad(-40 + (260 * (i + 0.5)) / n);
        sillas.push(seat(cx + (radius + side) * Math.cos(ang), cy + (radius + side) * Math.sin(ang), cx, cy));
      }
    } else if (kind === "separadas" || kind === "cafeteria") {
      const count = tables || Math.max(2, Math.ceil(n / 4));
      const cols = Math.min(Math.max(Math.ceil(Math.sqrt((count * w) / h)), 1), count);
      const rows = Math.ceil(count / cols), per = split(n, count);
      for (let i = 0; i < count; i++) {
        const tx = (w * ((i % cols) + 0.5)) / cols, ty = (h * (Math.floor(i / cols) + 0.5)) / rows;
        if (kind === "cafeteria") {
          const radius = 0.4;
          mesas.push(ellipse(tx, ty, radius, radius, i));
          if (per[i]) add(aroundEllipse(per[i], tx, ty, radius + side, radius + side));
        } else {
          mesas.push(rect(tx - 0.45, ty - 0.45, 0.9, 0.9, i));
          const spots = [[tx, ty + 0.45 + side], [tx, ty - 0.45 - side], [tx - 0.45 - side, ty], [tx + 0.45 + side, ty]];
          for (let k = 0; k < per[i]; k++) sillas.push(seat(spots[k % 4][0], spots[k % 4][1], tx, ty));
        }
      }
    } else if (kind === "coworking") {
      const count = tables || Math.max(1, Math.ceil(n / 4));
      const cols = Math.min(Math.max(Math.ceil(Math.sqrt((count * w) / h)), 1), count);
      const rows = Math.ceil(count / cols), per = split(n, count);
      for (let i = 0; i < count; i++) {
        const tx = (w * ((i % cols) + 0.5)) / cols, ty = (h * (Math.floor(i / cols) + 0.5)) / rows;
        const [low, high] = split(per[i], 2);
        const tw = Math.max(1.4, low * GAP);
        mesas.push(rect(tx - tw / 2, ty - 0.45, tw, 0.9, i));
        add(lineSeats(low, tx - tw / 2, ty + 0.45 + side, tx + tw / 2, ty + 0.45 + side, 0, -1));
        add(lineSeats(high, tx - tw / 2, ty - 0.45 - side, tx + tw / 2, ty - 0.45 - side, 0, 1));
      }
    } else if (kind === "circulo" || kind === "libre") {
      const radius = Math.max(0.8, (n * 0.85) / (2 * PI));
      add(aroundEllipse(n, cx, cy, radius, radius));
    } else if (kind === "semicirculo") {
      const radius = Math.max(1.2, (n * 0.8) / PI), yc = cy - radius / 2;
      for (let i = 0; i < n; i++) {
        const ang = (PI * (i + 0.5)) / n;
        sillas.push(seat(cx + radius * Math.cos(ang), yc + radius * Math.sin(ang), cx, yc));
      }
    } else if (kind === "auditorio") {
      sillas.push(seat(cx, 0.8, cx, cy));
      const rest = n - 1;
      const perSide = Math.max(1, Math.min(Math.trunc((w / 2 - 0.9) / 0.72), Math.ceil(rest / 2)));
      let done = 0, row = 0;
      while (done < rest) {
        const y = 2.2 + row * 0.9, xs = [];
        for (let k = perSide - 1; k >= 0; k--) xs.push(cx - 0.6 - 0.72 * k);
        for (let k = 0; k < perSide; k++) xs.push(cx + 0.6 + 0.72 * k);
        xs.slice(0, rest - done).forEach((x) => sillas.push(seat(x, y, x, 0)));
        done += Math.min(rest - done, xs.length);
        row++;
      }
    } else if (kind === "aula") {
      sillas.push(seat(cx, 0.8, cx, cy));
      const rest = n - 1;
      const cols = tables || Math.max(1, Math.min(Math.trunc(w / 2.1), Math.ceil(rest / 2)));
      const rows = Math.ceil(rest / (cols * 2));
      let done = 0;
      for (let row = 0; row < rows; row++) {
        for (let col = 0; col < cols; col++) {
          const tx = (w * (col + 0.5)) / cols, ty = 1.9 + row * 1.35;
          mesas.push(rect(tx - 0.75, ty, 1.5, 0.5, mesas.length));
          for (const dx of [-0.38, 0.38]) {
            if (done < rest) { sillas.push(seat(tx + dx, ty + 0.5 + side, tx + dx, 0)); done++; }
          }
        }
      }
    } else if (kind === "recepcion") {
      mesas.push(rect(cx - 1.0, 1.1, 2.0, 0.6));
      sillas.push(seat(cx, 1.1 - side, cx, cy));
      const [left, right] = split(n - 1, 2);
      add(lineSeats(left, 0.45, 2.1, 0.45, 2.1 + left * GAP, 1, 0));
      add(lineSeats(right, w - 0.45, 2.1, w - 0.45, 2.1 + right * GAP, -1, 0));
    } else if (kind === "feria") {
      const count = tables || 3, per = split(n, count);
      for (let i = 0; i < count; i++) {
        const tx = (w * (i + 0.5)) / count;
        mesas.push(rect(tx - 0.7, 0.9, 1.4, 0.6, i));
        if (per[i]) sillas.push(seat(tx, 0.9 - side, tx, h));
        const rest = per[i] - 1;
        if (rest > 0) {
          const span = Math.min(w / count - 0.1, rest * 0.75);
          add(lineSeats(rest, tx - span / 2, 2.1, tx + span / 2, 2.1, 0, -1));
        }
      }
    } else if (kind === "virtual") {
      const cols = Math.ceil(Math.sqrt(n)), rows = Math.ceil(n / cols);
      for (let i = 0; i < n; i++) {
        const x = (w * ((i % cols) + 0.5)) / cols, y = (h * (Math.floor(i / cols) + 0.5)) / rows;
        sillas.push(seat(x, y, x, h));
      }
    } else {
      throw new Error("disposición desconocida: " + kind);
    }
    for (const s of sillas) { s.x = r(s.x); s.y = r(s.y); s.a = r(s.a); }
    for (const m of mesas) {
      for (const key of ["x", "y", "w", "h", "cx", "cy", "rx", "ry", "r1", "r2"]) if (key in m) m[key] = r(m[key]);
    }
    return { mesas, sillas };
  }

  function doorZone(space) {
    const door = space.puerta;
    if (!door) return null;
    const size = door.ancho || 0.9, w = space.ancho, h = space.largo;
    const pos = door.pos === undefined ? 0.5 : door.pos, side = door.lado;
    if (side === "arriba" || side === "abajo") {
      const x = Math.min(Math.max(pos * w - size / 2, 0), w - size);
      return [x, side === "arriba" ? 0 : h - size, size, size];
    }
    const y = Math.min(Math.max(pos * h - size / 2, 0), h - size);
    return [side === "izquierda" ? 0 : w - size, y, size, size];
  }

  function insideTable(t, x, y, margin) {
    if (t.forma === "rect") {
      return Math.hypot(Math.max(t.x - x, 0, x - t.x - t.w), Math.max(t.y - y, 0, y - t.y - t.h)) < margin;
    }
    if (t.forma === "elipse") return ((x - t.cx) / (t.rx + margin)) ** 2 + ((y - t.cy) / (t.ry + margin)) ** 2 < 1;
    const d = Math.hypot(x - t.cx, y - t.cy);
    let ang = ((Math.atan2(y - t.cy, x - t.cx) * 180) / PI + 360) % 360;
    if (ang > t.a2) ang -= 360;
    return t.r1 - margin < d && d < t.r2 + margin && t.a1 <= ang && ang <= t.a2;
  }

  function box(t) {
    if (t.forma === "rect") return [t.x, t.y, t.x + t.w, t.y + t.h];
    const rx = t.rx === undefined ? t.r2 : t.rx, ry = t.ry === undefined ? t.r2 : t.ry;
    return [t.cx - rx, t.cy - ry, t.cx + rx, t.cy + ry];
  }

  function assignments(scene) {
    const taken = new Map(), errors = [], total = scene.espacio.asientos;
    for (const p of scene.participantes || []) {
      if (!ROLES[p.rol]) errors.push("rol desconocido: " + p.rol);
      if (!(p.asientos || []).length && !(p.de_pie || []).length) errors.push("participante sin posición: " + p.rol);
      for (const number of p.asientos || []) {
        if (number < 1 || number > total) errors.push("asiento inexistente: " + number);
        else if (taken.has(number)) errors.push("asiento duplicado: " + number);
        taken.set(number, p.rol);
      }
    }
    for (const key of ["reservados", "silla_de_ruedas"]) {
      for (const i of scene[key] || []) if (i < 1 || i > total) errors.push(key + ": asiento inexistente: " + i);
    }
    return { taken, errors };
  }

  function checkGeometry(scene) {
    const space = scene.espacio;
    if (!DISPOSICIONES.includes(space.disposicion)) return ["disposición desconocida: " + space.disposicion];
    const plan = layout(space), { errors } = assignments(scene);
    const w = space.ancho, h = space.largo, chairs = plan.sillas;
    if (chairs.length !== space.asientos) {
      errors.push(`la disposición genera ${chairs.length} sillas y se pidieron ${space.asientos}`);
    }
    const zone = space.disposicion === "virtual" ? null : doorZone(space);
    chairs.forEach((s, index) => {
      const i = index + 1;
      if (!(s.x >= SEAT && s.x <= w - SEAT && s.y >= SEAT && s.y <= h - SEAT)) errors.push(`silla ${i} fuera de la sala`);
      for (let j = i; j < chairs.length; j++) {
        if (Math.hypot(s.x - chairs[j].x, s.y - chairs[j].y) < MIN_SEATS_GAP) errors.push(`sillas ${i} y ${j + 1} superpuestas`);
      }
      if (plan.mesas.some((m) => insideTable(m, s.x, s.y, 0.2))) errors.push(`silla ${i} dentro de una mesa`);
      if (zone && zone[0] < s.x && s.x < zone[0] + zone[2] && zone[1] < s.y && s.y < zone[1] + zone[3]) {
        errors.push(`circulación obstruida: silla ${i} en el paso de la puerta`);
      }
    });
    for (const number of scene.silla_de_ruedas || []) {
      if (number < 1 || number > chairs.length) continue;
      const a = chairs[number - 1];
      chairs.forEach((b, j) => {
        if (j + 1 !== number && Math.hypot(a.x - b.x, a.y - b.y) < WHEEL) {
          errors.push(`poco espacio junto al lugar ${number} para silla de ruedas`);
        }
      });
    }
    plan.mesas.forEach((m, i) => {
      const [x1, y1, x2, y2] = box(m);
      if (x1 < 0 || y1 < 0 || x2 > w || y2 > h) errors.push(`mesa ${i + 1} fuera de la sala`);
      if (zone && x1 < zone[0] + zone[2] && x2 > zone[0] && y1 < zone[1] + zone[3] && y2 > zone[1]) {
        errors.push(`circulación obstruida: mesa ${i + 1} en el paso de la puerta`);
      }
      for (let j = i + 1; j < plan.mesas.length; j++) {
        if (plan.mesas[j].g !== m.g) {
          const [a1, b1, a2, b2] = box(plan.mesas[j]);
          if (x1 < a2 && x2 > a1 && y1 < b2 && y2 > b1) errors.push(`mesas ${i + 1} y ${j + 1} superpuestas`);
        }
      }
    });
    for (const p of scene.participantes || []) {
      for (const [x, y] of p.de_pie || []) {
        if (!(x >= SEAT && x <= w - SEAT && y >= SEAT && y <= h - SEAT)) errors.push(`${p.rol} de pie fuera de la sala`);
        else if (plan.mesas.some((m) => insideTable(m, x, y, 0.15))) errors.push(`${p.rol} de pie sobre una mesa`);
      }
    }
    return errors;
  }

  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#x27;" }[c]));
  const num = (v) => { const t = v.toFixed(1); return t.endsWith(".0") ? t.slice(0, -2) : t; };

  function describe(scene) {
    const space = scene.espacio, { taken } = assignments(scene), byRole = new Map();
    [...taken.keys()].sort((a, b) => a - b).forEach((n) => {
      const role = taken.get(n);
      byRole.set(role, (byRole.get(role) || []).concat(n));
    });
    const parts = [`Espacio de ${space.ancho} por ${space.largo} metros, disposición ${space.disposicion}, ${space.asientos} lugares.`];
    for (const [role, nums] of byRole) parts.push(`${ROLES[role][1]} en ${nums.join(", ")}.`);
    const free = [];
    for (let i = 1; i <= space.asientos; i++) if (!taken.has(i) && !(scene.reservados || []).includes(i)) free.push(i);
    if (free.length) parts.push(`Libres: ${free.join(", ")}.`);
    if (space.puerta && space.disposicion !== "virtual") parts.push(`Puerta en el muro de ${space.puerta.lado}.`);
    return parts.join(" ");
  }

  /* Dibujo para la pantalla. Cada lugar es un grupo con data-lugar para poder elegirlo. */
  function render(scene, marks = {}) {
    const space = scene.espacio, plan = layout(space), { taken } = assignments(scene);
    const w = space.ancho, h = space.largo, k = Math.min(620 / w, 500 / h), ox = 20, oy = 20;
    const width = Math.round(w * k + 40), height = Math.round(h * k + 60);
    const px = (x) => num(ox + x * k), py = (y) => num(oy + y * k);
    const virtual = space.disposicion === "virtual";
    const out = [`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${width} ${height}" role="group" aria-label="${esc(describe(scene))}">`,
      `<rect class="sala" x="${ox}" y="${oy}" width="${num(w * k)}" height="${num(h * k)}" stroke-width="2"/>`];
    const zone = virtual ? null : doorZone(space);
    if (zone) {
      const [x, y, size] = zone;
      out.push(`<rect class="paso" x="${px(x)}" y="${py(y)}" width="${num(size * k)}" height="${num(size * k)}" stroke-dasharray="4 3"/>`,
        `<text class="txt" x="${px(x + size / 2)}" y="${py(y + size / 2)}" font-size="13" text-anchor="middle" dominant-baseline="middle">puerta</text>`);
    }
    for (const side of space.ventanas || []) {
      const [x1, y1, x2, y2] = { arriba: [0.25, 0, 0.75, 0], abajo: [0.25, 1, 0.75, 1], izquierda: [0, 0.25, 0, 0.75], derecha: [1, 0.25, 1, 0.75] }[side];
      out.push(`<line x1="${px(x1 * w)}" y1="${py(y1 * h)}" x2="${px(x2 * w)}" y2="${py(y2 * h)}" stroke="#38bdf8" stroke-width="7"><title>Ventana</title></line>`);
    }
    for (const item of space.elementos || []) {
      const horizontal = item.lado === "arriba" || item.lado === "abajo";
      const x = horizontal ? w * k / 2 - 55 : (item.lado === "izquierda" ? 3 : w * k - 21);
      const y = horizontal ? (item.lado === "arriba" ? 3 : h * k - 21) : h * k / 2 - 55;
      const bw = horizontal ? 110 : 18, bh = horizontal ? 18 : 110, tx = ox + x + bw / 2, ty = oy + y + bh / 2;
      out.push(`<rect class="elem" x="${num(ox + x)}" y="${num(oy + y)}" width="${bw}" height="${bh}" rx="3"/>`,
        `<text class="txt" x="${num(tx)}" y="${num(ty)}" font-size="12" text-anchor="middle" dominant-baseline="middle"${horizontal ? "" : ` transform="rotate(-90 ${num(tx)} ${num(ty)})"`}>${ELEMENTS[item.tipo]}</text>`);
    }
    for (const m of plan.mesas) {
      if (m.forma === "rect") out.push(`<rect class="mesa" x="${px(m.x)}" y="${py(m.y)}" width="${num(m.w * k)}" height="${num(m.h * k)}" rx="4"/>`);
      else if (m.forma === "elipse") out.push(`<ellipse class="mesa" cx="${px(m.cx)}" cy="${py(m.cy)}" rx="${num(m.rx * k)}" ry="${num(m.ry * k)}"/>`);
      else {
        const point = (radius, deg) => `${px(m.cx + radius * Math.cos(rad(deg)))} ${py(m.cy + radius * Math.sin(rad(deg)))}`;
        out.push(`<path class="mesa" d="M${point(m.r2, m.a1)} A${num(m.r2 * k)} ${num(m.r2 * k)} 0 1 1 ${point(m.r2, m.a2)} L${point(m.r1, m.a2)} A${num(m.r1 * k)} ${num(m.r1 * k)} 0 1 0 ${point(m.r1, m.a1)} Z"/>`);
      }
    }
    const radius = Math.min(SEAT * k, 24);
    plan.sillas.forEach((s, index) => {
      const i = index + 1, role = taken.get(i), reserved = (scene.reservados || []).includes(i);
      const name = role ? ROLES[role][1] : reserved ? "Reservado" : "Libre";
      const mine = marks.yo === i, other = marks.interlocutor === i;
      const label = `Lugar ${i}: ${name}${mine ? " (tú)" : ""}${other ? " (interlocutor)" : ""}`;
      const paint = role ? `fill="${ROLES[role][2]}" stroke="#0f172a"` : 'class="libre"';
      const group = [];
      if (!virtual) {
        const pt = (a, d) => `${num(ox + s.x * k + Math.cos(a) * d)},${num(oy + s.y * k + Math.sin(a) * d)}`;
        group.push(`<polygon class="sub" points="${pt(s.a, radius + 9)} ${pt(s.a + 0.45, radius)} ${pt(s.a - 0.45, radius)}"/>`);
      }
      if (virtual) {
        const bw = w * k / Math.ceil(Math.sqrt(space.asientos)) - 16;
        group.push(`<rect ${paint} x="${num(ox + s.x * k - bw / 2)}" y="${num(oy + s.y * k - radius * 1.5)}" width="${num(bw)}" height="${num(radius * 3)}" rx="8" stroke-width="1.5"/>`);
      } else {
        group.push(`<circle ${paint} cx="${px(s.x)}" cy="${py(s.y)}" r="${num(radius)}" stroke-width="1.5"${reserved ? ' stroke-dasharray="4 3"' : ""}/>`);
      }
      if ((scene.silla_de_ruedas || []).includes(i)) {
        group.push(`<circle fill="none" stroke="#0891b2" stroke-width="3" stroke-dasharray="6 4" cx="${px(s.x)}" cy="${py(s.y)}" r="${num(radius + 6)}"/>`);
      }
      if (mine || other) group.push(`<circle fill="none" stroke="${mine ? "#16a34a" : "#dc2626"}" stroke-width="4" cx="${px(s.x)}" cy="${py(s.y)}" r="${num(radius + 11)}"/>`);
      const symbol = role ? ROLES[role][0] : reserved ? "res" : "";
      group.push(`<text ${role ? 'fill="#ffffff"' : 'class="txt"'} x="${px(s.x)}" y="${py(s.y)}" font-size="12" font-weight="700" text-anchor="middle" dominant-baseline="central">${`${symbol} ${i}`.trim()}</text>`);
      out.push(`<g class="lugar" data-lugar="${i}" tabindex="0" role="button" aria-label="${esc(label)}"><title>${esc(label)}</title>${group.join("")}</g>`);
    });
    for (const p of scene.participantes || []) {
      for (const [x, y] of p.de_pie || []) {
        const [symbol, name, color] = ROLES[p.rol];
        out.push(`<g><title>${esc(name)} (de pie)</title><rect fill="${color}" x="${num(ox + x * k - radius)}" y="${num(oy + y * k - radius)}" width="${num(radius * 2)}" height="${num(radius * 2)}" rx="3"/><text fill="#ffffff" x="${px(x)}" y="${py(y)}" font-size="12" font-weight="700" text-anchor="middle" dominant-baseline="central">${symbol}</text></g>`);
      }
    }
    const by = oy + h * k + 18;
    if (!virtual) out.push(`<path class="linea" d="M${ox} ${num(by)}h${num(k)}M${ox} ${num(by - 5)}v10M${num(ox + k)} ${num(by - 5)}v10" fill="none" stroke-width="2"/><text class="sub" x="${num(ox + k + 8)}" y="${num(by + 4)}" font-size="12">1 m</text>`);
    out.push("</svg>");
    return out.join("");
  }

  const Motor = { ROLES, DISPOSICIONES, SIDES, layout, checkGeometry, assignments, describe, render, doorZone };
  if (typeof module !== "undefined" && module.exports) module.exports = Motor;
  else global.Motor = Motor;
})(typeof window !== "undefined" ? window : globalThis);
