from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, SparseVectorParams, Distance
from config.settings import (
    COLLECTION_NAME,
    EMBEDDING_DIM,
    QDRANT_URL,
    QDRANT_API_KEY,
)

_client = None

def get_qdrant_client():
    global _client
    if _client:
        return _client

    if not QDRANT_URL or not QDRANT_API_KEY:
        raise RuntimeError("QDRANT_URL or QDRANT_API_KEY not set")

    _client = QdrantClient(
        url=QDRANT_URL,
        api_key=QDRANT_API_KEY,
    )

    # Create collection ONLY if it does not exist
    collections = [c.name for c in _client.get_collections().collections]

    if COLLECTION_NAME not in collections:
        _client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config={
                "dense": VectorParams(
                    size=EMBEDDING_DIM,
                    distance=Distance.COSINE
                )
            },
            sparse_vectors_config={
                "sparse": SparseVectorParams()
            }
        )

    return _client
