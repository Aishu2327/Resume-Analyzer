from skills_database import SKILLS_DB

def find_missing_skills(found_skills, domain):

    domain_skills = SKILLS_DB.get(domain, [])

    missing_skills = []

    for skill in domain_skills:

        if skill not in found_skills:
            missing_skills.append(skill)

    return missing_skills


def calculate_skill_score(found_skills, domain):

    total_skills = len(SKILLS_DB.get(domain, []))

    if total_skills == 0:
        return 0

    score = (len(found_skills) / total_skills) * 100

    return round(score, 2)