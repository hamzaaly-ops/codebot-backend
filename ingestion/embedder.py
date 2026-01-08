from sentence_transformers import SentenceTransformer
from config.settings import EMBEDDING_MODEL

embedder = SentenceTransformer(EMBEDDING_MODEL)

def embed_texts(texts):
    return embedder.encode(texts, normalize_embeddings=True)
