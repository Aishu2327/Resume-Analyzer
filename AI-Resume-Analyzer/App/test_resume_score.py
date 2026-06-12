from ml_models.predict_domain import predict_domain

from App.resume_engine.skills_extractor import extract_skills

from App.resume_engine.skill_matcher import (
    find_missing_skills,
    calculate_skill_score
)

from resume_score import (
    calculate_resume_score,
    get_resume_level
)

from recommendation_engine import (
    generate_recommendations
)

resume = """
Photoshop
Illustrator
Figma
UI/UX
Canva
Premiere Pro
"""

domain, confidence = predict_domain(resume)

skills = extract_skills(resume, domain)

missing_skills = find_missing_skills(
    skills,
    domain
)

skill_score = calculate_skill_score(
    skills,
    domain
)

resume_score = calculate_resume_score(
    skill_score
)

level = get_resume_level(
    resume_score
)

recommendations = generate_recommendations(
    missing_skills
)

print("=" * 40)
print("RESUME ANALYSIS REPORT")
print("=" * 40)

print("\nPredicted Domain:")
print(domain)

print("\nConfidence:")
print(confidence)

print("\nSkills Found:")
print(skills)

print("\nMissing Skills:")
print(missing_skills)

print("\nSkill Match Score:")
print(skill_score, "%")

print("\nResume Score:")
print(resume_score)

print("\nLevel:")
print(level)

print("\nRecommendations:")

for rec in recommendations:
    print("-", rec)

print("=" * 40)