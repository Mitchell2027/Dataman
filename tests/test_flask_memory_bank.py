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

def test_add_problem_to_memory_bank(client):
    response = client.post(
        "/memory-bank",
        data={"problem": "6 x 6"}
    )
    assert response.status_code == 200
    assert b"Problem added to Memory Bank!" in response.data
    assert b"6 x 6" in response.data

def test_duplicate_problem_is_rejected(client):
    client.post("/memory-bank", data={"problem": "6 x 6"})
    response = client.post(
        "/memory-bank",
        data={"problem": "6 x 6"}
    )
    assert b"already in Memory Bank" in response.data
    assert response.data.count(b"6 x 6") == 1

def test_invalid_problem_is_rejected(client):
    response = client.post(
        "/memory-bank",
        data={"problem": "hello"}
    )
    assert b"Please type a problem" in response.data

def test_memory_bank_limit_is_ten(client):
    for number in range(1, 11):
        response = client.post(
            "/memory-bank",
            data={"problem": f"{number} + 100"}
        )
    assert b"10/10" in response.data
    response = client.post(
        "/memory-bank",
        data={"problem": "50 + 100"}
    )
    assert b"Memory Bank is full" in response.data
    assert b"10/10" in response.data
