def generate_recommendations(missing_skills: list[str]) -> list[str]:
    return [f"Learn {skill}" for skill in missing_skills]
