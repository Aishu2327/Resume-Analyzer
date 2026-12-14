"""
Guards against silent model quality regression. If someone re-runs
ml_models/train_domain.py and it produces a worse model, this test catches it
instead of the app quietly shipping a downgrade.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from config import ML_MODELS_DIR

METRICS_PATH = ML_MODELS_DIR / "eval_metrics.json"

# Floor set just under the calibrated model's actual measured performance
# (72.2% accuracy / 71.1% macro-F1 at time of writing, confirmed unchanged
# after hyperparameter tuning — see MODEL_CARD.md) so normal retraining
# noise doesn't fail the test, but a real regression will.
MIN_ACCURACY = 0.65
MIN_MACRO_F1 = 0.65


def test_domain_model_meets_quality_floor():
    assert METRICS_PATH.exists(), (
        "No eval_metrics.json found — run `python ml_models/train_domain.py` "
        "from the App/ directory first."
    )
    with open(METRICS_PATH) as f:
        metrics = json.load(f)

    final = metrics["calibrated_final_model"]
    assert final["accuracy"] >= MIN_ACCURACY, (
        f"Domain model accuracy {final['accuracy']:.2%} fell below the "
        f"{MIN_ACCURACY:.0%} floor — check for a training regression."
    )
    assert final["macro_f1"] >= MIN_MACRO_F1, (
        f"Domain model macro-F1 {final['macro_f1']:.2%} fell below the "
        f"{MIN_MACRO_F1:.0%} floor — check for a training regression."
    )


def test_no_domain_class_has_near_zero_support_in_class_distribution():
    """Sanity check that class balance data was actually saved and no domain
    is so rare it's essentially untrainable (a silent taxonomy bug)."""
    with open(METRICS_PATH) as f:
        metrics = json.load(f)

    distribution = metrics["class_distribution"]
    assert len(distribution) == 9, "Expected all 9 domains to have training examples."
    assert min(distribution.values()) >= 50, (
        "A domain has fewer than 50 training examples — model quality for "
        "that class can't be trusted."
    )


def test_hyperparameter_tuning_was_actually_run():
    """Confirms the C-value grid search ran and recorded a result for both
    candidate models, rather than silently skipping tuning."""
    with open(METRICS_PATH) as f:
        metrics = json.load(f)

    tuning = metrics.get("hyperparameter_tuning")
    assert tuning is not None, "Expected hyperparameter_tuning results in eval_metrics.json"
    assert "LogisticRegression" in tuning and "LinearSVC" in tuning
    for name, result in tuning.items():
        assert "best_C" in result and "cv_macro_f1" in result
