import pickle
from configs.environment import VECTOR_FILE

_index = None
_products = None

def load_index():

    global _index, _products

    if _index is None:

        with open(VECTOR_FILE, "rb") as f:
            _index, _products = pickle.load(f)

    return _index, _products
