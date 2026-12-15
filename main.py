import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class GitHubProfile(BaseModel):
    login: str
    public_repos: int
    html_url: str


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