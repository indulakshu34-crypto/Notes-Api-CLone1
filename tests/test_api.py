
import pytest
from app import app, notes


@pytest.fixture
def client():
    notes.clear()
    import app as api
    api.next_id = 1

    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client

    notes.clear()


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json == {"status": "ok"}


def test_get_notes(client):
    response = client.get("/notes")
    assert response.status_code == 200
    assert response.json == []


def test_add_note(client):
    response = client.post(
        "/notes",
        json={"text": "Learn CI/CD"}
    )
    assert response.status_code == 201
    assert response.json["text"] == "Learn CI/CD"


def test_add_empty_note(client):
    response = client.post(
        "/notes",
        json={"text": ""}
    )
    assert response.status_code == 400
    assert response.json == {"error": "text is required"}


def test_delete_note(client):
    response = client.post(
        "/notes",
        json={"text": "Test deletion"}
    )
    note_id = response.json["id"]

    response = client.delete(f"/notes/{note_id}")
    assert response.status_code == 200
    assert response.json == {
        "message": "Note deleted successfully"
    }


def test_delete_nonexistent_note(client):
    response = client.delete("/notes/999")
    assert response.status_code == 404
    assert response.json == {"error": "Note not found"}
