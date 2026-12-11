# Pruebas

![Antes de proponer un cambio](../docs/img/contribuir.svg)

| Comprueba | Detalle |
|---|---|
| Simulador | puntaje y rechazo de valores fuera de rango |
| Banco | 160 preguntas con identificador único |
| Malla | 395 clases, bloques consecutivos y cubiertos por etapas |
| Dosier | se crea completo, no pisa lo escrito y rechaza rutas externas |
| Diagramas | XML válido y ninguno repetido |
| Casos de decisión | la letra correcta no se adivina por posición |

```bash
uv run python -m unittest discover -s 15-tests
```

<!-- navegación: pie -->
---

[🗺️ Malla](../01-learning-path/README.md) · [🧭 Rutas](../docs/RUTAS.md) · [📖 Glosario](../docs/GLOSARIO.md) · [🏠 Portada](../README.md)
