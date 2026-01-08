from qdrant_client import QdrantClient

qdrant_client = QdrantClient(
    url="https://048bece7-9633-44af-b875-3d1e647cdcca.eu-west-1-0.aws.cloud.qdrant.io:6333", 
    api_key="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIn0.4d48ZiuFyfd5FDAjLs55h0TluGDPmrlzSIctC3mc_bc",
)

print(qdrant_client.get_collections())