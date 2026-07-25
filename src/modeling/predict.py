"""
predict.py

Scoring and prediction utilities.

Author: Data Science Team
Project: Datarisk Credit Risk Scoring
"""

from __future__ import annotations

from typing import Any, Optional

import numpy as np
import pandas as pd

from src.utils.logger import get_logger

logger = get_logger()


def predict_proba(model: Any, X: pd.DataFrame) -> np.ndarray:
    """Return probability of the positive class (inadimplencia)."""
    if hasattr(model, "predict_proba"):
        proba = model.predict_proba(X)[:, 1]
    else:
        # fallback for models that only have decision_function
        scores = model.decision_function(X)
        proba = 1 / (1 + np.exp(-scores))
    return proba


def predict_label(model: Any, X: pd.DataFrame, threshold: float = 0.5) -> np.ndarray:
    """Return binary predictions using a custom threshold."""
    proba = predict_proba(model, X)
    return (proba >= threshold).astype(int)


def score_dataset(
    model: Any,
    X: pd.DataFrame,
    id_col: Optional[str] = None,
    threshold: float = 0.5,
) -> pd.DataFrame:
    """Produce a scoring table ready for submission or business use."""
    proba = predict_proba(model, X)
    labels = (proba >= threshold).astype(int)

    result = pd.DataFrame({
        "prob_inadimplencia": proba,
        "pred_inadimplencia": labels,
    })

    if id_col and id_col in X.columns:
        result.insert(0, id_col, X[id_col].values)
    elif X.index.name:
        result.insert(0, X.index.name, X.index)

    return result
