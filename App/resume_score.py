"""Combines skill-match score and ATS content score into one overall score."""


def calculate_resume_score(skill_match_score: float, ats_content_score: int) -> float:
    score = (ats_content_score * 0.6) + (skill_match_score * 0.4)
    return round(min(score, 100), 2)


def get_resume_level(score: float) -> str:
    if score >= 81:
        return "Excellent"
    if score >= 61:
        return "Good"
    if score >= 41:
        return "Average"
    return "Beginner"
