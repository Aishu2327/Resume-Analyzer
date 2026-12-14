import re

import streamlit as st

from ui.styles import inject_css
from ui.components import eyebrow, card
from config import UPLOADED_RESUMES_DIR, ALLOWED_RESUME_TYPES
from resume_engine import ResumeParser, calculate_ats_score, detect_experience_level
from resume_engine.skill_matcher import find_missing_skills, calculate_skill_score
from ml_models.predict_domain import predict_domain
from resume_score import calculate_resume_score

EMAIL_PATTERN = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
# Accepts optional +country code, then exactly 10 digits (with optional spaces/dashes)
PHONE_PATTERN = re.compile(r"^(?:\+\d{1,3}[-\s]?)?\d{10}$")


def _clean_phone(phone: str) -> str:
    """Strip spaces/dashes so the pattern check works regardless of formatting."""
    return re.sub(r"[\s-]", "", phone)

st.set_page_config(page_title="Upload Resume - Resume Genius", page_icon="📄", layout="wide", initial_sidebar_state="expanded")
inject_css()

eyebrow("Step 1")
st.title("Upload your resume")

# Widgets get stable keys. Their own state is dropped when you leave this page, so each
# run re-seeds them from the copy kept in session_state (user_name / user_email / user_phone).
for _field in ("user_name", "user_email", "user_phone"):
    st.session_state.setdefault(f"{_field}_input", st.session_state.get(_field, ""))

with card("Your details"):
    st.caption("These are used to personalize the report -- not extracted from the PDF.")
    col1, col2, col3 = st.columns(3)
    with col1:
        user_name = st.text_input("Full name*", key="user_name_input")
    with col2:
        user_email = st.text_input("Email*", key="user_email_input")
    with col3:
        user_phone = st.text_input("Phone number*", key="user_phone_input")

st.session_state["user_name"] = user_name
st.session_state["user_email"] = user_email
st.session_state["user_phone"] = user_phone

name_ok = bool(user_name.strip())
email_ok = bool(EMAIL_PATTERN.match(user_email.strip()))
phone_ok = bool(PHONE_PATTERN.match(_clean_phone(user_phone.strip())))

if user_email.strip() and not email_ok:
    st.error("That email doesn't look valid — check the format (e.g. name@example.com).")
if user_phone.strip() and not phone_ok:
    st.error("That phone number doesn't look valid — enter 10 digits, with an optional country code (e.g. +91 9876543210).")

details_complete = name_ok and email_ok and phone_ok

st.markdown("")
uploaded_file = st.file_uploader("PDF or DOCX", type=ALLOWED_RESUME_TYPES, disabled=not details_complete)

if not details_complete:
    st.info("Fill in your name, email, and phone number above to enable the upload box.")

# Submit is only clickable when the details are valid AND a resume is attached.
can_submit = details_complete and uploaded_file is not None
submit_clicked = st.button("Submit", type="primary", disabled=not can_submit)

if details_complete and uploaded_file is None:
    st.caption("Attach your resume to enable Submit.")

if submit_clicked and can_submit:
    with st.spinner("Reading and analyzing resume..."):
        safe_name = uploaded_file.name.replace("'", "").replace("/", "_")
        save_path = UPLOADED_RESUMES_DIR / safe_name
        with open(save_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        resume_data = ResumeParser(str(save_path)).get_extracted_data()
        text = resume_data["text"]

        domain, confidence, all_probs = predict_domain(text)
        missing_skills = find_missing_skills(resume_data["skills"], domain)
        skill_score = calculate_skill_score(resume_data["skills"], domain)
        ats = calculate_ats_score(text)
        overall_score = calculate_resume_score(skill_score, ats.total)
        level = detect_experience_level(text, resume_data["no_of_pages"])

    st.session_state.update({
        "resume_path": str(save_path), "resume_data": resume_data, "domain": domain,
        "confidence": confidence, "all_probs": all_probs, "skill_score": skill_score,
        "missing_skills": missing_skills, "ats": ats, "resume_score": overall_score,
        "experience_level": level, "submitted_name": uploaded_file.name,
    })

# Show the confirmation whenever the file currently attached is the one already analyzed,
# so it doesn't vanish on the next rerun.
if uploaded_file is not None and st.session_state.get("submitted_name") == uploaded_file.name:
    st.success(f"Uploaded successfully: {uploaded_file.name}")
    st.info("Click **Open Your Analysis** below to view your resume analysis report.")
    st.page_link("pages/2_Analysis.py", label="Open your analysis", icon=":material/arrow_forward:")
elif st.session_state.get("resume_data") and uploaded_file is None:
    st.info("A resume is already loaded from a previous submission. Attach a new file and press Submit to replace it.")
