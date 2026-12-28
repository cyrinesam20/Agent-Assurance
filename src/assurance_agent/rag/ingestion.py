"""Découpage par clause : un passage = une garantie, identifiée par sa référence."""
import re

from ..config import DOCS_DIR

REF = re.compile(r"\b[A-Z]+(?:-[A-Z]+)*-\d{2}\b")
ENTETE = re.compile(r"^## \[([^\]]+)\] (.+)$", re.M)


def charger_clauses(dossier=DOCS_DIR):
    clauses = []
    for fichier in sorted(dossier.glob("*.md")):
        morceaux = ENTETE.split(fichier.read_text(encoding="utf-8"))[1:]
        for ref, titre, corps in zip(morceaux[::3], morceaux[1::3], morceaux[2::3]):
            ligne, _, texte = corps.strip().partition("\n")
            formules = [f.strip() for f in ligne.removeprefix("formules:").split(",")]
            clauses.append({"ref": ref, "titre": titre, "formules": formules,
                            "texte": texte.strip(), "source": fichier.stem})
    return clauses


def references_dans(texte):
    return REF.findall(texte.upper())
