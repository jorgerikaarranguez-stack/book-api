from typing import Literal

from pydantic import BaseModel, Field


class BookCreate(BaseModel):
    """What the user sends when adding or updating a book."""

    title: str = Field(min_length=1, description="Required. The book's title.", examples=["Dune"])
    author: str = Field(min_length=1, description="Required. Who wrote it.", examples=["Frank Herbert"])
    genre: str | None = Field(default=None, description="Optional.", examples=["Sci-Fi"])
    status: Literal["to_read", "reading", "finished"] = Field(
        default="to_read", description="Optional. Your reading progress."
    )
    rating: int | None = Field(
        default=None, ge=1, le=5, description="Optional. A whole number from 1 to 5.", examples=[5]
    )


class Book(BookCreate):
    """What the API sends back: the same fields plus an id."""

    id: int = Field(description="Created automatically.", examples=[1])


class Message(BaseModel):
    """A short success message."""

    message: str = Field(examples=["Book deleted"])


class ErrorMessage(BaseModel):
    """What every error looks like."""

    detail: str = Field(description="What went wrong.", examples=["Book not found"])