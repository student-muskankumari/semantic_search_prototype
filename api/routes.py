from fastapi import APIRouter
from search.semantic_engine import semantic_search

router = APIRouter()

@router.get("/semantic-search")
def search(q: str):

    results = semantic_search(q)

    return {
        "query": q,
        "results": results
    }
