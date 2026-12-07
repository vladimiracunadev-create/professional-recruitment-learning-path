import importlib.util, pathlib, unittest, json, re
from collections import Counter
root=pathlib.Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("sim",root/"09-interview-simulator/simulator.py")
sim=importlib.util.module_from_spec(spec); spec.loader.exec_module(sim)
class Test(unittest.TestCase):
    def test_score(self): self.assertEqual(sim.score([5]*7),35)
    def test_invalid(self):
        with self.assertRaises(ValueError): sim.score([6]*7)
    def test_bank(self):
        b=json.loads((root/"05-question-bank/questions.json").read_text(encoding="utf-8")); self.assertEqual(len(b),160); self.assertEqual(len({q["id"] for q in b}),160)

class CurriculumTest(unittest.TestCase):
    """La malla y las clases generadas deben mantenerse coherentes."""
    def setUp(self):
        import sys; sys.path.insert(0,str(root/"tools"))
        import build; self.build=build
    def test_totals(self):
        rows,_=self.build.curriculum(); self.assertEqual(len(rows),395)
    def test_stages_cover_all_blocks(self):
        rows,_=self.build.curriculum()
        staged=[b for _,blocks in self.build.STAGES for b in blocks]
        self.assertEqual(sorted(staged),sorted({i.split("-")[0] for i in rows}))

    def test_blocks_are_consecutive_by_stage(self):
        """La numeración sigue el orden de las etapas, sin saltos."""
        staged=[int(b[1:]) for _,blocks in self.build.STAGES for b in blocks]
        self.assertEqual(staged,list(range(1,33)))


    def test_written_classes_belong_to_curriculum(self):
        rows,_=self.build.curriculum()
        written={p.stem for p in (root/"01-learning-path").glob("B*/B*-C*.md")}
        self.assertEqual(written-set(rows),set())


    def test_diagrams_are_valid_and_distinct(self):
        from xml.dom import minidom
        seen={}
        for path in (root/"01-learning-path").glob("B*/img/*.svg"):
            data=path.read_text(encoding="utf-8")
            minidom.parseString(data.encode("utf-8"))
            self.assertNotIn(data,seen,f"{path.name} repite {seen.get(data)}")
            seen[data]=path.name


class DecisionCaseTest(unittest.TestCase):
    """La opción correcta no debe adivinarse por su letra."""
    # Reconoce solo respuestas explícitas; las condicionales con otro formato no cuentan.
    ANSWER=re.compile(r"\*\*Resolución razonada[:.]\*\*\s+(?:[Ss]e\s+(?:elige|escoge)(?:\s+la)?(?:\s+opción)?\s+)?([A-D])\b(?=[.,:;]|\s+(?:es|si|como)\b)")

    def test_correct_letter_is_balanced(self):
        answers=Counter()
        for path in (root/"01-learning-path").glob("B*/B*-C*.md"):
            case=re.search(r"^## Caso de decisión.*?(?=^## |\Z)",path.read_text(encoding="utf-8"),re.M|re.S)
            found=self.ANSWER.search(case.group(0)) if case else None
            if found: answers[found.group(1)]+=1
        total=sum(answers.values())
        self.assertGreater(total,200,"se reconocen muy pocas respuestas: revisar el formato")
        for letter,count in answers.items():
            self.assertLessEqual(count/total,0.45,f"{letter} concentra {count} de {total}")


class DossierTest(unittest.TestCase):
    """El dosier privado se crea completo y no pisa lo que ya se escribió."""
    def test_create_is_complete_and_keeps_edits(self):
        import sys, tempfile; sys.path.insert(0,str(root/"tools"))
        import dosier
        with tempfile.TemporaryDirectory() as tmp:
            base=pathlib.Path(tmp)
            self.assertEqual(len(dosier.create("oferta-ficticia",base=base)),len(dosier.REPORTS))
            report=base/"oferta-ficticia"/"00-oferta-y-ajuste.md"
            report.write_text("mis notas",encoding="utf-8")
            self.assertEqual(dosier.create("oferta-ficticia",base=base),[])
            self.assertEqual(report.read_text(encoding="utf-8"),"mis notas")
    def test_rejects_paths(self):
        import sys; sys.path.insert(0,str(root/"tools"))
        import dosier
        with self.assertRaises(SystemExit): dosier.folder("../fuera")
