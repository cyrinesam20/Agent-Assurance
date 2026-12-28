"""Responsable : B. Partir de build_agent() du notebook (section 2.4)."""

def construire_agent():
    raise NotImplementedError("TODO B : entrée -> agent <-> outils -> sortie")

def demander(question: str, thread_id: str, contrat_id: str) -> dict:
    """Retourne {reponse, outils_appeles, contexte, nb_appels_llm, latence_s}.
    Doit capturer GraphRecursionError et renvoyer un message exploitable."""
    raise NotImplementedError("TODO B")
