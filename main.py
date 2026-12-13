
from helpers import clean_tags, safe_get_item
from config import settings
from schemas import DocumentCreate, DocumentResponse
from pydantic import ValidationError


# 1. Print application settings
print("Application Name:", settings.app_name)


# 2. Create mock data
documents = [
    {
        "id": 1,
        "title": "Intro to FastAPI",
        "tags": [" Python ", "API", ""]
    },
    {
        "id": 2,
        "title": "Learning PostgreSQL",
        "tags": [" Database ", "SQL"]
    },
    {
        "title": "Docker Basics",
        "tags": ["Docker", "Containers"]
    }
]


# 3. Test clean_tags()
cleaned_tags = clean_tags(documents[0]["tags"])
print("Cleaned tags:", cleaned_tags)


# 4. Test safe_get_item() - Happy path
document = safe_get_item(documents, 1)
print("Found document:", document)


# 5. Test safe_get_item() - Error path
try:
    safe_get_item(documents, 99)

except ValueError as e:
    print(f"Handled cleanly: {e}")


# 6. Test DocumentResponse - Valid data
valid_document = {
    "id": 1,
    "title": "Learning FastAPI",
    "content": "FastAPI is a Python framework.",
    "tags": ["python", "backend"]
}

validated_document = DocumentResponse(**valid_document)
print("Valid document:", validated_document)


# 7. Test DocumentResponse - Invalid data
invalid_document = {
    "id": -5,
    "title": "   ",
    "content": "Some content",
    "tags": ["python"]
}

try:
    DocumentResponse(**invalid_document)

except ValidationError as e:
    print("Validation errors:", e.errors())
