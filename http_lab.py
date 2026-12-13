import httpx


def fetch_github_user(username: str) -> None:
    url = f"https://api.github.com/users/{username}"

    try:
        response = httpx.get(url)
    except httpx.RequestError as e:
        print(f"Network error while fetching '{username}': {e}")
        return

    print(f"\n--- GET User: {username} ---")
    print("Status Code:", response.status_code)
    print("Content-Type:", response.headers.get("content-type"))

    if response.status_code == 404:
        print(f"User '{username}' not found.")
        return

    data = response.json()
    print("Login:", data.get("login"))
    print("Public Repos:", data.get("public_repos"))


def simulate_create_post() -> None:
    url = "https://jsonplaceholder.typicode.com/posts"
    payload = {
        "title": "Day 3 HTTP Lab",
        "body": "Learning how JSON travels over POST requests",
        "userId": 1,
    }

    response = httpx.post(url, json=payload)

    print("\n--- POST Response ---")
    print("Status Code:", response.status_code)
    print("Response Body:", response.json())


if __name__ == "__main__":
    fetch_github_user("AnkanJU")
    fetch_github_user("this-user-definitely-does-not-exist-99999")
    simulate_create_post()