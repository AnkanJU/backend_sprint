
from helpers import clean_tags, safe_get_item


# 1. Create mock data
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


# 2. Test clean_tags()
cleaned_tags = clean_tags(documents[0]["tags"])
print("Cleaned tags:", cleaned_tags)


# 3. Test safe_get_item() - Happy path
document = safe_get_item(documents, 1)
print("Found document:", document)


# 4. Test safe_get_item() - Error path
try:
    safe_get_item(documents, 99)

except ValueError as e:
    print(f"Handled cleanly: {e}")
