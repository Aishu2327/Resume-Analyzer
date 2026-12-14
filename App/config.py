"""Central configuration — every path/constant used across the app lives here."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

UPLOADED_RESUMES_DIR = BASE_DIR / "Uploaded_Resumes"
ML_MODELS_DIR = BASE_DIR / "ml_models"
DATASETS_DIR = BASE_DIR / "datasets"

for _dir in (UPLOADED_RESUMES_DIR, ML_MODELS_DIR, DATASETS_DIR):
    _dir.mkdir(parents=True, exist_ok=True)

DOMAIN_MODEL_PATH = ML_MODELS_DIR / "domain_model.pkl"
DOMAIN_VECTORIZER_PATH = ML_MODELS_DIR / "tfidf_vectorizer.pkl"

ALLOWED_RESUME_TYPES = ["pdf", "docx"]
