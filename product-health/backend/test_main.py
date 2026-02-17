from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_root():
    # Since we might or might not have frontend built in test env, check status code
    response = client.get("/")
    assert response.status_code == 200

def test_get_scorecard():
    response = client.get("/api/health-scorecard")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert "detail" in data[0]
    assert "name" in data[0]["detail"]
