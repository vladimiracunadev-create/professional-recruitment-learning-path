"""Motor de salas, biblioteca de escenarios, simulador web e integración."""
import copy
import importlib.util
import json
import pathlib
import re
import shutil
import subprocess
import sys
import unittest
from xml.dom import minidom

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import atlas  # noqa: E402
import build  # noqa: E402
import espacios  # noqa: E402

SIM = ROOT / "09-interview-simulator"
WEB = SIM / "web"


def scene(layout="rectangular", seats=6, width=9, length=8, **extra):
    data = {"titulo": "Prueba", "participantes": [{"rol": "postulante", "asientos": [1]}],
            "espacio": {"ancho": width, "largo": length, "disposicion": layout, "asientos": seats,
                        "puerta": {"lado": "abajo", "pos": 0.95}}}
    data.update(extra)
    return data


class EngineTest(unittest.TestCase):
    def test_every_layout_with_variable_people(self):
        for layout in espacios.DISPOSICIONES:
            for seats in (1, 2, 3, 5, 7, 10, 12):
                with self.subTest(layout=layout, seats=seats):
                    data = scene(layout, seats, 11, 10)
                    self.assertEqual(espacios.check_geometry(data), [])
                    self.assertEqual(len(espacios.layout(data["espacio"])["sillas"]), seats)

    def test_deterministic(self):
        self.assertEqual(espacios.render(scene("herradura", 9)), espacios.render(scene("herradura", 9)))

    def test_detects_problems(self):
        cases = {
            "fuera de la sala": scene("rectangular", 20, 4, 4),
            "asiento duplicado": scene(participantes=[{"rol": "postulante", "asientos": [1]}, {"rol": "evaluador", "asientos": [1]}]),
            "asiento inexistente": scene(participantes=[{"rol": "postulante", "asientos": [9]}]),
            "participante sin posición": scene(participantes=[{"rol": "postulante"}]),
            "rol desconocido": scene(participantes=[{"rol": "mago", "asientos": [1]}]),
            "circulación obstruida": scene("recepcion", 9, 4, 4.5, espacio={
                "ancho": 4, "largo": 4.5, "disposicion": "recepcion", "asientos": 9, "puerta": {"lado": "izquierda", "pos": 0.7}}),
            "sobre una mesa": scene(participantes=[{"rol": "moderador", "de_pie": [[4.5, 4]]}]),
        }
        for message, data in cases.items():
            with self.subTest(message=message):
                self.assertTrue(any(message in e for e in espacios.check_geometry(data)), espacios.check_geometry(data))

    def test_schema_rejects_invalid(self):
        schema = json.loads(espacios.SPEC.read_text(encoding="utf-8"))
        good = copy.deepcopy(atlas.scenarios()[0])
        self.assertEqual(espacios.check_schema(good, schema), [])
        bad = dict(good, nivel="experto", sorpresa=1)
        del bad["situacion"]
        errors = " ".join(espacios.check_schema(bad, schema))
        for word in ("experto", "sorpresa", "situacion"):
            self.assertIn(word, errors)

    def test_text_is_escaped_and_active_content_detected(self):
        data = scene()
        data["titulo"] = '<script>alert(1)</script>" onload="x'
        svg = espacios.render(data)
        minidom.parseString(svg.encode("utf-8"))
        self.assertNotIn("<script", svg)
        for bad in ("<svg><script/></svg>", '<svg onload="a()"/>', "<svg><foreignObject/></svg>",
                    '<svg><a href="https://x.test"/></svg>', '<svg><image href="a.png"/></svg>',
                    "<svg><style>@import url(x)</style></svg>"):
            self.assertTrue(espacios.unsafe_svg(bad), bad)


class LibraryTest(unittest.TestCase):
    scenes = atlas.scenarios()

    def test_size_and_unique_ids(self):
        self.assertEqual(len(self.scenes), 121)
        self.assertEqual(len({s["id"] for s in self.scenes}), len(self.scenes))
        self.assertEqual(len({s["titulo"] for s in self.scenes}), len(self.scenes))
        self.assertEqual(len({s["situacion"] for s in self.scenes}), len(self.scenes))
        self.assertEqual({s["categoria"] for s in self.scenes}, set(atlas.CATEGORIES))
        self.assertEqual({s["nivel"] for s in self.scenes}, set(atlas.LEVELS))

    def test_every_scenario_is_valid(self):
        schema = json.loads(espacios.SPEC.read_text(encoding="utf-8"))
        sources = build.bibliography()["fuentes"]
        rows, _ = build.curriculum()
        criteria = {c["id"] for c in atlas.rubric()["criterios"]}
        for s in self.scenes:
            with self.subTest(s["id"]):
                self.assertEqual(espacios.check(s, schema), [])
                self.assertEqual([k for k in s["fuentes"] if k not in sources], [])
                self.assertEqual([c for c in s["clases"] if c not in rows], [])
                self.assertLessEqual(set(s["rubrica"]), criteria)
                self.assertTrue(any(d["valoracion"] == "recomendable" for d in s["decisiones"]))

    def test_most_scenarios_accept_more_than_one_answer(self):
        several = sum(sum(d["valoracion"] != "desaconsejable" for d in s["decisiones"]) >= 2 for s in self.scenes)
        self.assertGreaterEqual(several / len(self.scenes), 0.9)

    def test_atlas_has_no_orphan_drawings(self):
        expected = {s["id"] for s in self.scenes} | {f"disp-{d}" for d in espacios.DISPOSICIONES}
        self.assertEqual({p.stem for p in (atlas.ATLAS / "img").glob("*.svg")}, expected)
        self.assertEqual(set(atlas.LAYOUTS), set(espacios.DISPOSICIONES))

    def test_all_published_svg_are_safe(self):
        for path in [*ROOT.glob("01-learning-path/*/img/*.svg"), *ROOT.glob("docs/**/*.svg")]:
            with self.subTest(path.name):
                text = path.read_text(encoding="utf-8")
                minidom.parseString(text.encode("utf-8"))
                self.assertEqual(espacios.unsafe_svg(text), [])
                self.assertIn("<title", text)


