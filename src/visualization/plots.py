"""
plots.py

Reusable plotting functions for EDA and model evaluation.

Author: Data Science Team
Project: Datarisk Credit Risk Scoring
"""

from __future__ import annotations

from pathlib import Path
from typing import Optional

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

from src.utils.config import PROJECT_ROOT, get_config
from src.utils.logger import get_logger

logger = get_logger()
sns.set_theme(style="whitegrid", palette="muted")


def save_fig(name: str, dpi: int = 120) -> Path:
    cfg = get_config()
    path = PROJECT_ROOT / cfg.paths.figures / f"{name}.png"
    path.parent.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(path, dpi=dpi, bbox_inches="tight")
    logger.info("Figure saved: {}", path)
    return path


def plot_roc_curve(y_true, y_proba, label: str = "model", ax=None):
    from sklearn.metrics import roc_curve, auc
    if ax is None:
        fig, ax = plt.subplots(figsize=(6, 5))
    fpr, tpr, _ = roc_curve(y_true, y_proba)
    roc_auc = auc(fpr, tpr)
    ax.plot(fpr, tpr, label=f"{label} (AUC = {roc_auc:.3f})")
    ax.plot([0, 1], [0, 1], "k--", alpha=0.4)
    ax.set_xlabel("False Positive Rate")
    ax.set_ylabel("True Positive Rate")
    ax.set_title("ROC Curve")
    ax.legend(loc="lower right")
    return ax


def plot_pr_curve(y_true, y_proba, label: str = "model", ax=None):
    from sklearn.metrics import precision_recall_curve, average_precision_score
    if ax is None:
        fig, ax = plt.subplots(figsize=(6, 5))
    precision, recall, _ = precision_recall_curve(y_true, y_proba)
    ap = average_precision_score(y_true, y_proba)
    ax.plot(recall, precision, label=f"{label} (AP = {ap:.3f})")
    ax.set_xlabel("Recall")
    ax.set_ylabel("Precision")
    ax.set_title("Precision-Recall Curve")
    ax.legend(loc="upper right")
    return ax


def plot_feature_importance(importance_df: pd.DataFrame, top_n: int = 20, title: str = "Feature Importance"):
    data = importance_df.head(top_n)
    fig, ax = plt.subplots(figsize=(8, max(4, top_n * 0.35)))
    sns.barplot(data=data, y="feature", x="importance", ax=ax, orient="h")
    ax.set_title(title)
    return fig
