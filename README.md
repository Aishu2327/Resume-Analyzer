# Resume Genius

Upload a resume (PDF or DOCX) and get a resume score, a predicted professional
domain, skill-gap recommendations, and course suggestions.

## Run it (Windows)

Open this folder (the one containing `App.py`) in VS Code, open a terminal, then:

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python -c "import nltk; nltk.download('punkt_tab'); nltk.download('stopwords'); nltk.download('wordnet'); nltk.download('omw-1.4'); nltk.download('averaged_perceptron_tagger_eng')"
streamlit run App.py
```

The app opens at http://localhost:8501. Use the sidebar: Upload Resume, Analysis, Courses.

**Always start it from inside this folder** (the one with `App.py` and the hidden `.streamlit`
folder). The look comes from `.streamlit/config.toml`, and Streamlit only reads it from the folder
you launch from. Or just double-click `run.bat`, which does this for you.
Needs Python 3.10+. Optional: `pytest tests/` should report 29 passed.

## Layout

- `App.py`, `pages/` - Streamlit interface (Upload Resume, Analysis, Courses)
- `resume_engine/` - text extraction, NLP pipeline, skill matching, ATS scoring
- `ml_models/` - trained domain classifier (`predict_domain.py`), training script
  (`train_domain.py`), evaluation outputs, and `MODEL_CARD.md`
- `datasets/Resume.csv` - training data (only needed to retrain the model)
- `ui/` - styling and reusable components
- `.streamlit/config.toml` - light theme + toolbar settings; `run.bat` - one-click launcher
- `config.py`, `skills_database.py`, `Courses.py`, `resume_score.py`, `recommendation_engine.py`
- `tests/` - 29 tests

## Retrain the model (optional)

```
pip install pandas matplotlib
python ml_models/train_domain.py
```
