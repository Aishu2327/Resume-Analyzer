from skills_database import SKILLS_DB


def extract_skills(resume_text, domain):

    found_skills = []

    domain_skills = SKILLS_DB.get(domain, [])

    resume_text = resume_text.lower()

    for skill in domain_skills:

        if skill.lower() in resume_text:
            found_skills.append(skill)

    return found_skills