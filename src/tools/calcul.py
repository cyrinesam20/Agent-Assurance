"""Responsable : B. Règle à justifier dans docs/conception.md."""
from langchain_core.tools import tool

@tool
def calculer_indemnite(montant_dommage: float, franchise: float, plafond: float) -> str:
    """Calcule le montant net. À utiliser seulement APRÈS avoir confirmé la couverture.
    Si le montant du dommage est inconnu, le demander au client au lieu de l'inventer."""
    if montant_dommage < 0 or franchise < 0 or plafond < 0:
        return "ERREUR : les montants doivent être positifs."
    net = min(max(montant_dommage - franchise, 0), plafond)
    return f"Montant net : {net:.2f} (dommage - franchise, limité au plafond)"
