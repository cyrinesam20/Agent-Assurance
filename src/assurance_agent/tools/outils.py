"""Les trois outils. Le client vient de la session (config), jamais du modèle."""
import json

from langchain_core.runnables import RunnableConfig
from langchain_core.tools import tool

from ..rag.retriever import rechercher
from . import donnees


def _json(objet):
    return json.dumps(objet, ensure_ascii=False)


@tool
def consulter_contrat(config: RunnableConfig) -> str:
    """Lit le contrat de l'assuré : formule, garanties souscrites, franchises et plafonds.
    Sans argument : le client est déjà identifié. À appeler directement pour « ma formule », « ma franchise », « mes garanties ».
    Ne donne PAS le texte des clauses ni les exclusions : utiliser rechercher_clauses."""
    c = donnees.contrat(config["configurable"].get("client_id"))
    return _json(c or {"erreur": "Client inconnu."})


@tool
def rechercher_clauses(query: str, formule: str) -> str:
    """Cherche dans les conditions générales : couverture, exclusions, texte d'une référence.
    formule : ESSENTIELLE, CONFORT ou PREMIUM. L'obtenir d'abord avec consulter_contrat.
    Si l'utilisateur donne une référence (ex. BRIS-GLACE-02), la recopier dans query.
    Ne donne PAS les franchises ni les plafonds : utiliser consulter_contrat."""
    formule = formule.upper().strip()
    if formule not in {"ESSENTIELLE", "CONFORT", "PREMIUM"}:
        return _json({"erreur": "Formule invalide. Appeler consulter_contrat."})
    clauses = rechercher(query, formule)
    if not clauses:
        return _json({"erreur": "Aucune clause trouvée."})
    return _json([{**c, "incluse_dans_la_formule": formule in c["formules"]} for c in clauses])


@tool
def calculer_indemnite(montant_dommage: float, reference_garantie: str, config: RunnableConfig) -> str:
    """Calcule le montant net après franchise et plafond pour une garantie souscrite.
    Uniquement après avoir identifié la clause applicable. Le montant des dommages doit
    avoir été donné par l'utilisateur : ne jamais l'inventer, le lui demander."""
    return _json(donnees.calculer(config["configurable"].get("client_id"),
                                  montant_dommage, reference_garantie))


OUTILS = [consulter_contrat, rechercher_clauses, calculer_indemnite]
