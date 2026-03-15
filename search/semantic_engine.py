import numpy as np
from search.embedding_model import get_embedding_model
from search.vector_index import load_index
from configs.settings import TOP_K_RESULTS

def semantic_search(query):

    model = get_embedding_model()

    index, products = load_index()

    query_vector = model.encode([query])

    distances, indices = index.search(
        np.array(query_vector),
        TOP_K_RESULTS
    )

    results = []

    for idx in indices[0]:

        product = products[idx]

        results.append({
    "code": product["code"],
    "name": product["name"],
    "brands": product["brands"],
    "categories": product["categories"],
    "nutriscore": product["nutriscore"],
    "image": product["image"]
})

    return results
