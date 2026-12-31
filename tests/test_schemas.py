import pytest
from pydantic import ValidationError

from app.schemas import BookCreate

# Unit tests: these check the book rules on their own, without the API


def test_status_starts_as_to_read():
    book = BookCreate(title="Dune", author="Frank Herbert")
    assert book.status == "to_read"


@pytest.mark.parametrize("rating", [1, 5])
def test_good_ratings_are_accepted(rating):
    book = BookCreate(title="Dune", author="Frank Herbert", rating=rating)
    assert book.rating == rating


@pytest.mark.parametrize("rating", [0, 6])
def test_bad_ratings_are_rejected(rating):
    with pytest.raises(ValidationError):
        BookCreate(title="Dune", author="Frank Herbert", rating=rating)


def test_unknown_status_is_rejected():
    with pytest.raises(ValidationError):
        BookCreate(title="Dune", author="Frank Herbert", status="lost")


def test_empty_title_is_rejected():
    with pytest.raises(ValidationError):
        BookCreate(title="", author="Frank Herbert")