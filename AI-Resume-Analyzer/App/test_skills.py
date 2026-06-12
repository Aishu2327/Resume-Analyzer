from App.resume_engine.skills_extractor import extract_skills

from App.resume_engine.skill_matcher import (
    find_missing_skills,
    calculate_skill_score
)

resume = """
Python
TensorFlow
SQL
React
Machine Learning
Git
"""

domain = "Software & IT"

skills = extract_skills(resume, domain)

missing = find_missing_skills(
    skills,
    domain
)

score = calculate_skill_score(
    skills,
    domain
)

print("Skills Found:")
print(skills)

print("\nMissing Skills:")
print(missing)

print("\nSkill Match Score:")
print(score, "%")