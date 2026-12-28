from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOCS_DIR = ROOT / "data" / "documents"
CONTRATS = ROOT / "data" / "structured" / "contrats.json"

MODEL = "nemotron-3-nano:4b"
# Multilingues : les modèles du notebook (e5-base-v2, ms-marco) visent l'anglais.
EMBED_MODEL = "intfloat/multilingual-e5-base"
RERANK_MODEL = "cross-encoder/mmarco-mMiniLMv2-L12-H384-v1"
K_CANDIDATS, N_PASSAGES = 20, 4
MAX_APPELS_OUTILS = 5
RECURSION_LIMIT = 20
