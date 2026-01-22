def analyze_issue(issue_data: dict):
    text = (issue_data["title"] + " " + issue_data["body"]).lower()

    if "bug" in text or "error" in text or "crash" in text:
        issue_type = "bug"
        priority = "4 – Likely affects users and functionality."
    elif "feature" in text or "enhancement" in text:
        issue_type = "feature_request"
        priority = "3 – Requested improvement."
    elif "doc" in text:
        issue_type = "documentation"
        priority = "2 – Documentation related."
    else:
        issue_type = "question"
        priority = "2 – Informational request."

    return {
        "summary": issue_data["title"],
        "type": issue_type,
        "priority_score": priority,
        "suggested_labels": [issue_type, "github"],
        "potential_impact": "May affect users if unresolved." if issue_type == "bug" else "Low user impact."
    }
