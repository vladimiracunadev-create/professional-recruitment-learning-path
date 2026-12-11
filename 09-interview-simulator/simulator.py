"""Simulador local de práctica, sin dependencias externas."""
import argparse, json, random
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
CRITERIA = ["Pertinencia", "Situación concreta", "Responsabilidad personal", "Acciones", "Resultado verificable", "Claridad", "Aprendizaje"]
def score(values):
    if len(values) != len(CRITERIA) or any(not isinstance(v,int) or not 0 <= v <= 5 for v in values):
        raise ValueError("Se requieren siete enteros entre 0 y 5")
    return sum(values)
def scenarios():
    found = []
    for path in sorted((ROOT / "09-interview-simulator" / "escenarios").glob("*.json")):
        found += json.loads(path.read_text(encoding="utf-8"))
    return found
def practise_space(scene, ask=input, say=print):
    """Un escenario de salas y protocolo en la terminal. Devuelve las líneas del informe."""
    say(f"\n{scene['id']} — {scene['titulo']} ({scene['nivel']})\n{scene['contexto']}\n\n{scene['situacion']}\n")
    for i, d in enumerate(scene["decisiones"], 1): say(f"  {i}. {d['texto']}")
    chosen = None
    while chosen is None:
        answer = ask("¿Qué harías? (número): ").strip()
        if answer.isdigit() and 1 <= int(answer) <= len(scene["decisiones"]): chosen = scene["decisiones"][int(answer) - 1]
    say(f"\n{chosen['valoracion'].upper()}: {chosen['explicacion']}\n\nPara comparar:")
    for d in scene["decisiones"]: say(f"  - [{d['valoracion']}] {d['texto']}")
    words = ask("\nDilo con tus palabras (Enter para continuar): ").strip()
    say("Frases de ejemplo: " + " / ".join(scene["expresiones"]))
    return [f"## {scene['id']} · {scene['titulo']}", f"- Elegí: {chosen['texto']} ({chosen['valoracion']})", f"- Mi frase: {words or '(sin anotar)'}", ""]
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--count",type=int,default=5)
    p.add_argument("--seed",type=int,default=42)
    p.add_argument("--list",action="store_true",help="Mostrar preguntas sin registrar respuestas")
    p.add_argument("--espacios",action="store_true",help="Practicar escenarios de salas, protocolo y reuniones")
    p.add_argument("--escenario",help="Identificador de un escenario concreto, por ejemplo comision-01")
    p.add_argument("--nivel",help="inicial, intermedio, avanzado, profesional o integrador")
    p.add_argument("--informe",help="Guardar un informe privado en la ruta indicada (úsala dentro de private/)")
    a=p.parse_args()
    if a.espacios or a.escenario:
        found=[s for s in scenarios() if (not a.escenario or s["id"]==a.escenario) and (not a.nivel or s["nivel"]==a.nivel)]
        if not found: p.error("No hay escenarios con ese filtro")
        if not 1 <= a.count: p.error("Cantidad fuera de rango")
        chosen=random.Random(a.seed).sample(found,min(a.count,len(found)))
        if a.list:
            for s in chosen: print(f"{s['id']} — {s['titulo']}")
            return
        lines=["# Informe privado de práctica",""]
        for s in chosen: lines+=practise_space(s)
        if a.informe:
            Path(a.informe).write_text("\n".join(lines),encoding="utf-8")
            print(f"Informe guardado en {a.informe}")
        return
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
