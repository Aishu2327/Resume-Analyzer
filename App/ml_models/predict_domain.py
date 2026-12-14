"""Predicts the resume's job domain using the trained model in this folder.

Deliberately still uses RAW text (not the nlp_pipeline output) — see
nlp_pipeline.py's module docstring for why.
"""

from __future__ import annotations

import joblib

from config import DOMAIN_MODEL_PATH, DOMAIN_VECTORIZER_PATH

_model = None
_vectorizer = None


def _load():
    global _model, _vectorizer
    if _model is None:
        _model = joblib.load(DOMAIN_MODEL_PATH)
        _vectorizer = joblib.load(DOMAIN_VECTORIZER_PATH)
    return _model, _vectorizer


def predict_domain(resume_text: str) -> tuple[str, float, dict[str, float]]:
    model, vectorizer = _load()
    vector = vectorizer.transform([resume_text])
    prediction = model.predict(vector)[0]
    probs = model.predict_proba(vector)[0]
    all_probs = {domain: round(float(p) * 100, 2) for domain, p in zip(model.classes_, probs)}
    confidence = max(all_probs.values())
    return prediction, confidence, all_probs
