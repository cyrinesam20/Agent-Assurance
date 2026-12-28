"""Responsable : A."""
from langchain_core.tools import tool
from src.rag.index import rechercher

@tool
def rechercher_clauses(requete: str) -> str:
    """Cherche le texte des garanties, exclusions et conditions, y compris par code (BRIS-GLACE-02).
    Ne PAS utiliser pour la formule ou la franchise du client : utiliser consulter_contrat."""
    docs = rechercher(requete)
    if not docs:
        return "AUCUNE_CLAUSE_TROUVEE"
    return "\n\n".join(f"[{d.metadata['source']}] {d.page_content}" for d in docs)
