"""Publica los PDF de docs/pdf/ como archivos de la release de la versión actual.

Al publicarse la release, el flujo release-apps.yml le agrega las aplicaciones.

Los PDF no se guardan en el repositorio. Los enlaces usan releases/latest/download/, así que cada
release nueva debe llevar los 36 archivos: este script se niega a publicar si falta alguno.
Uso: uv run python tools/publish_pdf.py   (después de build_pdf.py; requiere gh con sesión iniciada)
"""
import json
import re
import subprocess
import sys

from build import ROOT

OUT = ROOT / "docs" / "pdf"


def main():
    names = json.loads((OUT / "indice.json").read_text(encoding="utf-8"))
    files = [OUT / f"{name}.pdf" for name in names]
    missing = [f.name for f in files if not f.exists()]
    if missing:
        sys.exit(f"Faltan PDF, genéralos con build_pdf.py: {', '.join(missing)}")
    version = re.search(r'(?m)^version = "([^"]+)"', (ROOT / "pyproject.toml").read_text(encoding="utf-8")).group(1)
    tag = f"v{version}"
    exists = subprocess.run(["gh", "release", "view", tag], cwd=ROOT, capture_output=True).returncode == 0
    paths = [str(f) for f in files]
    if exists:
        subprocess.run(["gh", "release", "upload", tag, *paths, "--clobber"], cwd=ROOT, check=True)
    else:
        notes = ("Aplicaciones sin conexión para Windows, Linux, macOS y Android, más un ZIP portable, y los PDF: "
                 "`programa-completo.pdf` reúne todo; el resto son la guía, el manual, el atlas y un archivo por "
                 "bloque. Las aplicaciones no están firmadas por una tienda: ver docs/APLICACIONES.md. "
                 "Material formativo sin revisión experta; contenido CC BY-NC-SA 4.0.")
        subprocess.run(["gh", "release", "create", tag, *paths, "--title", f"{tag} · Aplicaciones y PDF",
                        "--notes", notes, "--latest"], cwd=ROOT, check=True)
    print(f"{len(files)} PDF publicados en {tag}")


if __name__ == "__main__":
    main()
