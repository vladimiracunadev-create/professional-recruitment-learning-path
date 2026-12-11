# Guía de autoría de un bloque

Se aplica junto con el [estándar pedagógico](PEDAGOGICAL_STANDARD.md). Modelo de referencia: [B01-C01](../01-learning-path/B01/B01-C01.md).

![De dónde sale cada página](img/generacion.svg)

## Archivos por clase
1. `01-learning-path/BNN/BNN-CNN.md`
2. `01-learning-path/BNN/img/BNN-CNN.svg` (diagrama propio)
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
Cada clase lleva un SVG escrito a mano en `01-learning-path/BNN/img/BNN-CNN.svg`.
Dibuja lo que describe el campo `diagrama` de [la malla](../tools/malla.json): la forma sale del contenido, no de una plantilla.
Requisitos: `viewBox` de 900 de ancho, `<title>` descriptivo, fondo blanco, texto de 12 px o más (14 px en los mapas de bloque) que no se salga de su caja ni se superponga.

<!-- navegación: pie -->
---

[📂 Documentación](README.md) · [🗺️ Malla](../01-learning-path/README.md) · [🧭 Rutas](RUTAS.md) · [📖 Glosario](GLOSARIO.md) · [🏠 Portada](../README.md)
