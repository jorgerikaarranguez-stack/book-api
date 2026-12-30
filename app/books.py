from fastapi import APIRouter, HTTPException

from app.database import get_connection
from app.schemas import Book, BookCreate, ErrorMessage, Message

# Every URL in this file starts with /api/v1/books
router = APIRouter(prefix="/api/v1/books", tags=["Books"])

# Error examples shown on the /docs page
BAD_REQUEST = {
    400: {
        "model": ErrorMessage,
        "description": "Bad Request: something you sent is missing or not valid",
        "content": {"application/json": {"example": {"detail": "title: Field required"}}},
    }
}
NOT_FOUND = {
    404: {
        "model": ErrorMessage,
        "description": "Not Found: there is no book with this id",
        "content": {"application/json": {"example": {"detail": "Book not found"}}},
    }
}


@router.post("", status_code=201, responses=BAD_REQUEST)
def create_book(book: BookCreate) -> Book:
    """Add a new book. Only `title` and `author` are required."""
    connection = get_connection()
    cursor = connection.execute(
        "INSERT INTO books (title, author, genre, status, rating) VALUES (?, ?, ?, ?, ?)",
        (book.title, book.author, book.genre, book.status, book.rating),
    )
    connection.commit()
    connection.close()
    return Book(id=cursor.lastrowid, **book.model_dump())


@router.get("")
def list_books() -> list[Book]:
    """Get all books. Returns an empty list if there are none."""
    connection = get_connection()
    rows = connection.execute("SELECT * FROM books").fetchall()
    connection.close()
    return [Book(**dict(row)) for row in rows]


@router.get("/{book_id}", responses=BAD_REQUEST | NOT_FOUND)
def get_book(book_id: int) -> Book:
    """Get one book by its id."""
    connection = get_connection()
    row = connection.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()
    connection.close()
    # No row means there is no book with this id
    if row is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return Book(**dict(row))


@router.put("/{book_id}", responses=BAD_REQUEST | NOT_FOUND)
def update_book(book_id: int, book: BookCreate) -> Book:
    """Replace all the details of a book. Optional fields you leave out are reset."""
    connection = get_connection()
    cursor = connection.execute(
        "UPDATE books SET title = ?, author = ?, genre = ?, status = ?, rating = ? WHERE id = ?",
        (book.title, book.author, book.genre, book.status, book.rating, book_id),
    )
    connection.commit()
    connection.close()
    # rowcount is how many books were changed
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Book not found")
    return Book(id=book_id, **book.model_dump())


@router.delete("/{book_id}", responses=BAD_REQUEST | NOT_FOUND)
def delete_book(book_id: int) -> Message:
    """Delete a book. This can't be undone."""
    connection = get_connection()
    cursor = connection.execute("DELETE FROM books WHERE id = ?", (book_id,))
    connection.commit()
    connection.close()
    # rowcount is how many books were deleted
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Book not found")
    return Message(message="Book deleted")