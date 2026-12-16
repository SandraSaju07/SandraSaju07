
import os
import requests
from datetime import datetime, timezone
from pathlib import Path

USERNAME = "SandraSaju07"

API_URL = f"https://api.github.com/users/{USERNAME}/repos"

headers = {
    "Accept": "application/vnd.github+json"
}

# Use the workflow token when available.
token = os.getenv("GITHUB_TOKEN")

if token:
    headers["Authorization"] = f"Bearer {token}"

params = {
    "sort": "updated",
    "direction": "desc",
    "per_page": 100,
}

response = requests.get(
    API_URL,
    headers=headers,
    params=params,
    timeout=30,
)

response.raise_for_status()

repositories = response.json()

# Exclude forks and archived repositories.
repositories = [
    repo for repo in repositories
    if not repo["fork"] and not repo["archived"]
]

# Keep the 10 most recently updated repositories.
repositories = repositories[:10]

generated_at = datetime.now(timezone.utc).strftime(
    "%Y-%m-%d %H:%M UTC"
)

lines = [
    "# GitHub Activity Report",
    "",
    f"Last updated: {generated_at}",
    "",
    "## Recently Updated Repositories",
    "",
]

for repo in repositories:
    name = repo["name"]
    description = repo["description"] or "No description available."
    url = repo["html_url"]
    language = repo["language"] or "Not specified"
    stars = repo["stargazers_count"]

    lines.extend([
        f"### [{name}]({url})",
        "",
        description,
        "",
        f"- Primary language: {language}",
        f"- Stars: {stars}",
        "",
    ])

output = "\n".join(lines)

Path("automated_README.md").write_text(
    output,
    encoding="utf-8",
)

print(f"Generated report with {len(repositories)} repositories.")