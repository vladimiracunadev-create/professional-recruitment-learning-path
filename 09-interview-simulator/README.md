# Simulador local

![Una sesión con el simulador](../docs/img/simulador.svg)

Desde la raíz del repositorio:

```bash
uv run python 09-interview-simulator/simulator.py --count 5
```

| Opción | Efecto | Valor inicial |
|---|---|---|
| `--count N` | cuántas preguntas salen del [banco](../05-question-bank/README.md) | 5 |
| `--seed N` | cambia la selección; el mismo número repite la sesión | 42 |
| `--list` | muestra las preguntas sin pedir respuestas | |

Cada pregunta trae una repregunta y una autoevaluación con la [rúbrica](../13-evaluation/README.md) de 0 a 35. No guarda
respuestas ni usa servicios externos.

## Modo de salas, protocolo y reuniones

![Recorrido por un escenario](../docs/img/atlas-recorrido.svg)

Interfaz visual: abre [`web/index.html`](web/index.html) en el navegador (funciona sin conexión) o usa la sección
«Simulador» del portal. Permite elegir sala, medidas, mesas, sillas y personas, ubicarte, decidir, comparar
alternativas y descargar un informe privado.

En la terminal:

```bash
uv run python 09-interview-simulator/simulator.py --espacios --nivel intermedio --count 3
```

```bash
uv run python 09-interview-simulator/simulator.py --escenario comision-01 --informe private/practica.md
```

## Motor de salas

`tools/espacios.py` recibe un JSON validado con [`esquema-escenario.json`](esquema-escenario.json), reparte mesas y
sillas de forma determinista, revisa límites, superposiciones, paso de la puerta, asientos duplicados y referencias,
y dibuja un SVG sin contenido activo. `web/motor.js` es su equivalente en el navegador.

| Parámetro | Qué define |
|---|---|
| `espacio.ancho`, `espacio.largo` | medidas en metros |
| `espacio.disposicion` | una de las [27 configuraciones](../docs/atlas/configuraciones.md) |
| `espacio.asientos`, `espacio.mesas` | sillas y mesas o puestos |
| `espacio.puerta`, `ventanas`, `elementos` | acceso, luz, pantalla, pizarra, cámara |
| `participantes` | rol y lugares, o posición de pie |
| `reservados`, `silla_de_ruedas`, `lineas_de_vision` | restricciones y apoyos |

```bash
uv run python tools/espacios.py 09-interview-simulator/escenarios/comision.json private/planos
```

Los planos son esquemas pedagógicos: no certifican arquitectura, evacuación ni accesibilidad.

<!-- navegación: pie -->
---

[← Laboratorio de evaluación](../08-assessment-laboratory/README.md) · [🗺️ Malla](../01-learning-path/README.md) · [🧭 Rutas](../docs/RUTAS.md) · [📖 Glosario](../docs/GLOSARIO.md) · [📐 Atlas](../docs/atlas/README.md) · [🏠 Portada](../README.md) · [Asistentes optativos →](../10-ai-agents/README.md)
