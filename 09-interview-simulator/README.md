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
