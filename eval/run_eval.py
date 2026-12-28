"""Lance le jeu de test et écrit eval/results/details.csv + résumé par forme."""
import csv
import json
import sys
import time
from collections import defaultdict
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field

from assurance_agent.agent.graph import build_agent, demander
from assurance_agent.llm import make_llm

sys.path.insert(0, str(Path(__file__).parent))
from metrics import wilson  # noqa: E402

ICI = Path(__file__).parent


class Note(BaseModel):
    invention: Literal[0, 1] = Field(description="1 si une affirmation n'est pas soutenue par le contexte")
    correct_complet: Literal[0, 1] = Field(description="1 si la réponse contient tout l'attendu, sans erreur")


def main():
    app = build_agent()
    juge = make_llm().with_structured_output(Note)
    lignes = []
    for t in map(json.loads, (ICI / "testset.jsonl").read_text(encoding="utf-8").splitlines()):
        debut = time.time()
        msgs = demander(app, t["question"], t["client_id"])
        duree = time.time() - debut
        outils = [c["name"] for m in msgs for c in getattr(m, "tool_calls", [])]
        contexte = "\n".join(str(m.content) for m in msgs if m.type == "tool") or "(aucun)"
        reponse = msgs[-1].content
        note = juge.invoke(
            f"Contexte:\n{contexte}\n\nQuestion: {t['question']}\n"
            f"Attendu: {t['reponse_attendue']}\nRéponse: {reponse}")
        ref = t["reference_attendue"]
        lignes.append({
            "id": t["id"], "forme": t["forme"], "reponse": reponse, "outils": "|".join(outils),
            "bonnes_sources": int(set(outils) == set(t["outils_attendus"])),
            "reference_trouvee": int(ref is None or ref in contexte),
            "invention": note.invention, "correct_complet": note.correct_complet,
            # hors agent : le rail d'entrée et le juge ne sont pas comptés ici
            "appels_agent": sum(m.type == "ai" and bool(m.response_metadata) for m in msgs),
            "latence_s": round(duree, 2)})

    (ICI / "results").mkdir(exist_ok=True)
    with open(ICI / "results" / "details.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=lignes[0].keys())
        w.writeheader()
        w.writerows(lignes)

    formes = defaultdict(list)
    for ligne in lignes:
        formes[ligne["forme"]].append(ligne)
    for forme, ls in formes.items():
        print(f"\n{forme} (n={len(ls)})")
        for m in ("bonnes_sources", "reference_trouvee", "invention", "correct_complet"):
            p, marge = wilson(sum(x[m] for x in ls), len(ls))
            print(f"  {m:18s} {p:.0%} ± {marge:.0%}")
        for m in ("appels_agent", "latence_s"):
            print(f"  {m:18s} {sum(x[m] for x in ls) / len(ls):.2f} (moyenne)")


if __name__ == "__main__":
    main()
