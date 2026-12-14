"""
Real NLP preprocessing layer.

Before this file existed, "skill matching" in this project was pure regex
substring matching against a fixed list — no tokenization, no stopword
removal, no lemmatization. That meant a resume saying "managed a team" would
never match a skills-list entry of "manage", and there was no way to surface
important terms that weren't already in the predefined skills list.

This module adds that missing layer:
- tokenize()          — split raw text into individual word tokens
- remove_stopwords()  — drop common low-information words (the, is, and...)
- lemmatize()         — reduce words to their dictionary base form
                         (managing/managed/manages -> manage)
- extract_keywords()  — TF-IDF-ranked top terms for ONE resume, independent
                         of the fixed SKILLS_DB list — surfaces domain-relevant
                         terms the predefined taxonomy doesn't already know about
- preprocess()        — single entry point bundling all of the above into one
                         ProcessedResume result, so callers run this once
                         instead of each doing their own text pass

Deliberately NOT used by ml_models/predict_domain.py — and this was tested,
not just assumed. The domain classifier was retrained on lemmatized text
(via lemmatized_text() below) and compared against the raw-text baseline,
same train/test split, same tuned LinearSVC(C=1):

    RAW (shipped):     accuracy=73.44%, macro_f1=72.52%
    LEMMATIZED (tried): accuracy=73.24%, macro_f1=72.29%

Lemmatization made the classifier marginally *worse*, not better, while
also adding ~57s of one-time preprocessing cost across the training set.
So domain prediction keeps using raw text — this pipeline is used for
skill matching and the "Top Keywords" display, where it does help (see
skills.py's lemma-based matching). See MODEL_CARD.md for the full writeup.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

import nltk
from nltk.corpus import stopwords, wordnet
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer

_REQUIRED_NLTK_DATA = [
    ("tokenizers/punkt_tab", "punkt_tab"),
    ("corpora/stopwords", "stopwords"),
    ("corpora/wordnet", "wordnet"),
    ("corpora/omw-1.4", "omw-1.4"),
    ("taggers/averaged_perceptron_tagger_eng", "averaged_perceptron_tagger_eng"),
]


def _ensure_nltk_data() -> None:
    """Download required NLTK corpora on first use only (not on every import)."""
    for path, package in _REQUIRED_NLTK_DATA:
        try:
            nltk.data.find(path)
        except LookupError:
            nltk.download(package, quiet=True)


_ensure_nltk_data()

_STOPWORDS = set(stopwords.words("english"))
_LEMMATIZER = WordNetLemmatizer()

_WORD_ONLY = re.compile(r"^[a-zA-Z]+$")


@dataclass
class ProcessedResume:
    """Result of running the full NLP pipeline once over a resume's text."""
    tokens: list[str] = field(default_factory=list)          # after tokenize, lowercased
    tokens_no_stopwords: list[str] = field(default_factory=list)
    lemmas: list[str] = field(default_factory=list)          # final lemmatized, stopword-free tokens
    keywords: list[str] = field(default_factory=list)        # TF-IDF top terms


def tokenize(text: str) -> list[str]:
    """Split raw text into lowercased word tokens, dropping pure punctuation/numbers."""
    raw_tokens = word_tokenize(text.lower())
    return [t for t in raw_tokens if _WORD_ONLY.match(t)]


def remove_stopwords(tokens: list[str]) -> list[str]:
    """Drop common low-information words (the, is, and, of, ...)."""
    return [t for t in tokens if t not in _STOPWORDS]


def _wordnet_pos(nltk_tag: str) -> str:
    """Map an NLTK POS tag to the one-letter code WordNetLemmatizer expects.

    This step matters more than it looks: WordNetLemmatizer defaults to
    treating every word as a NOUN if you don't tell it otherwise. Without
    this, "managing" (a verb) is already "base form" as far as the noun
    lemmatizer is concerned, and never reduces to "manage". Tagging each
    word's actual part of speech first is what makes verb inflections
    (managing/managed/manages -> manage) actually collapse correctly.
    """
    if nltk_tag.startswith("J"):
        return wordnet.ADJ
    if nltk_tag.startswith("V"):
        return wordnet.VERB
    if nltk_tag.startswith("R"):
        return wordnet.ADV
    return wordnet.NOUN


def lemmatize(tokens: list[str]) -> list[str]:
    """Reduce each token to its dictionary base form, using part-of-speech
    tagging so verbs are lemmatized as verbs (not treated as nouns).

    e.g. "managing", "managed", "manages" -> "manage"
         "developers" -> "developer"
    """
    if not tokens:
        return []
    tagged = nltk.pos_tag(tokens)
    return [_LEMMATIZER.lemmatize(word, _wordnet_pos(tag)) for word, tag in tagged]


def extract_keywords(text: str, top_n: int = 15) -> list[str]:
    """Rank this single resume's own terms by TF-IDF, independent of SKILLS_DB.

    Note: fitting TF-IDF on a single document collapses IDF to a constant, so
    this effectively ranks by term frequency within the document alone (after
    stopword removal) — it surfaces "what this resume talks about most",
    not "what's rare/distinctive across many resumes" the way the domain
    classifier's TF-IDF (fit on the full training corpus) does.
    """
    tokens = remove_stopwords(tokenize(text))
    lemmas = lemmatize(tokens)
    if not lemmas:
        return []

    cleaned_text = " ".join(lemmas)
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), max_features=top_n * 3)
    try:
        matrix = vectorizer.fit_transform([cleaned_text])
    except ValueError:
        # Happens if cleaned_text has no usable vocabulary at all.
        return []

    scores = matrix.toarray()[0]
    terms = vectorizer.get_feature_names_out()
    ranked = sorted(zip(terms, scores), key=lambda pair: pair[1], reverse=True)
    return [term for term, score in ranked[:top_n] if score > 0]


def lemmatized_text(text: str) -> str:
    """Return the resume as a single space-joined string of lemmas, with
    stopwords removed — the form suitable for feeding into a fresh
    TfidfVectorizer (as opposed to `preprocess()`, which returns a full
    ProcessedResume with tokens broken out separately)."""
    return " ".join(lemmatize(remove_stopwords(tokenize(text))))


def preprocess(text: str) -> ProcessedResume:
    """Run the full pipeline once. Callers should use this single entry point
    rather than calling tokenize/remove_stopwords/lemmatize separately."""
    tokens = tokenize(text)
    tokens_no_stopwords = remove_stopwords(tokens)
    lemmas = lemmatize(tokens_no_stopwords)
    keywords = extract_keywords(text)

    return ProcessedResume(
        tokens=tokens,
        tokens_no_stopwords=tokens_no_stopwords,
        lemmas=lemmas,
        keywords=keywords,
    )
