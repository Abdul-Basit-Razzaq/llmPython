from qdrant_client import QdrantClient
from transformers import AutoTokenizer, AutoModel
import torch
from dotenv import load_dotenv
import os

load_dotenv()

model_name = "sentence-transformers/all-MiniLM-L6-v2"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModel.from_pretrained(model_name)

def get_embedding(text: str):
    inputs = tokenizer(text, return_tensors="pt", truncation=True, padding=True)
    with torch.no_grad():
        embeddings = model(**inputs).last_hidden_state.mean(dim=1)
    return embeddings[0].numpy()

client = QdrantClient(
    url=os.getenv("URL"),
    api_key=os.getenv("API_KEY")
)

collections = ["products_collection", "sales_collection"]

query = "what is the highest selling product"
vector = get_embedding(query)

all_results = []

for collection_name in collections:
    results = client.search(
        collection_name=collection_name,
        query_vector=vector,
        limit=3,
        with_payload=True
    )
    for r in results:
        all_results.append({
            "collection": collection_name,
            "score": r.score,
            "payload": r.payload
        })


all_results = sorted(all_results, key=lambda x: x["score"], reverse=True)
print("\nCombined Search Results:\n")
for res in all_results:
    print(f"[{res['collection']}] Score: {res['score']:.4f}, Payload: {res['payload']}")

