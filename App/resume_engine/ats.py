"""ATS (Applicant Tracking System) score calculation. Correct boolean logic —
each keyword is checked individually, not chained with buggy 'or' truthy strings."""

from __future__ import annotations

from dataclasses import dataclass, field

from resume_engine.constants import SECTION_KEYWORDS

SECTION_WEIGHTS = {
    "objective_or_summary": 6, "education": 12, "experience": 16,
    "internship": 6, "skills": 7, "hobbies": 4, "interests": 5,
    "achievements": 13, "certifications": 12, "projects": 19,
}

SECTION_LABELS = {
    "objective_or_summary": "Objective/Summary", "education": "Education",
    "experience": "Experience", "internship": "Internships", "skills": "Skills",
    "hobbies": "Hobbies", "interests": "Interests", "achievements": "Achievements",
    "certifications": "Certifications", "projects": "Projects",
}


@dataclass
class ScoreBreakdown:
    total: int
    present: list[str] = field(default_factory=list)
    missing: list[str] = field(default_factory=list)


def _section_present(text_lower: str, section_key: str) -> bool:
    return any(keyword in text_lower for keyword in SECTION_KEYWORDS[section_key])


def calculate_ats_score(resume_text: str) -> ScoreBreakdown:
    text_lower = resume_text.lower()
    total = 0
    present, missing = [], []
    for key, weight in SECTION_WEIGHTS.items():
        label = SECTION_LABELS[key]
        if _section_present(text_lower, key):
            total += weight
            present.append(label)
        else:
            missing.append(label)
    return ScoreBreakdown(total=min(total, 100), present=present, missing=missing)


def detect_experience_level(resume_text: str, no_of_pages: int) -> str:
    text_lower = resume_text.lower()
    if no_of_pages < 1:
        return "NA"
    if "internship" in text_lower:
        return "Intermediate"
    if "experience" in text_lower:
        return "Experienced"
    return "Fresher"
