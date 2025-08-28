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
collection_name = "marvel_collection"

query = ("comic book include Spider-Man ")
vector = get_embedding(query)

results = client.search(
    collection_name=collection_name,
    query_vector=vector,
    limit=5,
    with_payload=True
)
#  print the  results
print("Search results:\n")
for r in results:
    print(f"Score: {r.score:.4f}, Payload: {r.payload}")

