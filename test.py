from qdrant_client import QdrantClient

# Connect to your Qdrant Cloud instance
client = QdrantClient(
    url="https://b2913723-a149-41ab-b851-11212b9bd620.us-east4-0.gcp.cloud.qdrant.io",
    api_key="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIiwiZXhwIjoxNzU4MzY1MzcwfQ.xz7rBLMd7apxNXWU1jDKIWdMZu2-ShWpX58UbmlEvso"
)

# Replace with your actual collection name
collection_name = "products_collection"

# Fetch first 5 points
points, next_page = client.scroll(
    collection_name=collection_name,
    limit=14,
    with_vectors=True,
    with_payload=True
)

print("Points:\n", points)
