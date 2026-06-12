from ml_models.predict_domain import predict_domain

from App.resume_engine.skills_extractor import extract_skills

from App.resume_engine.skill_matcher import (
    find_missing_skills,
    calculate_skill_score
)

resume = """
Photoshop
Illustrator
Figma
UI/UX
Canva
Premiere Pro
"""

# Step 1: Predict Domain
domain, confidence = predict_domain(resume)

print("Predicted Domain:", domain)
print("Confidence:", confidence)

# Step 2: Extract Skills
skills = extract_skills(resume, domain)

print("\nSkills Found:")
print(skills)

# Step 3: Missing Skills
missing = find_missing_skills(skills, domain)

print("\nMissing Skills:")
print(missing)

# Step 4: Skill Score
score = calculate_skill_score(skills, domain)

print("\nSkill Match Score:")
print(round(score, 2), "%")