import requests
import json
from configs.settings import OFF_API
from configs.environment import RAW_PRODUCTS

params = {
    "search_terms": "",
    "search_simple": 1,
    "action": "process",
    "json": 1,
    "page_size": 200
}

print("Fetching products from Open Food Facts...")

response = requests.get(OFF_API, params=params)

data = response.json()["products"]

products = []

for p in data:
    name = p.get("product_name", "")
    ingredients = p.get("ingredients_text", "")
    categories = p.get("categories", "")

    combined = f"{name}. {ingredients}. {categories}"

    products.append({
    "code": p.get("code"),
    "name": name,
    "brands": p.get("brands", ""),
    "categories": p.get("categories", ""),
    "nutriscore": p.get("nutriscore_grade", ""),
    "image": p.get("image_front_small_url", ""),
    "text": combined
})

with open(RAW_PRODUCTS, "w") as f:
    json.dump(products, f)

print("Saved", len(products), "products.")
