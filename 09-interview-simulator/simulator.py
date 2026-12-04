"""Simulador local de práctica, sin dependencias externas."""
import argparse, json, random
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
CRITERIA = ["Pertinencia", "Situación concreta", "Responsabilidad personal", "Acciones", "Resultado verificable", "Claridad", "Aprendizaje"]
def score(values):
    if len(values) != len(CRITERIA) or any(not isinstance(v,int) or not 0 <= v <= 5 for v in values):
        raise ValueError("Se requieren siete enteros entre 0 y 5")
    return sum(values)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--count",type=int,default=5)
    p.add_argument("--seed",type=int,default=42)
    p.add_argument("--list",action="store_true",help="Mostrar preguntas sin registrar respuestas")
    a=p.parse_args()
    bank=json.loads((ROOT/"05-question-bank/questions.json").read_text(encoding="utf-8"))
    if not 1 <= a.count <= len(bank): p.error("Cantidad fuera de rango")
    for q in random.Random(a.seed).sample(bank,a.count):
        print(f"\n{q['id']} — {q['pregunta']}")
        if a.list: continue
        input("Respuesta oral o escrita (Enter para continuar): ")
        print("Repregunta: ¿Qué hizo personalmente y cómo verificó el resultado?")
        input("Enter para autoevaluar: ")
        vals=[]
        for c in CRITERIA:
            while True:
                try:
                    v=int(input(f"{c} (0-5): "))
                    if 0<=v<=5: vals.append(v); break
                except ValueError: pass
        print(f"Autoevaluación: {score(vals)}/35. No es una evaluación de idoneidad laboral.")
if __name__=="__main__": main()
