# # # import json
# # # from qdrant_client import QdrantClient
# # # from qdrant_client.http import models
# # # from sentence_transformers import SentenceTransformer
# # #
# # # # 1. Connect to Qdrant Cloud
# # # client = QdrantClient(
# # #   url="https://b2913723-a149-41ab-b851-11212b9bd620.us-east4-0.gcp.cloud.qdrant.io",
# # #   api_key="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIiwiZXhwIjoxNzU4MzY1MzcwfQ.xz7rBLMd7apxNXWU1jDKIWdMZu2-ShWpX58UbmlEvso"
# # # )
# # #
# # # # 2. Load a text embedding model
# # # model = SentenceTransformer("all-MiniLM-L6-v2")
# # #
# # # # 3. Function to load JSON and insert into Qdrant
# # # def load_and_upload(file_name, collection_name, text_field):
# # #     with open(file_name, "r") as f:
# # #         data = json.load(f)
# # #
# # #     # ✅ Create collection only if it doesn’t exist
# # #     if not client.collection_exists(collection_name):
# # #         client.create_collection(
# # #             collection_name=collection_name,
# # #             vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE)
# # #         )
# # #
# # #     # Upload each record
# # #     vectors = []
# # #     payloads = []
# # #     for idx, record in enumerate(data):
# # #         # ✅ Ensure we always pass a string to encoder
# # #         text = str(record.get(text_field, record))
# # #         vector = model.encode(text).tolist()
# # #         vectors.append(vector)
# # #         payloads.append(record)
# # #
# # #     client.upsert(
# # #         collection_name=collection_name,
# # #         points=models.Batch(
# # #             ids=list(range(len(data))),
# # #             vectors=vectors,
# # #             payloads=payloads
# # #         )
# # #     )
# # #     print(f"✅ Uploaded {len(data)} records into {collection_name}")
# # #
# # # # 4. Upload your files
# # # load_and_upload("product.json", "products_collection", "name")
# # # load_and_upload("sales.json", "sales_collection", "product_id")
# # # load_and_upload("purchase.json", "purchases_collection", "product_id")
# # # load_and_upload("data.json","marvel_collection")
# # import json
# # import uuid
# # from qdrant_client import QdrantClient
# # from qdrant_client.http import models
# # from sentence_transformers import SentenceTransformer
# #
# # # 1. Connect to Qdrant Cloud
# # client = QdrantClient(
# #     url="https://b2913723-a149-41ab-b851-11212b9bd620.us-east4-0.gcp.cloud.qdrant.io",
# #     api_key="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIiwiZXhwIjoxNzU4MzY1MzcwfQ.xz7rBLMd7apxNXWU1jDKIWdMZu2-ShWpX58UbmlEvso"
# # )
# #
# # # 2. Load a text embedding model
# # model = SentenceTransformer("all-MiniLM-L6-v2")
# #
# # # 3. Function to load JSON and insert into Qdrant
# # def load_and_upload(file_name, collection_name, text_field=None):
# #     # Load JSON file
# #     with open(file_name, "r", encoding="utf-8") as f:
# #         data = json.load(f)
# #
# #     # Create collection only if it doesn’t exist
# #     if not client.collection_exists(collection_name):
# #         client.create_collection(
# #             collection_name=collection_name,
# #             vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE)
# #         )
# #
# #     vectors = []
# #     payloads = []
# #     ids = []
# #
# #     for record in data:
# #         # Decide text to embed
# #         if text_field:
# #             text = str(record.get(text_field, record))
# #         else:
# #             text = json.dumps(record)  # Convert entire record to string
# #
# #         # Encode text into embedding vector
# #         vector = model.encode(text).tolist()
# #
# #         vectors.append(vector)
# #         payloads.append(record)
# #         ids.append(str(uuid.uuid4()))  # Unique IDs
# #
# #     # Upload to Qdrant
# #     client.upsert(
# #         collection_name=collection_name,
# #         points=models.Batch(
# #             ids=ids,
# #             vectors=vectors,
# #             payloads=payloads
# #         )
# #     )
# #     print(f"✅ Uploaded {len(data)} records into '{collection_name}' successfully!")
# #
# # # 4. Upload your files
# # load_and_upload("product.json", "products_collection", "name")
# # load_and_upload("sales.json", "sales_collection", "product_id")
# # load_and_upload("purchase.json", "purchases_collection", "product_id")
# # load_and_upload("data.json", "marvel_collection")  # Whole record will be embedded
#
# # import json
# # import uuid
# # from qdrant_client import QdrantClient
# # from qdrant_client.http import models
# # from sentence_transformers import SentenceTransformer
# #
# # # 1. Connect to Qdrant Cloud
# # client = QdrantClient(
# #    url="https://b2913723-a149-41ab-b851-11212b9bd620.us-east4-0.gcp.cloud.qdrant.io",
# #    api_key="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIiwiZXhwIjoxNzU4MzY1MzcwfQ.xz7rBLMd7apxNXWU1jDKIWdMZu2-ShWpX58UbmlEvso"
# # )
# #
# # # 2. Load embedding model
# # model = SentenceTransformer("all-MiniLM-L6-v2")
# #
# # # 3. Function to check if collection exists
# # def collection_exists(name):
# #     collections = [c.name for c in client.get_collections().collections]
# #     return name in collections
# #
# # # 4. Function to load JSON and insert into Qdrant
# # def load_and_upload(file_name, collection_name, text_field=None):
# #     # Load JSON file
# #     with open(file_name, "r", encoding="utf-8") as f:
# #         data = json.load(f)
# #
# #     # If JSON is a dict and not a list, try to get values
# #     if isinstance(data, dict):
# #         # If dict contains list under some key
# #         if any(isinstance(v, list) for v in data.values()):
# #             data = next(v for v in data.values() if isinstance(v, list))
# #         else:
# #             # Wrap dict into a list
# #             data = [data]
# #
# #     # Create collection if it does not exist
# #     if not collection_exists(collection_name):
# #         client.create_collection(
# #             collection_name=collection_name,
# #             vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE)
# #         )
# #
# #     vectors, payloads, ids = [], [], []
# #
# #     for record in data:
# #         # Choose text to embed
# #         if text_field:
# #             text = record.get(text_field, "")
# #         else:
# #             text = json.dumps(record)
# #
# #
# #         vector = model.encode(text).tolist()
# #         vectors.append(vector)
# #         payloads.append(record)
# #         ids.append(str(uuid.uuid4()))
# #
# #     if not vectors:
# #         print(f"⚠️ No valid data to upload for {collection_name}")
# #         return
# #
# #     # Upload to Qdrant
# #     client.upsert(
# #         collection_name=collection_name,
# #         points=models.Batch(ids=ids, vectors=vectors, payloads=payloads)
# #     )
# #
# #     print(f"✅ Uploaded {len(vectors)} records into '{collection_name}' successfully!")
# #
# #     # Optional: Verify count
# #     count = client.count(collection_name).count
# #     print(f"Total points now in '{collection_name}': {count}")
# #
# # # 5. Upload your files
# # load_and_upload("product.json", "products_collection", "name")
# # load_and_upload("sales.json", "sales_collection", "product_id")
# # load_and_upload("purchase.json", "purchases_collection", "product_id")
# # load_and_upload("data.json", "marvel_collection")  # Whole record embedded

