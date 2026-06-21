import streamlit as st
import PyPDF2
from docx import Document
import re
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Personality Prediction System",
    page_icon="🧠",
    layout="wide"
)

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Space+Grotesk:wght@500;700&display=swap');

/* ── Background ── */
.stApp {
    background: radial-gradient(ellipse at 20% 10%, #0d1f3c 0%, #060b18 55%, #0a0e1a 100%);
    font-family: 'Inter', sans-serif;
}

#MainMenu, footer { visibility: hidden; }

/* ── Headings ── */
h1 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: #E0EFFF !important;
    font-size: 2.4rem !important;
    font-weight: 700 !important;
    text-align: center;
    text-shadow: 0 0 18px rgba(96,165,250,0.4);
    margin-bottom: 0.3rem !important;
}

h2, h3 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: #93C5FD !important;
    font-weight: 600 !important;
}

/* ── General text ── */
p, label, span, div, li {
    color: #CBD5E1 !important;
    font-family: 'Inter', sans-serif !important;
}

/* ── Info / Success / Warning banners ── */
[data-testid="stAlert"] {
    background: rgba(59,130,246,0.10) !important;
    border: 1px solid rgba(96,165,250,0.30) !important;
    border-radius: 12px !important;
    color: #BAD7FF !important;
}

[data-testid="stSuccess"] {
    background: rgba(16,185,129,0.10) !important;
    border: 1px solid rgba(52,211,153,0.30) !important;
    border-radius: 12px !important;
    color: #6EE7B7 !important;
}

/* ── Upload Box ── */
[data-testid="stFileUploader"] {
    border: 2px dashed rgba(96,165,250,0.45) !important;
    border-radius: 16px !important;
    padding: 22px !important;
    background: linear-gradient(135deg, rgba(14,30,60,0.9), rgba(20,40,80,0.55)) !important;
}

[data-testid="stFileUploader"] label,
[data-testid="stFileUploader"] label p {
    color: #93C5FD !important;
    font-weight: 600 !important;
    font-size: 1rem !important;
}

[data-testid="stFileUploaderDropzoneInstructions"] span,
[data-testid="stFileUploaderDropzoneInstructions"] small {
    color: #64748B !important;
}

