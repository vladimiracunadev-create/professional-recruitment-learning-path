# Herramientas

![De dónde sale cada página](../docs/img/generacion.svg)

| Archivo | Función |
|---|---|
| [build.py](build.py) | genera índices, fuentes, navegación, glosario, rutas y cifras (`--check` en CI) |
| [validate.py](validate.py) | secciones, extensión, fuentes, diagramas, guías, enlaces y datos personales |
| [build_site.py](build_site.py) | portal estático en `site/` |
| [build_pdf.py](build_pdf.py) | PDF en `docs/pdf/` (usa Edge o Chrome); no se guardan en Git |
| [build_apps.py](build_apps.py) | ZIP portable, APK y ejecutables en `dist/`, con verificación del contenido |
| [publish_pdf.py](publish_pdf.py) | sube los PDF a la release de la versión actual |
| [dosier.py](dosier.py) | crea el dosier privado de una oferta y exporta sus informes a PDF, con copia en blanco y negro para imprimir |
| [malla.json](malla.json) | etapas, bloques y clases |
| [rutas.json](rutas.json) | recorridos por situación y rol |

<!-- navegación: pie -->
---

[🗺️ Malla](../01-learning-path/README.md) · [🧭 Rutas](../docs/RUTAS.md) · [📖 Glosario](../docs/GLOSARIO.md) · [🏠 Portada](../README.md)
