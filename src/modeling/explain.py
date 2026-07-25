"""
explain.py

Model explainability utilities (feature importance, SHAP, permutation).

Author: Data Science Team
Project: Datarisk Credit Risk Scoring
"""

from __future__ import annotations

from typing import Any, List, Optional

import numpy as np
import pandas as pd

from src.utils.logger import get_logger

logger = get_logger()


def feature_importance_table(
    model: Any,
    feature_names: List[str],
    top_n: int = 30,
) -> pd.DataFrame:
    """Extract feature importance from tree-based models."""
    if hasattr(model, "feature_importances_"):
        imp = model.feature_importances_
    elif hasattr(model, "coef_"):
        imp = np.abs(model.coef_).ravel()
    else:
        raise AttributeError("Model does not expose feature_importances_ or coef_")

    df = pd.DataFrame({
        "feature": feature_names,
        "importance": imp,
    }).sort_values("importance", ascending=False).head(top_n).reset_index(drop=True)
    return df


def permutation_importance_table(
    model: Any,
    X: pd.DataFrame,
    y: pd.Series,
    n_repeats: int = 10,
    random_state: int = 42,
) -> pd.DataFrame:
    """Compute permutation importance (model-agnostic)."""
    from sklearn.inspection import permutation_importance

    result = permutation_importance(
        model, X, y, n_repeats=n_repeats, random_state=random_state, n_jobs=-1
    )
    df = pd.DataFrame({
        "feature": X.columns,
        "importance_mean": result.importances_mean,
        "importance_std": result.importances_std,
    }).sort_values("importance_mean", ascending=False).reset_index(drop=True)
    return df


def shap_summary(
    model: Any,
    X: pd.DataFrame,
    max_samples: int = 1000,
) -> Optional[Any]:
    """Compute SHAP values (TreeExplainer when possible)."""
    try:
        import shap
    except ImportError:
        logger.warning("shap is not installed. Skipping SHAP analysis.")
        return None

    sample = X.sample(min(max_samples, len(X)), random_state=42)
    try:
        explainer = shap.TreeExplainer(model)
        shap_values = explainer.shap_values(sample)
        return {"explainer": explainer, "shap_values": shap_values, "sample": sample}
    except Exception as e:
        logger.warning("Could not compute SHAP: {}", str(e))
        return None
