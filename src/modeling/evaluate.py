"""
evaluate.py

Model evaluation metrics and reports for credit risk.

Author: Data Science Team
Project: Datarisk Credit Risk Scoring
"""

from __future__ import annotations

from typing import Any, Dict, Optional

import numpy as np
import pandas as pd
from sklearn.metrics import (
    roc_auc_score,
    average_precision_score,
    brier_score_loss,
    classification_report,
    confusion_matrix,
    precision_recall_curve,
    roc_curve,
)

from src.utils.logger import get_logger

logger = get_logger()


def ks_statistic(y_true: np.ndarray, y_proba: np.ndarray) -> float:
    """Kolmogorov-Smirnov statistic (common in credit risk)."""
    from scipy.stats import ks_2samp
    pos = y_proba[y_true == 1]
    neg = y_proba[y_true == 0]
    if len(pos) == 0 or len(neg) == 0:
        return 0.0
    return float(ks_2samp(pos, neg).statistic)


def evaluate_binary(
    y_true: np.ndarray | pd.Series,
    y_proba: np.ndarray,
    threshold: float = 0.5,
) -> Dict[str, float]:
    """Compute the main metrics used in credit risk projects."""
    y_true = np.asarray(y_true)
    y_pred = (y_proba >= threshold).astype(int)

    metrics = {
        "roc_auc": float(roc_auc_score(y_true, y_proba)),
        "pr_auc": float(average_precision_score(y_true, y_proba)),
        "ks": ks_statistic(y_true, y_proba),
        "brier": float(brier_score_loss(y_true, y_proba)),
        "threshold": threshold,
    }

    # Extra classification metrics
    report = classification_report(y_true, y_pred, output_dict=True, zero_division=0)
    metrics["precision_1"] = report["1"]["precision"]
    metrics["recall_1"] = report["1"]["recall"]
    metrics["f1_1"] = report["1"]["f1-score"]

    logger.info(
        "Metrics | ROC-AUC={:.4f} | PR-AUC={:.4f} | KS={:.4f} | Brier={:.4f}",
        metrics["roc_auc"], metrics["pr_auc"], metrics["ks"], metrics["brier"],
    )
    return metrics


def compare_models(results: Dict[str, Dict[str, float]]) -> pd.DataFrame:
    """Build a comparison table from multiple evaluate_binary outputs."""
    return pd.DataFrame(results).T.round(4)
