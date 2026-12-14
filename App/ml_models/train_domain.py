"""Trains the domain classifier and reports honest evaluation metrics.

Unchanged by the NLP pipeline addition — still trains on raw resume text.
"""

from __future__ import annotations

import json

import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.svm import LinearSVC
from sklearn.calibration import CalibratedClassifierCV

from config import DATASETS_DIR, DOMAIN_MODEL_PATH, DOMAIN_VECTORIZER_PATH, ML_MODELS_DIR

DOMAIN_MAP = {
    "INFORMATION-TECHNOLOGY": "Software & IT", "ENGINEERING": "Software & IT",
    "DESIGNER": "Design & Media", "DIGITAL-MEDIA": "Design & Media", "ARTS": "Design & Media",
    "BUSINESS-DEVELOPMENT": "Business & Management", "SALES": "Business & Management",
    "HR": "Business & Management", "PUBLIC-RELATIONS": "Business & Management",
    "CONSULTANT": "Business & Management", "BPO": "Business & Management",
    "ACCOUNTANT": "Finance", "BANKING": "Finance", "FINANCE": "Finance",
    "HEALTHCARE": "Healthcare", "FITNESS": "Healthcare",
    "ADVOCATE": "Legal", "TEACHER": "Education",
    "AUTOMOBILE": "Engineering & Core", "CONSTRUCTION": "Engineering & Core",
    "AVIATION": "Engineering & Core", "AGRICULTURE": "Engineering & Core",
    "APPAREL": "Creative Industries", "CHEF": "Creative Industries",
}


def load_data() -> tuple[pd.Series, pd.Series]:
    df = pd.read_csv(DATASETS_DIR / "Resume.csv")
    df["Domain"] = df["Category"].map(DOMAIN_MAP)
    df = df.dropna(subset=["Domain"])
    return df["Resume_str"], df["Domain"]


def train_and_evaluate() -> dict:
    X, y = load_data()
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    vectorizer = TfidfVectorizer(
        stop_words="english", max_features=8000, ngram_range=(1, 2),
        sublinear_tf=True, min_df=2,
    )
    X_train_tfidf = vectorizer.fit_transform(X_train)
    X_test_tfidf = vectorizer.transform(X_test)

    # Hyperparameter tuning: search the regularization strength C for both
    # candidates via 5-fold CV on the training set only (test set stays
    # untouched until final evaluation, same rule as the vectorizer split).
    # Scored by macro-F1, matching how the final model is picked, since
    # optimizing for accuracy under class imbalance would favor the same
    # bias this whole evaluation setup exists to catch.
    param_grids = {
        "LogisticRegression": (
            LogisticRegression(max_iter=2000, random_state=42, class_weight="balanced"),
            {"C": [0.01, 0.1, 1, 10]},
        ),
        "LinearSVC": (
            LinearSVC(random_state=42, class_weight="balanced"),
            {"C": [0.01, 0.1, 1, 10]},
        ),
    }

    candidates = {}
    tuning_summary = {}
    for name, (base_estimator, grid) in param_grids.items():
        search = GridSearchCV(base_estimator, grid, scoring="f1_macro", cv=5, n_jobs=-1)
        search.fit(X_train_tfidf, y_train)
        candidates[name] = search.best_estimator_
        tuning_summary[name] = {"best_C": search.best_params_["C"], "cv_macro_f1": search.best_score_}

    results = {}
    for name, clf in candidates.items():
        y_pred = clf.predict(X_test_tfidf)
        results[name] = {
            "model": clf,
            "accuracy": accuracy_score(y_test, y_pred),
            "macro_f1": f1_score(y_test, y_pred, average="macro"),
            "report": classification_report(y_test, y_pred, zero_division=0),
            "y_pred": y_pred,
        }

    best_name = max(results, key=lambda k: results[k]["macro_f1"])

    calibrated = CalibratedClassifierCV(candidates[best_name], cv=5)
    calibrated.fit(X_train_tfidf, y_train)
    y_pred_calibrated = calibrated.predict(X_test_tfidf)
    calibrated_accuracy = accuracy_score(y_test, y_pred_calibrated)
    calibrated_macro_f1 = f1_score(y_test, y_pred_calibrated, average="macro")

    joblib.dump(calibrated, DOMAIN_MODEL_PATH)
    joblib.dump(vectorizer, DOMAIN_VECTORIZER_PATH)

    labels = sorted(y.unique())
    cm = confusion_matrix(y_test, y_pred_calibrated, labels=labels)
    fig, ax = plt.subplots(figsize=(8, 7))
    im = ax.imshow(cm, cmap="Blues")
    ax.set_xticks(range(len(labels))); ax.set_yticks(range(len(labels)))
    ax.set_xticklabels(labels, rotation=90, fontsize=7); ax.set_yticklabels(labels, fontsize=7)
    ax.set_xlabel("Predicted"); ax.set_ylabel("Actual")
    ax.set_title(f"Confusion Matrix — {best_name} (calibrated)")
    for i in range(len(labels)):
        for j in range(len(labels)):
            ax.text(j, i, cm[i, j], ha="center", va="center", fontsize=6)
    fig.colorbar(im); fig.tight_layout()
    fig.savefig(ML_MODELS_DIR / "confusion_matrix.png", dpi=150)
    plt.close(fig)

    summary = {
        "chosen_model": f"{best_name} (C={tuning_summary[best_name]['best_C']}, calibrated for predict_proba)",
        "class_distribution": y.value_counts().to_dict(),
        "hyperparameter_tuning": tuning_summary,
        "models": {name: {"accuracy": r["accuracy"], "macro_f1": r["macro_f1"]} for name, r in results.items()},
        "calibrated_final_model": {"accuracy": calibrated_accuracy, "macro_f1": calibrated_macro_f1},
    }
    with open(ML_MODELS_DIR / "eval_metrics.json", "w") as f:
        json.dump(summary, f, indent=2)

    calibrated_report = classification_report(y_test, y_pred_calibrated, zero_division=0)
    with open(ML_MODELS_DIR / "eval_report.txt", "w") as f:
        for name, r in results.items():
            f.write(f"===== {name} (uncalibrated baseline) =====\n")
            f.write(f"Accuracy: {r['accuracy']*100:.2f}%\nMacro F1: {r['macro_f1']*100:.2f}%\n")
            f.write(r["report"]); f.write("\n\n")
        f.write(f"===== {best_name} (CALIBRATED — this is what's shipped) =====\n")
        f.write(f"Accuracy: {calibrated_accuracy*100:.2f}%\nMacro F1: {calibrated_macro_f1*100:.2f}%\n")
        f.write(calibrated_report)

    return summary


if __name__ == "__main__":
    summary = train_and_evaluate()
    print(json.dumps(summary, indent=2))
