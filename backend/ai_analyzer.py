import json
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "mistral"

def analyze_issue(issue):
    prompt = f"""
You are an AI assistant for GitHub issue analysis.

Return ONLY valid JSON in this exact format:

{{
  "summary": "",
  "type": "bug | feature_request | documentation | question | other",
  "priority_score": "1-5 with justification",
  "suggested_labels": ["", ""],
  "potential_impact": ""
}}

Title: {issue['title']}
Body: {issue['body']}
Comments: {issue['comments']}
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False
        },
        timeout=120
    )

    if response.status_code != 200:
        raise Exception(f"Ollama error: {response.text}")

    result = response.json()
    text = result.get("response", "").strip()

    start = text.find("{")
    end = text.rfind("}") + 1

    if start == -1 or end == -1:
        return {
            "summary": "LLM output could not be parsed.",
            "type": "other",
            "priority_score": "2 - unclear",
            "suggested_labels": ["needs-review"],
            "potential_impact": "Manual review required."
        }

    return json.loads(text[start:end])
