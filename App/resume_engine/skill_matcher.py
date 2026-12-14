"""Compares extracted skills against a domain's expected skill set."""

from __future__ import annotations

from skills_database import SKILLS_DB


def find_missing_skills(found_skills: list[str], domain: str) -> list[str]:
    domain_skills = SKILLS_DB.get(domain, [])
    found_lower = {s.lower() for s in found_skills}
    return [skill for skill in domain_skills if skill.lower() not in found_lower]


def calculate_skill_score(found_skills: list[str], domain: str) -> float:
    domain_skills = SKILLS_DB.get(domain, [])
    if not domain_skills:
        return 0.0
    found_lower = {s.lower() for s in found_skills}
    matched = sum(1 for s in domain_skills if s.lower() in found_lower)
    return round((matched / len(domain_skills)) * 100, 2)
