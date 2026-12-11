# Contribuir

![Antes de proponer un cambio](docs/img/contribuir.svg)

## Licencias
Código: [MIT](LICENSE). Contenido educativo: [CC BY-NC-SA 4.0](LICENSE-CONTENT.md). Aporta solo material sobre el que tengas derechos.

## Reglas de contenido
Cumple el [estándar pedagógico](docs/PEDAGOGICAL_STANDARD.md): mínimo 3.000 palabras, diagrama SVG, fuentes registradas y ejemplos ficticios rotulados.

## Antes de proponer un cambio
```bash
python tools/build.py
python tools/validate.py
python -m unittest discover -s 15-tests
```
Los índices, `STATUS.md`, `CURRICULUM.md` y `SOURCES.md` se generan: no se editan a mano.

<!-- navegación: pie -->
---

[🗺️ Malla](01-learning-path/README.md) · [🧭 Rutas](docs/RUTAS.md) · [📖 Glosario](docs/GLOSARIO.md) · [🏠 Portada](README.md)
