import importlib.util, pathlib, unittest, json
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
        rows,_=self.build.curriculum(); self.assertEqual(len(rows),263)
    def test_stages_cover_all_blocks(self):
        rows,_=self.build.curriculum()
        staged=[b for _,blocks in self.build.STAGES for b in blocks]
        self.assertEqual(sorted(staged),sorted({i.split("-")[0] for i in rows}))

    def test_blocks_are_consecutive_by_stage(self):
        """La numeración sigue el orden de las etapas, sin saltos."""
        staged=[int(b[1:]) for _,blocks in self.build.STAGES for b in blocks]
        self.assertEqual(staged,list(range(1,27)))
