# Guía de autoría de un bloque

Se aplica junto con el [estándar pedagógico](PEDAGOGICAL_STANDARD.md). Modelo de referencia: [B01-C01](../01-learning-path/B01/B01-C01.md).

## Archivos por clase
1. `01-learning-path/BNN/BNN-CNN.md`
2. `tools/specs/BNN-CNN.json` (diagrama)
3. Fuentes nuevas en `sources/extra/<tanda>.json`: `{"clave": {"cita": "...", "url": "..."}}`

## Estructura exacta de la clase
Primera línea `# BNN-CNN — Título`; luego `<!-- fuentes: clave1, clave2, clave3 -->` (mínimo tres claves registradas); línea **Nivel · Duración · Requisitos**. Después, en este orden, encabezados `##`: Propósito, Resultados de aprendizaje, Antes de empezar, Conceptos centrales, Modelo mental, Desarrollo, Ejemplo trabajado, Práctica y entregable, Errores frecuentes, Comprueba, Profundización: ..., Caso de decisión (ficticio), Límites.

No escribas la sección Fuentes, la navegación ni la imagen: se generan. Mínimo 3.000 palabras (apunta a 3.200–3.600).

## Calidad
- Español claro y natural, de básico a intermedio y avanzado, dentro de `## Desarrollo` con subsecciones `###`.
- Miradas de quien selecciona y de quien postula.
- Al menos dos ejemplos resueltos paso a paso, práctica en tres niveles, rúbrica, errores frecuentes y preguntas con respuesta en `<details>`.
- Sin relleno ni párrafos copiados entre clases. Enlaza lo ya explicado en vez de repetirlo.

## Veracidad
- No inventes cifras, hallazgos, citas ni artículos de ley.
- Usa claves únicas: antes de crear una, búscala en `sources/`; la misma clave no puede apuntar a otra obra.
- Verifica cada artículo nuevo en `https://api.crossref.org/works/<DOI>` antes de registrarlo. No envíes datos personales en la consulta.
- Atribuye a una fuente solo lo que sabes con seguridad que dice; lo demás es recomendación propia, sin atribuir.
- Normas: términos generales, fecha de referencia y remisión al texto oficial. La Ley 21.719 fue diferida al 15-10-2027 por la Ley 21.855.
- Casos y datos inventados van rotulados como ficticios. Sin datos personales. No reproduzcas tests ni claves.

## Diagrama
`{"titulo": "...", "forma": "flow|funnel|matrix|stairs|cycle", "items": [["Título corto", "Detalle de una frase"]], "ejes": ["horizontal", "vertical"]}`
`flow`, `funnel` y `stairs` admiten 3–5 elementos; `matrix` y `cycle`, exactamente 4; `ejes` solo en `matrix`. Títulos de hasta 18 caracteres y detalles de hasta 70.
