import pytest
from fastapi.testclient import TestClient

from app import database
from app.main import app

# Integration tests: these check the API, the rules and the database together

client = TestClient(app)

# A book we can reuse in every test
DUNE = {
    "title": "Dune",
    "author": "Frank Herbert",
    "genre": "Sci-Fi",
    "status": "to_read",
    "rating": 5,
}


@pytest.fixture(autouse=True)
def empty_database(tmp_path, monkeypatch):
    """Give each test its own empty database, so your real books are safe."""
    monkeypatch.setattr(database, "DATABASE_FILE", tmp_path / "test.db")
    database.create_table()


def test_create_book():
    response = client.post("/api/v1/books", json=DUNE)
    assert response.status_code == 201
    assert response.json() == {"id": 1, **DUNE}


def test_list_books():
    client.post("/api/v1/books", json=DUNE)
    response = client.get("/api/v1/books")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_one_book():
    client.post("/api/v1/books", json=DUNE)
    response = client.get("/api/v1/books/1")
    assert response.status_code == 200
    assert response.json()["title"] == "Dune"


def test_update_book():
    client.post("/api/v1/books", json=DUNE)
    changed_book = {**DUNE, "status": "finished"}
    response = client.put("/api/v1/books/1", json=changed_book)
    assert response.status_code == 200
    # Get it again to check the change was really saved
    assert client.get("/api/v1/books/1").json()["status"] == "finished"


def test_delete_book():
    client.post("/api/v1/books", json=DUNE)
    response = client.delete("/api/v1/books/1")
    assert response.status_code == 200
    # The book should be gone now
    assert client.get("/api/v1/books/1").status_code == 404


def test_missing_book_returns_404():
    response = client.get("/api/v1/books/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Book not found"}


def test_missing_title_returns_400():
    response = client.post("/api/v1/books", json={"author": "Frank Herbert"})
    assert response.status_code == 400
    assert response.json() == {"detail": "title: Field required"}


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"message": "ok"}