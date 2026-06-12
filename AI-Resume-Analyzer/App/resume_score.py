def calculate_resume_score(skill_match_score):
    """
    Convert Skill Match Score into Resume Score
    """

    score = 40 + (skill_match_score * 0.6)

    return round(score, 2)


def get_resume_level(score):

    if score >= 81:
        return "Excellent"

    elif score >= 61:
        return "Good"

    elif score >= 41:
        return "Average"

    else:
        return "Beginner"