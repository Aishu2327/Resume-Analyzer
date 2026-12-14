import random
import streamlit as st

from ui.styles import inject_css
from ui.components import eyebrow, card
from Courses import (
    ds_course, web_course, android_course, ios_course, uiux_course,
    finance_course, healthcare_course, education_course, business_course,
    creative_course, legal_course, resume_videos, interview_videos,
)

st.set_page_config(page_title="Courses - Resume Genius", page_icon="📚", layout="wide", initial_sidebar_state="expanded")
inject_css()

eyebrow("Step 3")
st.title("Recommended courses")

if not st.session_state.get("resume_data"):
    st.warning("No resume submitted yet. Go to **Upload Resume** first.")
    st.stop()

domain = st.session_state["domain"]

DOMAIN_COURSE_MAP = {
    "Software & IT": ds_course + web_course,
    "Design & Media": uiux_course,
    "Engineering & Core": android_course + ios_course,
    "Finance": finance_course,
    "Healthcare": healthcare_course,
    "Education": education_course,
    "Business & Management": business_course,
    "Creative Industries": creative_course,
    "Legal": legal_course,
}

course_list = DOMAIN_COURSE_MAP.get(domain)

if course_list:
    with card(f"Courses for {domain}"):
        max_reco = min(10, len(course_list))
        default_reco = min(5, max_reco)
        if max_reco > 1:
            no_of_reco = st.slider("Number of course recommendations:", 1, max_reco, default_reco)
        else:
            no_of_reco = 1
        shuffled = course_list[:]
        random.shuffle(shuffled)
        for name, link in shuffled[:no_of_reco]:
            st.markdown(f"- [{name}]({link})")
else:
    st.info(f"No curated course list yet for **{domain}**.")

st.markdown("---")
st.subheader("Bonus: resume writing tips")
st.video(random.choice(resume_videos))
st.subheader("Bonus: interview preparation")
st.video(random.choice(interview_videos))

st.markdown("---")
st.page_link("pages/2_Analysis.py", label="Back to your analysis", icon=":material/arrow_back:")
