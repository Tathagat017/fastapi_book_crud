from app.models.models import Book
from pydantic import BaseModel
from sqlmodel import Field

class BookResponseModel(Book):
    pass

class BookCreateModel(BaseModel):
    title: str = Field(..., min_length=1, max_length=200, description="Book title, required")
    author: str = Field(..., min_length=1, max_length=100, description="Author name, required")
    isbn: str
    description: str = Field(..., min_length=5, max_length=1000, description="Book description")

    model_config = {
        "json_schema_extra": {
            "example": {
                "title": "Learn FastAPI",
                "author": "John Doe",
                "isbn": "9781234567890",
                "description": "A great book about FastAPI and SQLModel.",
            }
        }
    }