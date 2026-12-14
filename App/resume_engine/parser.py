"""High-level orchestrator: file -> structured resume data dict.

Now calls nlp_pipeline.preprocess() once and includes its output
(lemmas, keywords) in the returned dict, so downstream code (skill
matching, the Analysis page's keyword display) doesn't each redo
their own text pass.
"""

from __future__ import annotations

from resume_engine.extractor import (
    extract_text, extract_email, extract_phone, extract_name, extract_degree,
)
from resume_engine.skills import extract_all_skills
from resume_engine.nlp_pipeline import preprocess


class ResumeParser:
    def __init__(self, resume_path: str):
        self.resume_path = resume_path

    def get_extracted_data(self) -> dict:
        text = extract_text(self.resume_path)
        skills = extract_all_skills(text)
        degree = extract_degree(text)
        processed = preprocess(text)

        return {
            "name": extract_name(text),
            "email": extract_email(text),
            "mobile_number": extract_phone(text),
            "skills": skills,
            "degree": degree,
            "no_of_pages": max(text.count("\f") + 1, 1),
            "text": text,
            "keywords": processed.keywords,
        }
