import uuid
from ingestion.loader import load_code_files
from ingestion.chunker import chunk_python_code, fallback_chunk
from ingestion.embedder import embed_texts
from ingestion.bm25 import BM25Encoder
from vectorstore.qdrant_client import get_qdrant_client
from config.settings import COLLECTION_NAME
from qdrant_client.models import PointStruct

def index_repository(repo_path):
    client = get_qdrant_client()
    files = load_code_files(repo_path)

    documents, metadata = [], []

    for f in files:
        chunks = (
            chunk_python_code(f["content"])
            if f["language"] == "py"
            else fallback_chunk(f["content"])
        )
        for c in chunks:
            documents.append(c)
            metadata.append({
                "file_path": f["path"],
                "language": f["language"]
            })

    dense_vectors = embed_texts(documents)
    bm25 = BM25Encoder(documents)
    import pickle, os

    os.makedirs("vectorstore", exist_ok=True)

    with open("vectorstore/bm25.pkl", "wb") as f:
        pickle.dump(bm25, f)

    points = []
    for i, doc in enumerate(documents):
        points.append(
            PointStruct(
                id=str(uuid.uuid4()),
                vector={
                    "dense": dense_vectors[i],
                    "sparse": bm25.encode(doc)
                },
                payload={**metadata[i], "text": doc}
            )
        )

    client.upsert(COLLECTION_NAME, points)
