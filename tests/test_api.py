from fastapi.testclient import TestClient
from api.server import app

client = TestClient(app)

def test_api():

    response = client.get("/semantic-search?q=vegan snack")

    assert response.status_code == 200
