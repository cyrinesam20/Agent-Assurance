"""Responsable : A. Découpage par clause, index FAISS, reclassement."""

def construire_index() -> None:
    raise NotImplementedError("TODO A")

def rechercher(requete: str, k: int = 20, n: int = 4) -> list:
    """Identifiant exact d'abord (ex. BRIS-GLACE-02), sinon dense + cross-encodeur."""
    raise NotImplementedError("TODO A")
