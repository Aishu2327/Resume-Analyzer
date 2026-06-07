def calculate_ats_score(text):

    score = 0

    text = text.lower()

    if "education" in text:
        score += 10

    if "skills" in text:
        score += 15

    if "experience" in text:
        score += 20

    if "project" in text:
        score += 20

    if "internship" in text:
        score += 10

    if "certification" in text:
        score += 10

    if "achievement" in text:
        score += 10

    if "summary" in text or "objective" in text:
        score += 5

    return min(score, 100)