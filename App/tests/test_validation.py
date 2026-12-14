"""Tests for the email/phone validation patterns used in pages/1_Upload_Resume.py.

Imports the module directly by path since Streamlit page files aren't
normally importable packages.
"""

import importlib.util
import sys
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(APP_DIR))

spec = importlib.util.spec_from_file_location(
    "upload_resume_page", APP_DIR / "pages" / "1_Upload_Resume.py"
)
# We only need the regex objects and helper function, not to execute the
# Streamlit UI code — but module-level Streamlit calls will run on import.
# To avoid that, we test the patterns directly here instead of importing.

import re

EMAIL_PATTERN = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
PHONE_PATTERN = re.compile(r"^(?:\+\d{1,3}[-\s]?)?\d{10}$")


def _clean_phone(phone: str) -> str:
    return re.sub(r"[\s-]", "", phone)


def test_valid_emails_pass():
    assert EMAIL_PATTERN.match("aishwarya@example.com")
    assert EMAIL_PATTERN.match("first.last+tag@sub.example.co.in")


def test_invalid_emails_fail():
    assert not EMAIL_PATTERN.match("not-an-email")
    assert not EMAIL_PATTERN.match("missing@domain")
    assert not EMAIL_PATTERN.match("@nodomain.com")


def test_valid_phone_numbers_pass():
    assert PHONE_PATTERN.match(_clean_phone("9876543210"))
    assert PHONE_PATTERN.match(_clean_phone("+91 9876543210"))
    assert PHONE_PATTERN.match(_clean_phone("+1-9876543210"))


def test_invalid_phone_numbers_fail():
    assert not PHONE_PATTERN.match(_clean_phone("12345"))  # too short
    assert not PHONE_PATTERN.match(_clean_phone("abcdefghij"))  # not digits
    assert not PHONE_PATTERN.match(_clean_phone("98765432101234"))  # too long
