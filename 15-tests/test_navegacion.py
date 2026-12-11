"""Ninguna página deja al lector sin salida: cadena completa de clases y pies de navegación."""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from build import FOOT_NAV, curriculum, pages_with_footer  # noqa: E402

PATH = ROOT / "01-learning-path"


def class_file(cid):
    return PATH / cid[:3] / f"{cid}.md"


def bar(path):
    return path.read_text(encoding="utf-8").rstrip().splitlines()[-1]


def targets(path, line):
    return [(path.parent / t.split("#")[0]).resolve() for t in re.findall(r"\]\(([^)]+)\)", line)]


class Navegacion(unittest.TestCase):
    def setUp(self):
        self.ids = list(curriculum()[0])

    def follow(self, start, word):
        """Recorre las clases pulsando el enlace indicado hasta que deje de existir."""
        seen, current = [start], class_file(start)
        while True:
            found = re.search(rf"\[(?:← )?{word}[^\]]*?: (B\d\d-C\d\d)[^\]]*\]\(([^)]+)\)", bar(current))
            if not found:
                return seen
            current = (current.parent / found.group(2)).resolve()
            self.assertTrue(current.exists(), found.group(2))
            self.assertNotIn(found.group(1), seen, "la navegación entra en un ciclo")
            seen.append(found.group(1))

    def test_siguiente_recorre_todas_las_clases_en_orden(self):
        self.assertEqual(self.follow(self.ids[0], "Siguiente"), self.ids)

    def test_anterior_recorre_todas_las_clases_al_reves(self):
        previous = r"(?:Anterior|Bloque anterior)"
        self.assertEqual(self.follow(self.ids[-1], previous), self.ids[::-1])

    def test_cada_clase_tiene_barra_arriba_y_abajo_con_salidas(self):
        exits = [PATH / "README.md", ROOT / "docs" / "RUTAS.md", ROOT / "README.md"]
        for cid in self.ids:
            path = class_file(cid)
            text = path.read_text(encoding="utf-8")
            line = bar(path)
            self.assertEqual(text.count(line), 2, cid)
            linked = targets(path, line)
            for page in [path.parent / "README.md", *exits]:
                self.assertIn(page.resolve(), linked, cid)

    def test_cada_bloque_enlaza_su_primera_clase_y_la_portada(self):
        for block in sorted(PATH.glob("B*")):
            linked = targets(block / "README.md", bar(block / "README.md"))
            self.assertIn((block / f"{block.name}-C01.md").resolve(), linked, block.name)
            self.assertIn((ROOT / "README.md").resolve(), linked, block.name)

    def test_las_demas_paginas_terminan_con_salida_a_la_portada(self):
        for path in pages_with_footer():
            rel = path.relative_to(ROOT).as_posix()
            self.assertIn(FOOT_NAV, path.read_text(encoding="utf-8"), rel)
            linked = targets(path, bar(path))
            self.assertIn((ROOT / "README.md").resolve(), linked, rel)
            for page in linked:
                self.assertTrue(page.exists(), f"{rel}: {page}")

    def test_los_enlaces_de_descarga_apuntan_a_pdf_que_existen(self):
        linked = set()
        for path in [ROOT / "README.md", *ROOT.glob("14-documents/*.md"), ROOT / "docs" / "pdf" / "README.md",
                     *PATH.glob("B*/README.md")]:
            linked |= set(re.findall(r"/releases/latest/download/([\w-]+)\.pdf", path.read_text(encoding="utf-8")))
        self.assertIn("programa-completo", linked)
        # Los PDF viven en la release, no en el repositorio: se comparan con el índice de lo generado.
        index = json.loads((ROOT / "docs" / "pdf" / "indice.json").read_text(encoding="utf-8"))
        self.assertEqual(linked, set(index))

    def test_las_paginas_de_descarga_explican_con_graficos(self):
        page = (ROOT / "docs" / "pdf" / "README.md").read_text(encoding="utf-8")
        images = re.findall(r"!\[[^\]]+\]\(([^)]+\.svg)\)", page)
        self.assertGreaterEqual(len(images), 32 + 4)
        for image in images:
            self.assertTrue((ROOT / "docs" / "pdf" / image).exists(), image)
        for block in sorted(PATH.glob("B*")):
            self.assertIn(f"### {block.name} — ", page)


if __name__ == "__main__":
    unittest.main()
