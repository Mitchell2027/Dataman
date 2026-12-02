import pytest

import app as flask_app
from dataman.store import JsonFileStore

@pytest.fixture
def client(tmp_path, monkeypatch):
    test_store = JsonFileStore(tmp_path / "test_store.json")
    monkeypatch.setattr(flask_app, "STORE", test_store)
    flask_app.app.config["TESTING"] = True
    with flask_app.app.test_client() as client:
        yield client

def test_practice_correct_on_second_attempt(client):
    # Open practice page
    response = client.get("/practice")
    assert response.status_code == 200
    # First answer is incorrect
    response = client.post("/practice", data={"answer": "55"})
    assert response.status_code == 200
    assert b"one more attempt" in response.data
    # Second answer is correct
    response = client.post("/practice", data={"answer": "56"})
    assert response.status_code == 200
    assert b"Practice completed" in response.data
    # Verify both attempts appear in report
    response = client.get("/report")
    assert response.status_code == 200
    assert b"55" in response.data
    assert b"56" in response.data

def test_practice_reveals_answer_after_two_misses(client):
    client.get("/practice")
    # First incorrect answer
    response = client.post("/practice", data={"answer": "50"})
    assert b"one more attempt" in response.data
    # Second incorrect answer
    response = client.post("/practice", data={"answer": "60"})
    assert b"correct answer is 56" in response.data
    # Verify the report records two misses
    response = client.get("/report")
    assert response.status_code == 200
    assert b"two misses" in response.data