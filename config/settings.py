import os
from dotenv import load_dotenv
# COLLECTION_NAME = "codebase"


load_dotenv()

CODE_EXTENSIONS = {
    ".py", ".js", ".ts", ".java", ".go", ".rs",
    ".cpp", ".c", ".h", ".cs", ".php"
}

EXCLUDE_DIRS = {
    ".git", "node_modules", "dist", "build", "__pycache__"
}

# EMBEDDING_MODEL = "nomic-ai/nomic-embed-code"
# EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
# EMBEDDING_DIM = 384
# QDRANT_PATH = "./qdrant"
# TOP_K = 5


COLLECTION_NAME = os.getenv("COLLECTION_NAME", "codebase")

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "sentence-transformers/all-MiniLM-L6-v2"
)
EMBEDDING_DIM = int(os.getenv("EMBEDDING_DIM", 384))
TOP_K = int(os.getenv("TOP_K", 5))

QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