[data-testid="stFileUploader"] button,
[data-testid="stFileUploaderDropzone"] button {
    background: linear-gradient(135deg, #1D4ED8, #3B82F6) !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.45rem 1.8rem !important;
    box-shadow: 0 3px 12px rgba(59,130,246,0.4) !important;
    position: relative !important;
    overflow: hidden !important;
}

[data-testid="stFileUploader"] button span,
[data-testid="stFileUploaderDropzone"] button span,
[data-testid="stFileUploader"] button p,
[data-testid="stFileUploaderDropzone"] button p {
    visibility: hidden !important;
    font-size: 0 !important;
    width: 0 !important;
    height: 0 !important;
    overflow: hidden !important;
}

[data-testid="stFileUploader"] button::after,
[data-testid="stFileUploaderDropzone"] button::after {
    content: "Browse File" !important;
    visibility: visible !important;
    color: #EFF6FF !important;
    font-size: 0.9rem !important;
    font-weight: 600 !important;
    font-family: 'Inter', sans-serif !important;
    position: absolute !important;
    left: 50% !important;
    top: 50% !important;
    transform: translate(-50%, -50%) !important;
    white-space: nowrap !important;
}

/* ── Metric Cards ── */
[data-testid="metric-container"] {
    background: linear-gradient(135deg, #0f2042, #172a50) !important;
    border-radius: 14px !important;
    padding: 18px !important;
    border: 1px solid rgba(96,165,250,0.22) !important;
    box-shadow: 0 4px 20px rgba(0,0,0,0.4) !important;
}

[data-testid="stMetricValue"] {
    color: #34D399 !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-size: 1.9rem !important;
    font-weight: 700 !important;
}

[data-testid="stMetricLabel"] {
    color: #93C5FD !important;
    font-weight: 600 !important;
}

/* ── Text Area ── */
[data-testid="stTextArea"] textarea {
    background: rgba(15,32,66,0.85) !important;
    border: 1px solid rgba(96,165,250,0.25) !important;
    border-radius: 12px !important;
    color: #CBD5E1 !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.88rem !important;
}

/* ── Divider ── */
hr {
    border-color: rgba(96,165,250,0.15) !important;
    margin: 1.5rem 0 !important;
}

/* ── Footer ── */
.footer {
    text-align: center;
    color: #4B6A8A !important;
    font-size: 0.85rem;
    letter-spacing: 0.3px;
}

.footer span { color: #60A5FA !important; }

</style>
""", unsafe_allow_html=True)

st.title("🧠 Personality Prediction Through CV Analysis")
st.markdown(
    "<p style='text-align:center; color:#7FA8D4; margin-top:-10px;'>"
    "Upload your CV and discover personality traits using NLP-based analysis."
    "</p>",
    unsafe_allow_html=True
)

uploaded_file = st.file_uploader("Upload CV", type=["pdf", "docx", "txt"])

text = ""

if uploaded_file is not None:

    if uploaded_file.name.endswith(".pdf"):
        pdf_reader = PyPDF2.PdfReader(uploaded_file)
        for page in pdf_reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted

    elif uploaded_file.name.endswith(".docx"):
        doc = Document(uploaded_file)
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"

    elif uploaded_file.name.endswith(".txt"):
        text = uploaded_file.read().decode("utf-8", errors="ignore")

    text_lower = text.lower()

    openness_keywords       = ["creative","innovation","research","learning","design","project","development"]
    conscientious_keywords  = ["organized","management","planning","responsible","leadership","analysis"]
    extraversion_keywords   = ["team","communication","presentation","speaker","public","collaboration"]
    agreeableness_keywords  = ["support","help","volunteer","customer","service","cooperation"]
    stability_keywords      = ["security","soc","cybersecurity","monitoring","incident","risk"]

    def calculate_score(keywords):
        score = 0
        for word in keywords:
            score += len(re.findall(word, text_lower))
        return min(score * 10, 100)

    openness         = calculate_score(openness_keywords)
    conscientiousness = calculate_score(conscientious_keywords)
    extraversion     = calculate_score(extraversion_keywords)
    agreeableness    = calculate_score(agreeableness_keywords)
    stability        = calculate_score(stability_keywords)

    resume_score = int((openness + conscientiousness + extraversion + agreeableness + stability) / 5)

    st.success("✅ CV analyzed successfully!")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("📄 Resume Score", f"{resume_score}/100")
    with col2:
        st.metric("💡 Openness", f"{openness}%")
    with col3:
        st.metric("🎯 Conscientiousness", f"{conscientiousness}%")

    st.subheader("📊 Personality Traits")

    traits_df = pd.DataFrame({
        "Trait": ["Openness","Conscientiousness","Extraversion","Agreeableness","Emotional Stability"],
        "Score": [openness, conscientiousness, extraversion, agreeableness, stability]
    })

    chart = px.bar(
        traits_df, x="Trait", y="Score",
        title="Personality Analysis",
        color="Score",
        color_continuous_scale=["#1D4ED8", "#3B82F6", "#34D399"],
        template="plotly_dark"
    )
    chart.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(15,32,66,0.6)",
        font=dict(color="#CBD5E1", family="Inter"),
        title_font=dict(color="#93C5FD", size=18),
        coloraxis_showscale=False,
        xaxis=dict(gridcolor="rgba(96,165,250,0.1)"),
        yaxis=dict(gridcolor="rgba(96,165,250,0.1)", range=[0,100]),
    )
    chart.update_traces(marker_line_width=0)

    st.plotly_chart(chart, use_container_width=True)

    average_score = (openness + conscientiousness + extraversion + agreeableness + stability) / 5

    if average_score >= 80:
        personality = "Analytical Leader"
        careers = ["Cybersecurity Analyst","SOC Analyst","DFIR Analyst","Security Engineer"]
    elif average_score >= 60:
        personality = "Strategic Professional"
        careers = ["Business Analyst","Project Manager","Team Leader","Operations Specialist"]
    else:
        personality = "Developing Professional"
        careers = ["Junior Analyst","Support Specialist","Associate Professional"]

    st.subheader("🧠 Predicted Personality Type")
    st.success(f"**{personality}**")

    st.subheader("💼 Recommended Careers")
    for career in careers:
        st.write(f"✅ {career}")

    st.subheader("🤖 AI Analysis Summary")
    summary = f"""
    Based on the uploaded CV, the system predicts that the candidate
    demonstrates characteristics associated with a {personality}.

    Strength Areas:
    • Openness: {openness}%
    • Conscientiousness: {conscientiousness}%
    • Extraversion: {extraversion}%
    • Agreeableness: {agreeableness}%
    • Emotional Stability: {stability}%

    The candidate appears suitable for professional environments
    that require communication, leadership, collaboration,
    analytical thinking, and responsibility.
    """
    st.info(summary)

    st.subheader("📄 Extracted CV Text")
    st.text_area("", text[:5000], height=300)

st.markdown("---")
st.markdown(
    """<div class="footer">
    🚀 Built with <span>Machine Learning</span> • <span>NLP</span> • <span>Streamlit</span>
    </div>""",
    unsafe_allow_html=True
)