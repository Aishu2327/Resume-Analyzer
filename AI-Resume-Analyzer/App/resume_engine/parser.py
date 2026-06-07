from pdfminer.high_level import extract_text

from .extractor import (
    extract_email,
    extract_phone,
    extract_name,
    extract_degree
)

from .skills import extract_skills

from .constants import DEGREE_KEYWORDS


class ResumeParser:

    def __init__(self, resume_path):

        self.resume_path = resume_path

    def get_extracted_data(self):

        text = extract_text(self.resume_path)

        skills = extract_skills(text)

        degree = extract_degree(
            text,
            DEGREE_KEYWORDS
        )

        result = {
            "name": extract_name(text),
            "email": extract_email(text),
            "mobile_number": extract_phone(text),
            "skills": skills,
            "degree": degree,
            "no_of_pages": text.count("\f") + 1,
            "text": text
        }

        return result