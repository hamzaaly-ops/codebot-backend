from ingestion.embedder import embed_texts
from vectorstore.qdrant_client import get_qdrant_client
from config.settings import COLLECTION_NAME, TOP_K
from qdrant_client.models import FusionQuery, Fusion
import pickle
import os

BM25_PATH = "vectorstore/bm25.pkl"

def load_bm25():
    if not os.path.exists(BM25_PATH):
        raise RuntimeError("BM25 model not found. Run ingestion first.")
    with open(BM25_PATH, "rb") as f:
        return pickle.load(f)

def hybrid_search(query: str):
    client = get_qdrant_client()

    dense = embed_texts([query])[0]
    bm25 = load_bm25()
    sparse = bm25.encode(query)

    results = client.query_points(
        collection_name=COLLECTION_NAME,

        query=FusionQuery(
            fusion=Fusion.RRF
        ),

        prefetch=[
            {
                "query": dense,
                "using": "dense",
                "limit": TOP_K
            },
            {
                "query": sparse,
                "using": "sparse",
                "limit": TOP_K
            }
        ],

        limit=TOP_K,
        with_payload=True,
    )

    return results.points
