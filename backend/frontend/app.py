import streamlit as st
import requests
import base64
from pathlib import Path

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="GitHub Issue Assistance",
    page_icon="🐙",
    layout="centered"
)

# ---------------- LOAD BACKGROUND IMAGE ----------------
def load_bg_image(image_path):
    img_bytes = Path(image_path).read_bytes()
    encoded = base64.b64encode(img_bytes).decode()
    return encoded

bg_image = load_bg_image("assets/bg.png")

# ---------------- CUSTOM CSS ----------------
st.markdown(f"""
<style>

/* ========== BACKGROUND ========== */
.stApp {{
    background-image: url("data:image/png;base64,{bg_image}");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    color: #ffffff !important;
}}

/* ========== CARDS ========== */
.card {{
    background: rgba(15, 23, 42, 0.92);
    padding: 24px;
    border-radius: 18px;
    box-shadow: 0 20px 40px rgba(0,0,0,0.45);
    margin-bottom: 22px;
    color: #ffffff !important;
}}

/* ========== INPUT LABELS ========== */
label,
span,
p,
div[data-testid="stWidgetLabel"] label {{
    color: #ffffff !important;
    font-weight: 600 !important;
}}

/* ========== INPUT FIELDS ========== */
input[type="text"],
input[type="number"],
textarea {{
    background-color: #020617 !important;
    color: #ffffff !important;
    border: 1px solid #334155 !important;
    border-radius: 10px !important;
}}

/* Placeholder */
input::placeholder {{
    color: #cbd5f5 !important;
}}

/* ========== BUTTON ========== */
.stButton button {{
    background: linear-gradient(135deg, #7c3aed, #2563eb);
    color: #ffffff !important;
    font-weight: 600;
    border-radius: 12px;
    border: none;
    padding: 10px 20px;
}}
.stButton button:hover {{
    background: linear-gradient(135deg, #8b5cf6, #3b82f6);
}}

/* ========== TAG LABELS ========== */
.label {{
    display: inline-block;
    padding: 6px 14px;
    margin: 6px 6px 0 0;
    background-color: #22c55e;
    color: #ffffff !important;
    border-radius: 999px;
    font-size: 13px;
    font-weight: 600;
}}

/* ========== PRIORITY COLORS ========== */
.priority-high {{ color: #f87171 !important; font-weight: 700; }}
.priority-medium {{ color: #fde047 !important; font-weight: 700; }}
.priority-low {{ color: #4ade80 !important; font-weight: 700; }}

/* ========== EXPANDER (RAW JSON HEADER) ========== */
div[data-testid="stExpander"] summary {{
    color: #ffffff !important;
    font-weight: 600;
}}
div[data-testid="stExpander"] svg {{
    fill: #ffffff !important;
}}

/* ========== JSON VIEW FIX ========== */
div[data-testid="stJson"] {{
    background-color: #020617 !important;
    color: #ffffff !important;
    border-radius: 12px;
}}

div[data-testid="stJson"] pre {{
    background-color: #020617 !important;
    color: #e5e7eb !important;
}}

div[data-testid="stJson"] span {{
    color: #93c5fd !important;
}}

/* Headings */
h1, h2, h3 {{
    color: #ffffff !important;
}}

</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("""
<div class="card">
<h1 style="text-align:center;">🐙 GitHub Issue Assistance</h1>
<p style="text-align:center; color:#cbd5f5;">
AI-powered analysis and prioritization of GitHub issues
</p>
</div>
""", unsafe_allow_html=True)

# ---------------- INPUT SECTION ----------------
st.markdown("<div class='card'>", unsafe_allow_html=True)

repo_url = st.text_input(
    "🔗 GitHub Repository or Issue URL",
    placeholder="https://github.com/langchain-ai/langchain/issues/1000"
)

issue_number = st.number_input(
    "🐞 Issue Number",
    min_value=1,
    step=1
)

analyze_btn = st.button("🚀 Analyze Issue")

st.markdown("</div>", unsafe_allow_html=True)

# ---------------- BACKEND CALL ----------------
if analyze_btn:
    if not repo_url or not issue_number:
        st.error("❌ Please enter both repository URL and issue number.")
    else:
        with st.spinner("🧠 AI is analyzing the issue..."):
            response = requests.post(
                "http://127.0.0.1:8000/analyze",
                params={
                    "repo_url": repo_url,
                    "issue_number": int(issue_number)
                }
            )

        if response.status_code != 200:
            st.error("⚠ Backend error: " + response.text)
        else:
            data = response.json()
            st.success("✅ Analysis Complete!")

            st.markdown(f"""
            <div class="card">
            <h3>📄 Summary</h3>
            <p>{data.get("summary","")}</p>
            </div>
            """, unsafe_allow_html=True)

            priority = data.get("priority_score","")

            if "5" in priority or "4" in priority:
                p_class = "priority-high"
            elif "3" in priority:
                p_class = "priority-medium"
            else:
                p_class = "priority-low"

            st.markdown(f"""
            <div class="card">
            <h3>🏷 Issue Type</h3>
            <p><strong>{data.get("type","")}</strong></p>

            <h3>🔥 Priority</h3>
            <p class="{p_class}">{priority}</p>
            </div>
            """, unsafe_allow_html=True)

            st.markdown("<div class='card'><h3>🧩 Suggested Labels</h3>", unsafe_allow_html=True)
            for label in data.get("suggested_labels", []):
                st.markdown(f"<span class='label'>{label}</span>", unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

            st.markdown(f"""
            <div class="card">
            <h3>⚠ Potential Impact</h3>
            <p>{data.get("potential_impact","")}</p>
            </div>
            """, unsafe_allow_html=True)

            # ✅ RAW JSON – NOW READABLE
            with st.expander("📦 View Raw JSON"):
                st.json(data)
