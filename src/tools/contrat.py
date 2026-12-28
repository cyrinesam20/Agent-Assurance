"""Responsable : B."""
import json
from pathlib import Path
from langchain_core.runnables import RunnableConfig
from langchain_core.tools import tool

CONTRATS = Path(__file__).parents[2] / "data" / "structured" / "contrats.json"

@tool
def consulter_contrat(config: RunnableConfig) -> str:
    """Donne la formule, les garanties souscrites, les franchises et plafonds du client connecté.
    Ne PAS utiliser pour le texte d'une clause : utiliser rechercher_clauses."""
    cid = config.get("configurable", {}).get("contrat_id")
    contrat = json.loads(CONTRATS.read_text(encoding="utf-8")).get(cid)
    if contrat is None:
        return "ERREUR : aucun contrat identifié pour cette session."
    return json.dumps({"source": f"contrat {cid}", **contrat}, ensure_ascii=False)
