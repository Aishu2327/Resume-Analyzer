import streamlit as st
#streamlit run App.py
from ui.styles import inject_css
from ui.components import eyebrow, card

st.set_page_config(page_title="Resume Genius", page_icon="📋", layout="wide", initial_sidebar_state="expanded")
inject_css()

for key, default in {
    "resume_path": None, "resume_data": None, "domain": None, "confidence": None,
    "all_probs": None, "skill_score": None, "missing_skills": None, "ats": None,
    "resume_score": None, "user_name": "", "user_email": "", "user_phone": "",
}.items():
    if key not in st.session_state:
        st.session_state[key] = default

with st.sidebar:
    st.markdown("### 📋 Resume Genius")
    st.caption("AI-powered resume analysis, ATS scoring & career recommendations")
    st.markdown("---")
    st.markdown("**Developed by** Aishwarya Rustagi")
    st.caption("Python 3.12 · NLP · Machine Learning · Streamlit")
    st.markdown("---")
    if st.session_state["resume_data"]:
        st.success("Resume loaded")
    else:
        st.info("No resume uploaded yet")

eyebrow("AI-Powered Resume Analysis")
st.title("Resume Genius")
st.write(
    "Upload a resume to get an ATS score, extracted skills, a predicted job "
    "domain, a skill-gap analysis against that domain, and targeted course "
    "recommendations."
)

col1, col2 = st.columns(2)
with col1:
    with card("How it works"):
        st.markdown(
            "1. **Upload Resume** -- enter your details, attach a PDF or DOCX, and press Submit\n"
            "2. **Analysis** -- your resume score, predicted domain, and skill-gap recommendations\n"
            "3. **Courses** -- targeted course suggestions for your domain"
        )

with col2:
    with card("Get started"):
        st.markdown("Use the **Start: Upload Your Resume** button below to begin the resume analysis process.")

st.markdown("")
st.page_link("pages/1_Upload_Resume.py", label="Start: upload your resume", icon=":material/upload_file:")