class WebTest(unittest.TestCase):
    def read(self, name):
        return (WEB / name).read_text(encoding="utf-8")

    def test_works_offline(self):
        for name in ("index.html", "app.js", "motor.js", "estilos.css"):
            text = self.read(name).replace("http://www.w3.org/2000/svg", "")
            self.assertNotRegex(text, r"https?://|fetch\(|XMLHttpRequest|localStorage|sendBeacon", name)

    def test_accessibility_basics(self):
        page = self.read("index.html")
        self.assertIn('<html lang="es">', page)
        self.assertIn('name="viewport"', page)
        self.assertIn("aria-live", page)
        self.assertIn('href="#principal"', page)
        for control in re.findall(r"<(?:input|select|textarea)[^>]*>", page):
            at = page.index(control)
            self.assertGreater(page.rfind("<label", 0, at), page.rfind("</label>", 0, at), control)
        self.assertIn('e.key === "Enter"', self.read("app.js"))

    def test_ids_used_by_the_script_exist(self):
        page, script = self.read("index.html"), self.read("app.js")
        ids = set(re.findall(r'id="([^"]+)"', page))
        used = set(re.findall(r'\$\("([a-z][a-z-]*)"\)', script))
        self.assertEqual({u for u in used if not u.endswith("-")} - ids, set())

    @unittest.skipUnless(shutil.which("node"), "sin Node.js no se comprueba la paridad")
    def test_browser_engine_matches_python(self):
        cases = atlas.scenarios() + [scene(d, n, 11, 10) for d in espacios.DISPOSICIONES for n in (1, 4, 9)]
        cases += [scene("rectangular", 20, 4, 4)]
        script = ("const M=require(process.argv[1]);let t='';process.stdin.on('data',d=>t+=d).on('end',()=>"
                  "console.log(JSON.stringify(JSON.parse(t).map(s=>({plan:M.layout(s.espacio),errors:M.checkGeometry(s),"
                  "svg:M.render(s).length>0})))))")
        result = subprocess.run(["node", "-e", script, str(WEB / "motor.js")], input=json.dumps(cases),
                                capture_output=True, text=True, encoding="utf-8", check=True)
        for data, other in zip(cases, json.loads(result.stdout)):
            plan = espacios.layout(data["espacio"])
            with self.subTest(data.get("id", data["espacio"]["disposicion"])):
                self.assertEqual(len(plan["sillas"]), len(other["plan"]["sillas"]))
                for a, b in zip(plan["sillas"], other["plan"]["sillas"]):
                    for key in "xya":
                        self.assertAlmostEqual(a[key], b[key], delta=0.002)
                self.assertEqual(espacios.check_geometry(data), other["errors"])


class IntegrationTest(unittest.TestCase):
    def test_terminal_practice_and_report(self):
        spec = importlib.util.spec_from_file_location("sim2", SIM / "simulator.py")
        sim = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(sim)
        answers = iter(["9", "1", "Mi frase de práctica"])
        report = sim.practise_space(sim.scenarios()[0], ask=lambda _: next(answers), say=lambda *_: None)
        self.assertIn("Mi frase de práctica", "\n".join(report))

    def test_new_classes_reached_from_scenarios_and_guides(self):
        linked = {c for s in atlas.scenarios() for c in s["clases"]}
        for path in (ROOT / "docs" / "guias").glob("*.md"):
            linked |= set(re.findall(r"(B\d\d-C\d\d)\.md", path.read_text(encoding="utf-8")))
        for required in ("B08-C12", "B10-C15", "B11-C15", "B18-C17", "B27-C12", "B32-C15"):
            self.assertIn(required, linked)

    def test_guides_and_agent_exist(self):
        # build_pdf necesita el paquete markdown, que la CI de verificación no instala: se lee como texto.
        source = (ROOT / "tools" / "build_pdf.py").read_text(encoding="utf-8")
        names = re.findall(r'"([^"]+)"', re.search(r"GUIDES = \[(.*?)\]", source, re.S).group(1))
        self.assertEqual(len(names), 8)
        for name in names:
            self.assertTrue((ROOT / "docs" / "guias" / f"{name}.md").exists(), name)
        self.assertTrue((ROOT / "10-ai-agents" / "professional-etiquette-meeting-coach.md").exists())
        self.assertEqual(len(list((ROOT / "11-skills").glob("*/SKILL.md"))), 11)


if __name__ == "__main__":
    unittest.main()
