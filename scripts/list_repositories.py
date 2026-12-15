import requests

USERNAME = "SandraSaju07"

url =f"https://api.github.com/users/{USERNAME}/repos"

params = {
    "sort": "updated",
    "per_page": 10
}

response = requests.get(url, params=params, timeout=30)

# Raise an exception if the API request fails
response.raise_for_status()

repositories = response.json()

print(f"Recently updated repositories of '{USERNAME}'")

for repo in repositories:
    print(f"Repository Name: {repo['name']}")
    print(f"Description: {repo['description']}")
    print(f"Last updated: {repo['updated_at']}")
    print("-" * 40)