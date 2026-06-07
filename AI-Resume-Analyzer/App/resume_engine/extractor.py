import re
import spacy

nlp = spacy.load("en_core_web_sm")

EMAIL_REGEX = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

PHONE_REGEX = r"(?:\+91[-\s]?)?[6-9]\d{9}"


def extract_email(text):
    match = re.search(EMAIL_REGEX, text)

    return match.group(0) if match else None


def extract_phone(text):
    match = re.search(PHONE_REGEX, text)

    return match.group(0) if match else None


def extract_name(text):
    doc = nlp(text)

    for ent in doc.ents:
        if ent.label_ == "PERSON":
            return ent.text

    return None


def extract_degree(text, degree_keywords):

    text = text.lower()

    found = []

    for degree in degree_keywords:
        if degree in text:
            found.append(degree)

    return list(set(found))