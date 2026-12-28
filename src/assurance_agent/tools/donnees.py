"""Logique métier pure (sans LangChain), testable seule."""
import json
import math

from ..config import CONTRATS


def contrat(client_id):
    return json.loads(CONTRATS.read_text(encoding="utf-8")).get(client_id)


def calculer(client_id, montant, reference):
    c = contrat(client_id)
    if c is None:
        return {"erreur": "Client inconnu."}
    g = c["garanties"].get(reference.upper().strip())
    if g is None:
        return {"erreur": f"Garantie {reference} non souscrite : aucun montant à verser."}
    if not math.isfinite(montant) or montant <= 0:
        return {"erreur": "Le montant des dommages doit être un nombre positif."}
    net = min(max(montant - g["franchise"], 0), g["plafond"])
    return {"montant_dommage": montant, "franchise": g["franchise"],
            "plafond": g["plafond"], "indemnite_nette": net, "devise": "DT"}
