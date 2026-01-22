import requests

def fetch_github_issue(repo_url: str, issue_number: int):
    try:
        parts = repo_url.rstrip("/").split("/")
        owner, repo = parts[-2], parts[-1]

        issue_url = f"https://api.github.com/repos/{owner}/{repo}/issues/{issue_number}"

        issue_resp = requests.get(issue_url, timeout=10)
        if issue_resp.status_code != 200:
            raise Exception("GitHub issue not found")

        issue = issue_resp.json()

        comments_resp = requests.get(issue["comments_url"], timeout=10)
        comments = comments_resp.json() if comments_resp.status_code == 200 else []

        return {
            "title": issue.get("title", ""),
            "body": issue.get("body", ""),
            "comments": [c.get("body", "") for c in comments]
        }

    except requests.exceptions.Timeout:
        raise Exception("GitHub API timeout")
