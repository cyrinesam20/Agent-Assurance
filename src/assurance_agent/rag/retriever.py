"""Recherche : référence exacte d'abord, sinon FAISS (k candidats) puis cross-encoder.

À REMPLACER / adapter avec les composants du premier livrable.
"""
from functools import lru_cache

from ..config import EMBED_MODEL, K_CANDIDATS, N_PASSAGES, RERANK_MODEL
from .ingestion import charger_clauses, references_dans


@lru_cache
def _moteur():
    # Imports tardifs : la référence exacte et les tests n'ont pas besoin des modèles.
    from langchain_community.vectorstores import FAISS
    from langchain_core.documents import Document
    from langchain_huggingface import HuggingFaceEmbeddings
    from sentence_transformers import CrossEncoder

    embedder = HuggingFaceEmbeddings(
        model_name=EMBED_MODEL,
        query_encode_kwargs={"prompt": "query: ", "normalize_embeddings": True},
        encode_kwargs={"prompt": "passage: ", "normalize_embeddings": True})
    docs = [Document(page_content=f"{c['titre']}. {c['texte']}", metadata=c) for c in charger_clauses()]
    return FAISS.from_documents(docs, embedder), CrossEncoder(RERANK_MODEL)


def rechercher(query, formule):
    refs = references_dans(query)
    if refs:  # pas d'approximation : la clause demandée, ou rien
        return [c for c in charger_clauses() if c["ref"] in refs]
    index, reranker = _moteur()
    candidats = index.similarity_search(
        query, k=K_CANDIDATS, fetch_k=1000, filter=lambda m: formule in m["formules"])
    if not candidats:
        return []
    scores = reranker.predict([(query, d.page_content) for d in candidats])
    ordre = sorted(zip(candidats, scores), key=lambda x: -x[1])[:N_PASSAGES]
    return [d.metadata for d, _ in ordre]
