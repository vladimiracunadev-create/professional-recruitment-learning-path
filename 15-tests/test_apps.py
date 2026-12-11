"""Las aplicaciones esperan el mismo número de clases que la malla y enlazan a lo que se publica."""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "apps"))
import escritorio  # noqa: E402
from build import curriculum  # noqa: E402


class Aplicaciones(unittest.TestCase):
    def test_la_aplicacion_de_escritorio_exige_todas_las_clases(self):
        self.assertEqual(escritorio.CLASSES, len(curriculum()[0]))

    def test_la_pagina_enlaza_las_seis_descargas(self):
        text = (ROOT / "docs" / "APLICACIONES.md").read_text(encoding="utf-8")
        found = set(re.findall(r"releases/latest/download/(reclutamiento-[\w.-]+)\)", text))
        self.assertEqual(found, {f"reclutamiento-{n}" for n in (
            "windows-x64.exe", "linux-x64.tar.gz", "macos-arm64.tar.gz", "macos-x64.tar.gz",
            "android.apk", "portable.zip")})
        self.assertTrue((ROOT / "docs" / "img" / "aplicaciones.svg").exists())


if __name__ == "__main__":
    unittest.main()
