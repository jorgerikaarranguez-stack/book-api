# Book API

## Project Overview
(WRITE THIS: 3 to 5 sentences)

## Architecture Diagram
```
Client  ───────>  API Server  ───────>  Database
(browser)  <───────  (FastAPI)  <───────  (SQLite, books.db)
```
The client sends a request, the API server checks it, and the database saves or finds the book.

## Setup Instructions
You need Python 3.14.

1. Get the project and open its folder in a terminal.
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
(WRITE THIS: one sentence for each question)

## Project Structure
- `app/main.py`: starts the API and handles bad requests
- `app/books.py`: the book endpoints
- `app/schemas.py`: the rules for what a book looks like
- `app/database.py`: the database connection
- `tests/test_books.py`: the unit tests
- `docs/openapi.json`: the API contract