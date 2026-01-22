from fastapi import FastAPI, HTTPException
from github_utils import fetch_github_issue
from ai_analyzer import analyze_issue

app = FastAPI()

@app.get("/")
def health():
    return {"status": "Backend is running"}

@app.get("/analyze")
def analyze(repo_url: str, issue_number: int):
    try:
        issue_data = fetch_github_issue(repo_url, issue_number)
        return analyze_issue(issue_data)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
