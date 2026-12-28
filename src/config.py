MODEL = "nemotron-3-nano:4b"
EMBED_MODEL = "intfloat/multilingual-e5-base"
RERANK_MODEL = "cross-encoder/mmarco-mMiniLMv2-L12-H384-v1"
CHUNK_SIZE, CHUNK_OVERLAP = 800, 100   # à régler par la mesure
K_CANDIDATS, N_PASSAGES = 20, 4
RECURSION_LIMIT = 10
