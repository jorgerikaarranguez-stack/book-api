# Book API

[![CI/CD](https://github.com/jorgerikaarranguez-stack/book-api/actions/workflows/ci-cd.yml/badge.svg)](https://github.com/jorgerikaarranguez-stack/book-api/actions/workflows/ci-cd.yml)

**Live API:** https://book-api-z59h.onrender.com/docs

The free hosting plan sleeps when nobody is using it, so the first visit can take about a minute. Saved books are cleared when it sleeps or a new version is deployed.

## Project Overview
My Book API is for people who love reading books. Without it, they can forget which books they have already read. With my API, they can add books and track their status, so they always know what they want to read, are reading, or have finished.

## Architecture Diagram
```
Client  ───────>  API Server  ───────>  Database
(browser)  <───────  (FastAPI)  <───────  (SQLite, books.db)
```
The client sends a request, the API server checks it, and the database saves or finds the book.

## CI/CD Pipeline

### Tools
| Job | Tool | Why |
|---|---|---|
| CI/CD platform | GitHub Actions | The code is already on GitHub |
| Package | Docker | The API runs the same way everywhere |
| Image storage | GitHub Container Registry | It works with GitHub Actions |
| Deployment target | Render | It has a free plan and runs Docker images |

### What the pipeline does
```
Push to main → Build Docker image → Run tests → Save image → Deploy to Render → Health check
```
1. **Trigger:** The pipeline starts when code is pushed to `main` or a `feature/` branch.
2. **Build:** It builds a Docker image of the API.
3. **Test:** It runs all unit and integration tests inside the image. If a test fails, the pipeline stops and nothing is deployed.
4. **Artifact:** It saves the tested image to GitHub Container Registry.
5. **Gate:** Only the `main` branch is deployed, and only after the tests pass.
6. **Deploy:** It tells Render to run the new image.
7. **Health check:** It calls `/health` on the live API until the new version answers. If it doesn't answer in about 10 minutes, the pipeline fails.

The pipeline is in `.github/workflows/ci-cd.yml`.

### How to start the pipeline manually
1. Open the **Actions** tab on GitHub.
2. Click **CI/CD** on the left.
3. Click **Run workflow**, choose `main`, and click the green **Run workflow** button.

### Pipeline settings
These are saved in the GitHub repository under **Settings → Secrets and variables → Actions**.

| Name | Type | What it is |
|---|---|---|
| `RENDER_DEPLOY_HOOK_URL` | Secret | The private link that starts a deployment on Render |
| `RENDER_URL` | Variable | The address of the live API |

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

To save the books in a different file, set the `DATABASE_FILE` environment variable. The default is `books.db`.

## Tests
Run all the tests with `python -m pytest`.

- **Unit tests** (`tests/test_schemas.py`) check the book rules on their own, such as ratings from 1 to 5.
- **Integration tests** (`tests/test_books.py`) check that the API, the rules and the database work together.

## Endpoints
| Method | URL | What it does | Success | Errors |
|---|---|---|---|---|
| POST | `/api/v1/books` | Add a book | 201 | 400 |
| GET | `/api/v1/books` | List all books | 200 | none |
| GET | `/api/v1/books/{book_id}` | Get one book | 200 | 400, 404 |
| PUT | `/api/v1/books/{book_id}` | Update a book | 200 | 400, 404 |
| DELETE | `/api/v1/books/{book_id}` | Delete a book | 200 | 400, 404 |
| GET | `/health` | Check that the API is working | 200 | none |

The full API contract is in `docs/openapi.json`, or at `/docs` while the API is running.

## API Design Choices
- **Version in the URL:** I put `/v1` in the URL so I can update the API later without breaking apps that already use it.
- **Clear resource names:** I named the URL `books` instead of `getBooks` because the HTTP method, like GET or DELETE, already says the action.
- **Status codes:** I return different status codes so users know what happened: 201 means the book was created, 400 means they sent bad data, and 404 means the book was not found.
- **SQLite:** I chose SQLite because it is easy to set up. It saves everything in one file, so there is no database to install.

## Project Structure
- `app/main.py`: starts the API, handles bad requests and has the health check
- `app/books.py`: the book endpoints
- `app/schemas.py`: the rules for what a book looks like
- `app/database.py`: the database connection
- `tests/`: the unit and integration tests
- `docs/openapi.json`: the API contract
- `Dockerfile`: how to package the API
- `.github/workflows/ci-cd.yml`: the CI/CD pipeline