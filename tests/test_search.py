from search.semantic_engine import semantic_search

def test_search():

    results = semantic_search("protein snack")

    assert len(results) > 0
