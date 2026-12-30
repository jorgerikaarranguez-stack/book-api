# Book API

## Project Overview
My Book API is for people who love reading books. Without it, they can forget which books they have already read. With my API, they can add books and track their status, so they always know what they want to read, are reading, or have finished.

## Architecture Diagram
```
Client  ───────>  API Server  ───────>  Database
(browser)  <───────  (FastAPI)  <───────  (SQLite, books.db)
```
The client sends a request, the API server checks it, and the database saves or finds the book.

## Setup Instructions
You need Python 3.14.

1. Download the project and open its folder:
   ```
   git clone https://github.com/jorgerikaarranguez-stack/book-api.git
   cd book-api
   ```
2. Create and turn on a virtual environment (Mac/Linux):
   ```
   python3.14 -m venv venv
   source venv/bin/activate
   ```
   On Windows, use `py -3.14 -m venv venv` and `venv\Scripts\activate`.
3. Install the tools: `pip install -r requirements.txt`
4. Start the API: `uvicorn app.main:app --reload`
5. Open http://127.0.0.1:8000/docs

To run the tests: `python -m pytest`

## Endpoints
| Method | URL | What it does | Success | Errors |
|---|---|---|---|---|
| POST | `/api/v1/books` | Add a book | 201 | 400 |
| GET | `/api/v1/books` | List all books | 200 | none |
| GET | `/api/v1/books/{book_id}` | Get one book | 200 | 400, 404 |
| PUT | `/api/v1/books/{book_id}` | Update a book | 200 | 400, 404 |
| DELETE | `/api/v1/books/{book_id}` | Delete a book | 200 | 400, 404 |

The full API contract is in `docs/openapi.json`, or at `/docs` while the API is running.

## API Design Choices
- **Version in the URL:** I put `/v1` in the URL so I can update the API later without breaking apps that already use it.
- **Clear resource names:** I named the URL `books` instead of `getBooks` because the HTTP method, like GET or DELETE, already says the action.
- **Status codes:** I return different status codes so users know what happened: 201 means the book was created, 400 means they sent bad data, and 404 means the book was not found.
- **SQLite:** I chose SQLite because it is easy to set up. It saves everything in one file, so there is no database to install.

## Project Structure
- `app/main.py`: starts the API and handles bad requests
- `app/books.py`: the book endpoints
- `app/schemas.py`: the rules for what a book looks like
- `app/database.py`: the database connection
- `tests/test_books.py`: the unit tests
- `docs/openapi.json`: the API contract
