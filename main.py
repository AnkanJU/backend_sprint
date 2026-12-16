import httpx
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI()


class GitHubProfile(BaseModel):
    login: str
    public_repos: int
    html_url: str


class NoteCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    body: str = Field(min_length=1)


class NoteResponse(NoteCreate):
    id: int


notes_db: list[dict] = []


@app.get("/")
def read_root():
    return {"message": "FastAPI server is running"}


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/github/{username}", response_model=GitHubProfile)
def get_github_profile(username: str):
    url = f"https://api.github.com/users/{username}"

    try:
        response = httpx.get(url)
    except httpx.RequestError:
        raise HTTPException(
            status_code=502,
            detail="Failed to reach upstream GitHub API",
        )

    if response.status_code == 404:
        raise HTTPException(
            status_code=404,
            detail=f"GitHub user '{username}' not found",
        )

    if response.status_code != 200:
        raise HTTPException(
            status_code=502,
            detail=f"GitHub API returned unexpected status {response.status_code}",
        )

    return response.json()


@app.post(
    "/notes",
    response_model=NoteResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_note(note: NoteCreate):
    new_note = {
        "id": len(notes_db) + 1,
        **note.model_dump(),
    }
    notes_db.append(new_note)
    return new_note


@app.get("/notes", response_model=list[NoteResponse])
def list_notes():
    return notes_db