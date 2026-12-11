# Aplicaciones para usar sin conexión

El programa completo en tu equipo: las 449 clases con sus diagramas, el atlas, las guías, el glosario y el
simulador. No piden cuenta, no envían datos y no necesitan internet; solo los enlaces a fuentes externas y a los
[PDF](pdf/README.md) lo usan.

![Qué aplicación descargar según tu equipo](img/aplicaciones.svg)

| Equipo | Descarga | Cómo se abre |
|---|---|---|
| Windows 10 u 11 (64 bits) | [⬇️ reclutamiento-windows-x64.exe](https://github.com/vladimiracunadev-create/professional-recruitment-learning-path/releases/latest/download/reclutamiento-windows-x64.exe) | doble clic; abre el navegador y una ventana que se cierra para salir |
| Linux (64 bits) | [⬇️ reclutamiento-linux-x64.tar.gz](https://github.com/vladimiracunadev-create/professional-recruitment-learning-path/releases/latest/download/reclutamiento-linux-x64.tar.gz) | extraer y ejecutar `./reclutamiento` |
| Mac con chip Apple | [⬇️ reclutamiento-macos-arm64.tar.gz](https://github.com/vladimiracunadev-create/professional-recruitment-learning-path/releases/latest/download/reclutamiento-macos-arm64.tar.gz) | extraer, abrir `reclutamiento` y autorizarlo en *Privacidad y seguridad* |
| Mac con Intel | [⬇️ reclutamiento-macos-x64.tar.gz](https://github.com/vladimiracunadev-create/professional-recruitment-learning-path/releases/latest/download/reclutamiento-macos-x64.tar.gz) | igual que en Apple |
| Android 7 o posterior | [⬇️ reclutamiento-android.apk](https://github.com/vladimiracunadev-create/professional-recruitment-learning-path/releases/latest/download/reclutamiento-android.apk) | abrir el archivo y permitir la instalación desde esa fuente |
| Cualquier equipo con navegador | [⬇️ reclutamiento-portable.zip](https://github.com/vladimiracunadev-create/professional-recruitment-learning-path/releases/latest/download/reclutamiento-portable.zip) | extraer y abrir `index.html` |

Las sumas de comprobación están en [SHA256SUMS.txt](https://github.com/vladimiracunadev-create/professional-recruitment-learning-path/releases/latest/download/SHA256SUMS.txt).

## Avisos que verás al instalar

- **No están firmadas por Microsoft, Apple ni Google.** Windows puede mostrar «Windows protegió su PC»
  (*Más información → Ejecutar de todas formas*), macOS puede pedir autorizarla en *Privacidad y seguridad*, y
  Android pide permitir la instalación. Descárgalas solo desde la release de este repositorio.
- **Android:** el APK lleva una firma de prueba distinta en cada versión. Para actualizar hay que desinstalar la
  anterior; la aplicación no guarda datos, así que no se pierde nada.
- **iPhone y iPad:** no hay aplicación; usa el
  [portal web](https://vladimiracunadev-create.github.io/professional-recruitment-learning-path/).

## Cómo se generan

`tools/build_apps.py` empaqueta el portal y cuenta las clases dentro de cada archivo; el flujo
`.github/workflows/release-apps.yml` lo ejecuta en Windows, Linux y macOS al publicar una release.

```powershell
uv run --group site --group apps python tools/build_apps.py portable android
```

<!-- navegación: pie -->
---

[📂 Documentación](README.md) · [🗺️ Malla](../01-learning-path/README.md) · [🧭 Rutas](RUTAS.md) · [📖 Glosario](GLOSARIO.md) · [🏠 Portada](../README.md)
