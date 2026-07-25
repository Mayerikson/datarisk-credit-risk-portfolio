"""
categorical.py

Encoding and handling of categorical variables.

Author: Data Science Team
Project: Datarisk Credit Risk Scoring
"""

from __future__ import annotations

from typing import Dict, List, Optional

import pandas as pd
from sklearn.preprocessing import LabelEncoder

from src.utils.logger import get_logger

logger = get_logger()


def frequency_encode(
    df: pd.DataFrame,
    columns: List[str],
    suffix: str = "_freq",
) -> pd.DataFrame:
    """Replace categories by their relative frequency (safe, no target leakage)."""
    df = df.copy()
    for col in columns:
        if col not in df.columns:
            continue
        freq = df[col].value_counts(normalize=True)
        df[f"{col}{suffix}"] = df[col].map(freq)
        logger.debug("Frequency encoded {}", col)
    return df


def label_encode(
    df: pd.DataFrame,
    columns: List[str],
    suffix: str = "_le",
) -> tuple[pd.DataFrame, Dict[str, LabelEncoder]]:
    """Simple label encoding. Returns the fitted encoders for inverse transform."""
    df = df.copy()
    encoders: Dict[str, LabelEncoder] = {}
    for col in columns:
        if col not in df.columns:
            continue
        le = LabelEncoder()
        # Handle unseen categories later with a reserved value
        mask = df[col].notna()
        df.loc[mask, f"{col}{suffix}"] = le.fit_transform(df.loc[mask, col].astype(str))
        encoders[col] = le
    return df, encoders


def one_hot_encode(
    df: pd.DataFrame,
    columns: List[str],
    drop_first: bool = True,
    max_categories: int = 20,
) -> pd.DataFrame:
    """One-hot encode low-cardinality categorical columns."""
    df = df.copy()
    for col in columns:
        if col not in df.columns:
            continue
        nunique = df[col].nunique(dropna=True)
        if nunique > max_categories:
            logger.warning("Skipping one-hot for {} (cardinality={})", col, nunique)
            continue
        dummies = pd.get_dummies(df[col], prefix=col, drop_first=drop_first, dtype="int8")
        df = pd.concat([df, dummies], axis=1)
    return df
