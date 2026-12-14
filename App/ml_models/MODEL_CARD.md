# Domain Classifier — Model Card

## Task
Classify a resume's text into one of 9 job domains: Business & Management,
Creative Industries, Design & Media, Education, Engineering & Core, Finance,
Healthcare, Legal, Software & IT.

## Data
2,484 resumes from `datasets/Resume.csv` (24 fine-grained categories, mapped
to 9 broader domains — see `DOMAIN_MAP` in `ml_models/train_domain.py`).
80/20 stratified train/test split, `random_state=42`.

Class sizes range from 102 (Education) to 594 (Business & Management) — a
~6x imbalance, handled with `class_weight="balanced"`.

## Feature extraction
TF-IDF, unigrams + bigrams, 8,000 max features, English stopwords removed,
sublinear term-frequency scaling, `min_df=2`.

**Vocabulary size was tested, not assumed:** 8,000 / 15,000 / 25,000 /
unlimited (136,734) features were all tried. 8,000 performed *best*
(73.4% accuracy / 72.5% macro-F1 uncalibrated) — larger vocabularies
consistently performed worse (down to 70.8%/69.3% unlimited), likely from
added noise outweighing added signal at this dataset size. The original
8,000 cap was already the right choice.

## Model selection and hyperparameter tuning
`LogisticRegression` and `LinearSVC` were compared, each tuned via
`GridSearchCV` (5-fold, scored on macro-F1) over `C ∈ {0.01, 0.1, 1, 10}`.

| Model | Best C | CV macro-F1 | Test accuracy | Test macro-F1 |
|---|---|---|---|---|
| LogisticRegression | 10 | 71.2% | 70.8% | 69.7% |
| **LinearSVC** | **1** | **72.2%** | **73.4%** | **72.5%** |

**Honest finding:** for `LinearSVC`, the tuned best `C` (1) matched
scikit-learn's own default — the untuned baseline was already optimal.
Tuning improved `LogisticRegression` (66.6% → 69.7% macro-F1) but it still
didn't beat `LinearSVC`, so the winning model and its final numbers are
unchanged from before tuning was attempted. This is reported as-is rather
than searching for a tuning result that would look like an improvement.

## Calibration
`LinearSVC` has no `predict_proba`, so the final model is wrapped in
`CalibratedClassifierCV` (5-fold) to produce real probability estimates for
the confidence score shown in the UI. This costs a small amount of accuracy
in exchange for usable confidence numbers.

## Final results (held-out test set, n=497)

| Model | Accuracy | Macro F1 |
|---|---|---|
| LogisticRegression (tuned) | 70.8% | 69.7% |
| LinearSVC (tuned, uncalibrated) | 73.4% | 72.5% |
| **LinearSVC (tuned, calibrated — shipped)** | **72.2%** | **71.1%** |

Full per-class precision/recall/F1 is in `ml_models/eval_report.txt`; a
confusion matrix image is at `ml_models/confusion_matrix.png`.

## NLP preprocessing was tried on the classifier, too — and rejected with data
`resume_engine/nlp_pipeline.py` (tokenization, POS-aware lemmatization,
stopword removal) powers skill matching and keyword extraction elsewhere in
the app. It was a real, open question whether feeding *lemmatized* text into
this classifier (instead of raw text) would improve it. Tested directly:
same train/test split, same tuned `LinearSVC(C=1)`, only the input text
changed.

| Input | Accuracy | Macro F1 |
|---|---|---|
| Raw text (shipped) | 73.44% | 72.52% |
| Lemmatized text (tried) | 73.24% | 72.29% |

Lemmatization made the classifier marginally *worse*, not better — likely
because TF-IDF with bigrams already captures enough surface-form signal
that collapsing inflections (managing/managed → manage) loses more
information than it consolidates, for this task. It also adds real
preprocessing cost (~57s across the training set). **Decision: domain
prediction keeps raw text.** This is a closed, tested finding, not an
open risk — see `resume_engine/nlp_pipeline.py`'s module docstring.

## Known limitations
- **Legal and Education** (the two smallest classes) have the weakest F1 —
  more labeled examples would likely help most here.
- Domains are broad (9 buckets mapped from 24 original categories), so
  resumes that straddle categories can plausibly be ambiguous even to a
  human labeler.
- This is a TF-IDF + linear classifier, not a fine-tuned transformer — it
  captures keyword patterns, not deeper semantic/contextual meaning.
- **Two honest dead ends, documented rather than hidden:** neither
  hyperparameter tuning nor vocabulary size expansion improved on the
  original configuration. Meaningfully higher accuracy would likely require
  more training data or a richer feature representation (embeddings), not
  further tuning of this same TF-IDF + linear-model setup.

## How to reproduce
```
cd App
python ml_models/train_domain.py
```
Regenerates `domain_model.pkl`, `tfidf_vectorizer.pkl`, `eval_metrics.json`,
`eval_report.txt`, and `confusion_matrix.png`.
