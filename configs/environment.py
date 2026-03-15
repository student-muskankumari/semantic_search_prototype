from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"

VECTOR_FILE = DATA_DIR / "product_vectors.pkl"
RAW_PRODUCTS = DATA_DIR / "raw_products.json"
