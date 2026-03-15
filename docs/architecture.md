# Architecture

User query
↓
SentenceTransformer embeddings
↓
FAISS vector similarity search
↓
Top product results

The system uses a vector index built from product text fields:
- product_name
- ingredients
- categories
