"""Extracts raw text from resume files and pulls out structured fields via regex/heuristics."""

from __future__ import annotations

import re
from pathlib import Path

import pdfplumber
import docx

from resume_engine.constants import DEGREE_KEYWORDS

EMAIL_REGEX = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_REGEX = re.compile(r"(?:\+91[-\s]?)?[6-9]\d{9}")


def extract_text(file_path: str | Path) -> str:
    file_path = Path(file_path)
    suffix = file_path.suffix.lower()
    if suffix == ".pdf":
        return _extract_pdf_text(file_path)
    if suffix == ".docx":
        return _extract_docx_text(file_path)
    raise ValueError(f"Unsupported resume format: {suffix}")


def _extract_pdf_text(file_path: Path) -> str:
    chunks = []
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            chunks.append(page.extract_text() or "")
    return "\n".join(chunks)


def _extract_docx_text(file_path: Path) -> str:
    document = docx.Document(file_path)
    return "\n".join(p.text for p in document.paragraphs)


def extract_email(text: str) -> str | None:
    match = EMAIL_REGEX.search(text)
    return match.group(0) if match else None


def extract_phone(text: str) -> str | None:
    match = PHONE_REGEX.search(text)
    return match.group(0) if match else None


def extract_name(text: str) -> str | None:
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if EMAIL_REGEX.search(line) or PHONE_REGEX.search(line) or "http" in line.lower():
            continue
        if len(line.split()) <= 5:
            return line
        return None
    return None


def extract_degree(text: str, degree_keywords: list[str] = DEGREE_KEYWORDS) -> list[str]:
    text_lower = text.lower()
    found = [degree for degree in degree_keywords if degree in text_lower]
    return sorted(set(found))
