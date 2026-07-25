"""
selection.py

Feature selection utilities.

Author: Data Science Team
Project: Datarisk Credit Risk Scoring
"""

from __future__ import annotations

from typing import List, Optional

import pandas as pd
from sklearn.feature_selection import SelectKBest, mutual_info_classif, f_classif

from src.utils.logger import get_logger

logger = get_logger()


def drop_high_null(
    df: pd.DataFrame,
    threshold: float = 0.7,
) -> pd.DataFrame:
    """Drop columns with null rate above threshold."""
    null_pct = df.isna().mean()
    to_drop = null_pct[null_pct > threshold].index.tolist()
    if to_drop:
        logger.info("Dropping high-null columns: {}", to_drop)
    return df.drop(columns=to_drop)


def drop_constant(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """Drop columns with a single unique value."""
    nunique = df.nunique(dropna=False)
    to_drop = nunique[nunique <= 1].index.tolist()
    if to_drop:
        logger.info("Dropping constant columns: {}", to_drop)
    return df.drop(columns=to_drop)


def select_by_mutual_info(
    X: pd.DataFrame,
    y: pd.Series,
    k: int = 30,
) -> List[str]:
    """Select top-k features by mutual information."""
    numeric = X.select_dtypes(include="number").fillna(0)
    selector = SelectKBest(mutual_info_classif, k=min(k, numeric.shape[1]))
    selector.fit(numeric, y)
    selected = numeric.columns[selector.get_support()].tolist()
    logger.info("Selected {} features by mutual information", len(selected))
    return selected
