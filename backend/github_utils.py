import requests

def fetch_github_issue(repo_url: str, issue_number: int):
    """
    Fetches title, body, and comments for ANY public GitHub repository issue
    """

    # Convert full URL → owner/repo
    # Example: https://github.com/facebook/react → facebook/react
    repo_path = repo_url.replace("https://github.com/", "").strip("/")

    issue_api_url = f"https://api.github.com/repos/{repo_path}/issues/{issue_number}"
    comments_api_url = f"{issue_api_url}/comments"

    issue_response = requests.get(issue_api_url)
    comments_response = requests.get(comments_api_url)

    if issue_response.status_code != 200:
        raise Exception("GitHub issue not found or repository is invalid")

    issue_data = issue_response.json()
    comments_data = comments_response.json() if comments_response.status_code == 200 else []

    return {
        "title": issue_data.get("title", ""),
        "body": issue_data.get("body", ""),
        "comments": [comment["body"] for comment in comments_data]
    }
