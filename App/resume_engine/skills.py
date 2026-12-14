"""
Skill extraction against skills_database.SKILLS_DB.

Previously this matched raw substrings only ("manage" would never match a
resume that only said "managing" or "managed"). Now it lemmatizes both the
resume text and each skill name before comparing, so inflected forms match
correctly. Multi-word skills (e.g. "Machine Learning") are lemmatized word by
word and compared as a lemma sequence, since NLTK's lemmatizer operates on
single tokens.
"""

from __future__ import annotations

from skills_database import SKILLS_DB
from resume_engine.nlp_pipeline import tokenize, lemmatize


def _lemma_sequence(text: str) -> list[str]:
    """Tokenize + lemmatize without stopword removal — skill names are short
    and every word in them (e.g. "of" in some skill names) may be meaningful,
    so we don't want to accidentally drop something significant here."""
    return lemmatize(tokenize(text))


def _skill_present(resume_lemmas: list[str], skill: str) -> bool:
    """Check whether a skill's lemma sequence appears as a contiguous
    subsequence within the resume's lemma sequence."""
    skill_lemmas = _lemma_sequence(skill)
    if not skill_lemmas:
        return False

    n = len(skill_lemmas)
    for i in range(len(resume_lemmas) - n + 1):
        if resume_lemmas[i:i + n] == skill_lemmas:
            return True
    return False


def extract_all_skills(text: str) -> list[str]:
    """All recognized skills found in the resume, across every domain."""
    resume_lemmas = _lemma_sequence(text)
    found = set()
    for skills in SKILLS_DB.values():
        for skill in skills:
            if _skill_present(resume_lemmas, skill):
                found.add(skill)
    return sorted(found)


def extract_domain_skills(text: str, domain: str) -> list[str]:
    """Recognized skills found in the resume that belong to one domain."""
    resume_lemmas = _lemma_sequence(text)
    domain_skills = SKILLS_DB.get(domain, [])
    return sorted(s for s in domain_skills if _skill_present(resume_lemmas, s))
