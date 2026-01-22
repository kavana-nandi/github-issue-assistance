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
BASE_DIR = Path(__file__).parent
BG_IMAGE_PATH = BASE_DIR / "assets" / "bg.png"

def load_bg_image(image_path: Path):
    if not image_path.exists():
        st.error(f"Background image not found at: {image_path}")
        st.stop()
    return base64.b64encode(image_path.read_bytes()).decode()

bg_image = load_bg_image(BG_IMAGE_PATH)

# ---------------- CUSTOM CSS ----------------
st.markdown(
    f"""
    <style>
    .stApp {{
        background-image: url("data:image/png;base64,{bg_image}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
    }}

    label {{
        color: #ffffff !important;
        font-weight: 600;
    }}

    input, textarea {{
        background-color: rgba(255,255,255,0.95) !important;
        color: #111827 !important;
        border-radius: 10px !important;
    }}

    .card {{
        background: rgba(255,255,255,0.95);
        padding: 22px;
        border-radius: 16px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        margin-bottom: 22px;
        color: #111827;
    }}

    .label {{
        display: inline-block;
        padding: 6px 14px;
        margin: 6px 6px 0 0;
        background-color: #e0f2fe;
        color: #075985;
        border-radius: 999px;
        font-size: 13px;
        font-weight: 600;
    }}

    .priority-high {{ color: #dc2626; font-weight: 700; }}
    .priority-medium {{ color: #d97706; font-weight: 700; }}
    .priority-low {{ color: #16a34a; font-weight: 700; }}

    pre {{
        background-color: #0f172a !important;
        color: #e5e7eb !important;
        padding: 15px !important;
        border-radius: 10px !important;
    }}
    </style>
    """,
    unsafe_allow_html=True
)

# ---------------- HEADER ----------------
st.markdown(
    """
    <div class="card">
        <h1 style="text-align:center;">🐙 GitHub Issue Assistance</h1>
        <p style="text-align:center;">
            AI-powered analysis and prioritization of GitHub issues
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

# ---------------- INPUT ----------------
st.markdown("<div class='card'>", unsafe_allow_html=True)

repo_url = st.text_input(
    "🔗 GitHub Repository or Issue URL",
    placeholder="https://github.com/facebook/react"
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
            try:
                response = requests.get(
                    "http://127.0.0.1:8000/analyze",
                    params={
                        "repo_url": repo_url,
                        "issue_number": int(issue_number)
                    },
                    timeout=30
                )
            except Exception as e:
                st.error(f"❌ Backend not reachable: {e}")
                st.stop()

        if response.status_code != 200:
            st.error("⚠ Backend error: " + response.text)
        else:
            data = response.json()
            st.success("✅ Analysis Complete!")

            st.markdown(
                f"""
                <div class="card">
                    <h3>📄 Summary</h3>
                    <p>{data.get("summary","")}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

            priority = data.get("priority_score", "")
            p_class = (
                "priority-high" if "5" in priority or "4" in priority
                else "priority-medium" if "3" in priority
                else "priority-low"
            )

            st.markdown(
                f"""
                <div class="card">
                    <h3>🏷 Issue Type</h3>
                    <p><strong>{data.get("type","")}</strong></p>

                    <h3>🔥 Priority</h3>
                    <p class="{p_class}">{priority}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.markdown("<div class='card'><h3>🧩 Suggested Labels</h3>", unsafe_allow_html=True)
            for label in data.get("suggested_labels", []):
                st.markdown(f"<span class='label'>{label}</span>", unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

            st.markdown(
                f"""
                <div class="card">
                    <h3>⚠ Potential Impact</h3>
                    <p>{data.get("potential_impact","")}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

            with st.expander("📦 View Raw JSON"):
                st.json(data)
