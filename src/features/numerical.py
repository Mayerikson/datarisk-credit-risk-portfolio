"""
numerical.py

Transformations and derived features for numeric columns.

Author: Data Science Team
Project: Datarisk Credit Risk Scoring
"""

from __future__ import annotations

from typing import List, Optional

import numpy as np
import pandas as pd

from src.utils.logger import get_logger

logger = get_logger()


def log_transform(
    df: pd.DataFrame,
    columns: List[str],
    suffix: str = "_log",
) -> pd.DataFrame:
    """Apply log1p to positive numeric columns."""
    df = df.copy()
    for col in columns:
        if col not in df.columns:
            continue
        df[f"{col}{suffix}"] = np.log1p(df[col].clip(lower=0))
    return df


def ratio_feature(
    df: pd.DataFrame,
    numerator: str,
    denominator: str,
    new_col: str,
    fill_value: float = 0.0,
) -> pd.DataFrame:
    """Safe division creating a ratio feature."""
    df = df.copy()
    denom = df[denominator].replace(0, np.nan)
    df[new_col] = (df[numerator] / denom).fillna(fill_value)
    return df


def missing_indicator(
    df: pd.DataFrame,
    columns: List[str],
    suffix: str = "_isna",
) -> pd.DataFrame:
    """Create binary missing indicators."""
    df = df.copy()
    for col in columns:
        if col in df.columns:
            df[f"{col}{suffix}"] = df[col].isna().astype("int8")
    return df


def clip_outliers(
    df: pd.DataFrame,
    columns: List[str],
    lower_quantile: float = 0.01,
    upper_quantile: float = 0.99,
) -> pd.DataFrame:
    """Winsorize numeric columns."""
    df = df.copy()
    for col in columns:
        if col not in df.columns:
            continue
        lo = df[col].quantile(lower_quantile)
        hi = df[col].quantile(upper_quantile)
        df[col] = df[col].clip(lo, hi)
    return df
