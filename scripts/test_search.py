from retrieval.hybrid_search import hybrid_search

results = hybrid_search("user login authentication")

for r in results:
    print(r.payload["file_path"])
