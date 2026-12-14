import streamlit as st

from ui.styles import inject_css
from ui.components import eyebrow, score_stamp, skill_chip_row, card, rule
from recommendation_engine import generate_recommendations

st.set_page_config(page_title="Analysis - Resume Genius", page_icon="📊", layout="wide", initial_sidebar_state="expanded")
inject_css()

eyebrow("Step 2")
st.title("Analysis")

if not st.session_state.get("resume_data"):
    st.warning("No resume submitted yet. Go to **Upload Resume** first.")
    st.stop()

domain = st.session_state["domain"]
confidence = st.session_state["confidence"]
overall_score = st.session_state["resume_score"]
skill_score = st.session_state["skill_score"]
missing_skills = st.session_state["missing_skills"]
resume_skills = st.session_state["resume_data"]["skills"]

# --- Resume score, with the predicted domain beside it ---
left, right = st.columns([1, 2], vertical_alignment="center")
with left:
    score_stamp(int(overall_score), label="RESUME SCORE")
with right:
    with card("Predicted domain"):
        st.markdown(f"### {domain}")
        st.caption(f"{confidence}% confidence")

rule()

# --- Skill-gap recommendations, same page ---
eyebrow("Skill gap recommendations")
st.write(f"**Skill match for {domain}:** {skill_score}%")

col1, col2 = st.columns(2)
with col1:
    st.markdown("**You have**")
    skill_chip_row(resume_skills, kind="match")
with col2:
    st.markdown("**Missing for this domain**")
    skill_chip_row(missing_skills, kind="missing")

if missing_skills:
    st.markdown("#### What to work on")
    for rec in generate_recommendations(missing_skills):
        st.markdown(f"- {rec}")
else:
    st.success("No missing skills for this domain.")

rule()
nav_left, nav_right = st.columns(2)
with nav_left:
    st.page_link("pages/1_Upload_Resume.py", label="Please re-upload resume if incorrect.", icon=":material/upload_file:")
with nav_right:
    st.page_link("pages/3_Courses.py", label="See recommended courses", icon=":material/arrow_forward:")
