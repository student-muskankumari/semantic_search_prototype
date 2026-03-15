import json
import pickle
import numpy as np
import faiss

from sentence_transformers import SentenceTransformer
from configs.environment import RAW_PRODUCTS, VECTOR_FILE

print("Loading products...")

with open(RAW_PRODUCTS) as f:
    products = json.load(f)

texts = [p["text"] for p in products]

print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Generating embeddings...")

vectors = model.encode(texts)

dimension = vectors.shape[1]

print("Creating FAISS index...")

index = faiss.IndexFlatL2(dimension)

index.add(np.array(vectors))

with open(VECTOR_FILE, "wb") as f:
    pickle.dump((index, products), f)

print("Vector index saved.")
