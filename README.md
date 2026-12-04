<div align="center">

# 🎯 Professional Recruitment Learning Path

## **26 bloques · 263 clases · de entender un proceso de selección a decidir, negociar e incorporarte**

**Programa abierto en español sobre selección de personas, entrevistas por competencias y comunicación de evidencia profesional.**

[![CI](https://github.com/vladimiracunadev-create/professional-recruitment-learning-path/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/vladimiracunadev-create/professional-recruitment-learning-path/actions/workflows/ci.yml)
[![Pages](https://github.com/vladimiracunadev-create/professional-recruitment-learning-path/actions/workflows/pages.yml/badge.svg?branch=main)](https://vladimiracunadev-create.github.io/professional-recruitment-learning-path/)

[![Versión](https://img.shields.io/badge/versión-0.2.0-e67e22?style=for-the-badge)](CHANGELOG.md)
[![Malla](https://img.shields.io/badge/malla-263%20clases-7c5cff?style=for-the-badge)](01-learning-path/README.md)
[![Desarrolladas](https://img.shields.io/badge/desarrolladas-253-2e8b57?style=for-the-badge)](STATUS.md)
[![Idioma](https://img.shields.io/badge/idioma-español-1f6feb?style=for-the-badge)](README.md)
[![Código](https://img.shields.io/badge/código-MIT-3fb950?style=for-the-badge)](LICENSE)
[![Contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-7c5cff?style=for-the-badge)](LICENSE-CONTENT.md)

[🌐 Portal](https://vladimiracunadev-create.github.io/professional-recruitment-learning-path/) ·
[📚 Malla](01-learning-path/README.md) ·
[📋 Todas las clases](CURRICULUM.md) ·
[🔗 Fuentes](SOURCES.md) ·
[👥 Roles](docs/ROLES_Y_PROFESIONALES.md) ·
[⚖️ Alcance y ética](docs/ETHICS_AND_LIMITATIONS.md) ·
[🧭 Navegación](docs/NAVIGATION.md) ·
[▶️ Primera clase](01-learning-path/B01/B01-C01.md) ·
[🎓 Estándar pedagógico](docs/PEDAGOGICAL_STANDARD.md) ·
[📊 Estado](STATUS.md) ·
[🗺️ Hoja de ruta](ROADMAP.md)

</div>

---

> [!IMPORTANT]
> Material formativo. No es asesoría legal ni una herramienta para decidir contrataciones, y no concede certificación. Los ejemplos son ficticios.

> [!NOTE]
> **En construcción.** Desarrollados: B01, B02, B03, B04, B05, B06, B07, B08, B09, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25 (253 clases, 1,057,253 palabras). El resto es itinerario: tema y objetivo, sin desarrollo todavía.

## Qué sí y qué no
| Sí | No |
|---|---|
| Entender la selección desde ambos lados | Asesoría legal, psicológica o laboral |
| Practicar con evidencia real y honesta | Inventar experiencia o engañar filtros |
| Fuentes registradas y ejemplos ficticios | Tests reales, claves o preguntas filtradas |
| Estudio abierto no comercial | Certificación o promesa de empleo |

## Cómo evoluciona
```mermaid
flowchart LR
  E1[Comprender el sistema] --> E2[Ordenar evidencia] --> E3[Responder y comunicar]
  E3 --> E4[Demostrar] --> E5[Contextos y derechos] --> E6[Decidir, ingresar y evolucionar]
```

## Qué trae cada clase desarrollada
Propósito, resultados observables, recuperación previa, conceptos, modelo mental, desarrollo de básico a avanzado, ejemplo trabajado, práctica con rúbrica, errores frecuentes, comprobación, profundización, caso de decisión, límites y fuentes. La CI comprueba que esas secciones existan; la exactitud conceptual requiere revisión humana.

## Comenzar
1. Lee [B01-C01](01-learning-path/B01/B01-C01.md).
2. Revisa los [métodos de respuesta](03-interview-methodologies/README.md).
3. Practica con el simulador:

```bash
uv run python 09-interview-simulator/simulator.py --count 5
```

## Verificar el repositorio
```bash
uv run python -m unittest discover -s 15-tests
uv run python tools/build.py --check
uv run python tools/validate.py
uv run --group site python tools/build_site.py
```

## Privacidad
No subas currículos, datos de terceros, pruebas de selección ni información laboral confidencial. `private/` está excluido de Git.

## Licencia
| Material | Licencia o régimen |
|---|---|
| Código, simulador, pruebas y workflows | [MIT](LICENSE) |
| Currículo, clases, diagramas, plantillas y guías | [CC BY-NC-SA 4.0](LICENSE-CONTENT.md) |
| Normas y publicaciones citadas | [Régimen de cada titular](THIRD_PARTY_NOTICES.md) |
| Nombres e identificadores | [Marcas](TRADEMARKS.md) |

Usos comerciales: [condiciones](docs/COMMERCIAL_USE.md). [Contribuir](CONTRIBUTING.md) · [Seguridad](SECURITY.md) · [Conducta](CODE_OF_CONDUCT.md)
