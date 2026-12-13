
from pydantic import BaseModel, Field, field_validator


class DocumentCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    content: str = Field(min_length=1)
    tags: list[str] = []

    @field_validator("title")
    @classmethod
    def validate_title(cls, value: str) -> str:
        value = value.strip()

        if len(value) < 3:
            raise ValueError("Title cannot be blank spaces")

        return value


class DocumentResponse(DocumentCreate):
    id: int = Field(gt=0)