import json
import uuid
from qdrant_client import QdrantClient
from qdrant_client.http import models
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv
import os
load_dotenv()


# 1. Connect to Qdrant Cloud
client = QdrantClient(
    url=os.getenv("URL"),
    api_key=os.getenv("API_KEY")
)

# 2. Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# 3. Function to check if collection exists
def collection_exists(name: str) -> bool:
    collections = [c.name for c in client.get_collections().collections]
    return name in collections

# 4. Function to load JSON and insert into Qdrant
def load_and_upload(file_name: str, collection_name: str, text_field: str = None):
    # Load JSON file
    with open(file_name, "r", encoding="utf-8") as f:
        data = json.load(f)

    # If JSON is a dict and not a list, try to extract the list or wrap it
    if isinstance(data, dict):
        if any(isinstance(v, list) for v in data.values()):
            data = next(v for v in data.values() if isinstance(v, list))
        else:
            data = [data]

    # Create collection if it does not exist
    if not collection_exists(collection_name):
        client.create_collection(
            collection_name=collection_name,
            vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE)
        )

    vectors, payloads, ids = [], [], []

    for record in data:
        # Choose text to embed
        if text_field:
            text_value = record.get(text_field, "")
            text = str(text_value)  # Convert to string in case it's numeric or None
        else:
            text = json.dumps(record, ensure_ascii=False)  # Embed whole record

        if not text.strip():
            continue  # Skip empty text

        # Encode text into vector
        vector = model.encode(text).tolist()

        vectors.append(vector)
        payloads.append(record)
        ids.append(str(uuid.uuid4()))

    if not vectors:
        print(f"⚠️ No valid data to upload for '{collection_name}'")
        return

    # Upload to Qdrant
    client.upsert(
        collection_name=collection_name,
        points=models.Batch(ids=ids, vectors=vectors, payloads=payloads)
    )

    print(f"✅ Uploaded {len(vectors)} records into '{collection_name}' successfully!")

    # Optional: Verify count
    count = client.count(collection_name).count
    print(f"Total points now in '{collection_name}': {count}")

