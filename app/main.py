from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse

from app.books import router
from app.database import create_table, get_connection
from app.schemas import Message

# Create the API
app = FastAPI(
    title="Book API",
    version="1.0.0",
    description="Keep track of the books you want to read, are reading, and have finished.",
)

# Make sure the database table exists
create_table()

# Add all the book endpoints
app.include_router(router)


# When the user sends bad data, answer with 400 and a clear message
@app.exception_handler(RequestValidationError)
def handle_bad_request(request: Request, error: RequestValidationError):
    first_error = error.errors()[0]
    field = first_error["loc"][-1]
    message = first_error["msg"]
    return JSONResponse(status_code=400, content={"detail": f"{field}: {message}"})


# When someone visits "/", show the home page
@app.get("/", include_in_schema=False)
def home() -> FileResponse:
    return FileResponse(Path(__file__).parent / "home.html")


# The CI/CD pipeline uses this to check that the live API works
@app.get("/health", tags=["Home"])
def health() -> Message:
    """Check that the API and its database are working."""
    connection = get_connection()
    connection.execute("SELECT 1 FROM books LIMIT 1")
    connection.close()
    return Message(message="ok")


# FastAPI lists a 422 error on /docs by default. We return 400 instead, so remove it.
default_openapi = app.openapi


def openapi_without_422():
    schema = default_openapi()
    for path in schema["paths"].values():
        for endpoint in path.values():
            endpoint["responses"].pop("422", None)
    schema["components"]["schemas"].pop("HTTPValidationError", None)
    schema["components"]["schemas"].pop("ValidationError", None)
    return schema


app.openapi = openapi_without_422