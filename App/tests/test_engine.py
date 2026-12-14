import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from resume_engine.ats import calculate_ats_score, detect_experience_level
from resume_engine.skill_matcher import find_missing_skills, calculate_skill_score
from resume_engine.skills import extract_all_skills, extract_domain_skills


def test_ats_score_requires_actual_keyword_not_just_truthy_bug():
    text = "Education: B.Tech CSE\nSkills: Python, SQL\nProjects: built stuff"
    result = calculate_ats_score(text)
    assert "Objective/Summary" not in result.present
    assert "Objective/Summary" in result.missing


def test_ats_score_full_resume():
    text = (
        "Summary: aspiring engineer\nEducation: B.Tech\nExperience: intern at Acme\n"
        "Internship: 3 months\nSkills: Python, SQL\nHobbies: chess\nInterests: robotics\n"
        "Achievements: won hackathon\nCertifications: AWS\nProjects: resume analyzer"
    )
    result = calculate_ats_score(text)
    assert result.total == 100
    assert result.missing == []


def test_experience_level_detection():
    assert detect_experience_level("some internship experience", 1) == "Intermediate"
    assert detect_experience_level("just skills and education", 1) == "Fresher"
    assert detect_experience_level("anything", 0) == "NA"


def test_skill_matcher_against_software_domain():
    found = ["Python", "SQL"]
    missing = find_missing_skills(found, "Software & IT")
    assert "Python" not in missing
    assert "Docker" in missing
    score = calculate_skill_score(found, "Software & IT")
    assert 0 < score < 100


def test_extract_skills_across_domains():
    text = "Experienced in Python, Figma, and Financial Modeling."
    skills = extract_all_skills(text)
    assert "Python" in skills
    assert "Figma" in skills
    assert "Financial Modeling" in skills
    design_only = extract_domain_skills(text, "Design & Media")
    assert design_only == ["Figma"]
