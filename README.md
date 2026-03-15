# Open Food Facts Semantic Search Prototype

Pipeline:

User query → embeddings → FAISS vector search → product results

This prototype demonstrates semantic search for the
Open Food Facts Explorer.

## Run

Install dependencies

pip install -r requirements.txt

Fetch products

python scripts/fetch_products.py

Build vector index

python scripts/build_index.py

Run API

uvicorn api.server:app --reload
