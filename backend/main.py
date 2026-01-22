from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from github_utils import fetch_github_issue
from ai_analyzer import analyze_issue

app = FastAPI()

# Allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/analyze")
def analyze(repo_url: str, issue_number: int):
    try:
        # Step 1: Fetch issue from GitHub
        issue_data = fetch_github_issue(repo_url, issue_number)

        # Step 2: Analyze using LLM
        analysis = analyze_issue(issue_data)

        return analysis

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