# 5. Upload your files
# load_and_upload("product.json", "products_collection", "name")
# load_and_upload("sales.json", "sales_collection", "product_id")
# load_and_upload("purchase.json", "purchases_collection", "product_id")
load_and_upload("data.json", "marvel_collection")  # Whole record embedded

# import json
# import uuid
# from qdrant_client import QdrantClient
# from qdrant_client.http import models
# from sentence_transformers import SentenceTransformer
#
# # Connect to Qdrant
# client = QdrantClient(
#     url="https://b2913723-a149-41ab-b851-11212b9bd620.us-east4-0.gcp.cloud.qdrant.io",
#     api_key="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIiwiZXhwIjoxNzU4MzY1MzcwfQ.xz7rBLMd7apxNXWU1jDKIWdMZu2-ShWpX58UbmlEvso",
#     timeout=120.0
# )
#
# # Load embedding model
# model = SentenceTransformer("all-MiniLM-L6-v2")
#
# # Automatically get embedding size from model
# EMBED_DIM = model.get_sentence_embedding_dimension()
#
# def collection_exists(name: str) -> bool:
#     collections = [c.name for c in client.get_collections().collections]
#     return name in collections
#
# def load_and_upload(file_name: str, collection_name: str, text_field: str = None):
#     with open(file_name, "r", encoding="utf-8") as f:
#         data = json.load(f)
#
#     if isinstance(data, dict):
#         if any(isinstance(v, list) for v in data.values()):
#             data = next(v for v in data.values() if isinstance(v, list))
#         else:
#             data = [data]
#
#     # Create collection automatically with correct vector size
#     if not collection_exists(collection_name):
#         client.create_collection(
#             collection_name=collection_name,
#             vectors_config=models.VectorParams(size=EMBED_DIM, distance=models.Distance.COSINE)
#         )
#         print(f"Collection '{collection_name}' created with vector size {EMBED_DIM}")
#     else:
#         # Check vector size of existing collection
#         info = client.get_collection(collection_name)
#         existing_dim = info.vectors_count
#         if existing_dim != EMBED_DIM:
#             raise ValueError(f"Existing collection vector size {existing_dim} "
#                              f"does not match model embedding size {EMBED_DIM}. "
#                              f"Delete and recreate collection if needed.")
#
#     vectors, payloads, ids = [], [], []
#
#     for record in data:
#         if text_field:
#             text_value = record.get(text_field, "")
#             text = str(text_value)
#         else:
#             text = json.dumps(record, ensure_ascii=False)
#
#         if not text.strip():
#             continue
#
#         vector = model.encode(text).tolist()
#
#         if len(vector) != EMBED_DIM:
#             raise ValueError(f"Vector length {len(vector)} does not match expected size {EMBED_DIM}")
#
#         vectors.append(vector)
#         payloads.append(record)
#         ids.append(str(uuid.uuid4()))
#
#     if not vectors:
#         print(f"⚠️ No valid data to upload for '{collection_name}'")
#         return
#
#     client.upsert(
#         collection_name=collection_name,
#         points=models.Batch(ids=ids, vectors=vectors, payloads=payloads)
#     )
#
#     print(f"✅ Uploaded {len(vectors)} records into '{collection_name}' successfully!")
#     count = client.count(collection_name).count
#     print(f"Total points now in '{collection_name}': {count}")
#
# # Example usage:
# load_and_upload("data.json", "marvel_collection")
