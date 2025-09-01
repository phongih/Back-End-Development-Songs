import pytest
from app import app

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def test_health(client):
    rv = client.get("/health")
    assert rv.status_code == 200
    assert rv.get_json() == {"status": "OK"}

def test_get_song(client):
    rv = client.get("/songs/1")
    assert rv.status_code == 200
    data = rv.get_json()
    assert data["id"] == 1

def test_put_song(client):
    rv = client.put("/songs/1", json={"title": "Updated"})
    assert rv.status_code == 200
    assert rv.get_json()["title"] == "Updated"

def test_delete_song(client):
    rv = client.delete("/songs/2")
    assert rv.status_code == 200
    assert rv.get_json()["result"] == "deleted"
