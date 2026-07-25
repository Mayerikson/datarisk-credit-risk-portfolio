"""
preprocessing.py

Basic cleaning and type coercion utilities applied after loading.

Author: Data Science Team
Project: Datarisk Credit Risk Scoring
"""

from __future__ import annotations

from typing import Dict, List, Optional

import pandas as pd

from src.utils.logger import get_logger

logger = get_logger()


def coerce_dates(
    df: pd.DataFrame,
    columns: List[str],
    dayfirst: bool = False,
) -> pd.DataFrame:
    """Convert specified columns to datetime, coercing errors to NaT."""
    df = df.copy()
    for col in columns:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], format="%Y-%m-%d", errors="coerce")
            logger.debug("Coerced {} to datetime | nulls={}", col, df[col].isna().sum())
    return df


def coerce_numeric(
    df: pd.DataFrame,
    columns: List[str],
) -> pd.DataFrame:
    """Convert specified columns to numeric, coercing errors to NaN."""
    df = df.copy()
    for col in columns:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
            logger.debug("Coerced {} to numeric | nulls={}", col, df[col].isna().sum())
    return df


def clean_string_columns(
    df: pd.DataFrame,
    columns: Optional[List[str]] = None,
) -> pd.DataFrame:
    """Strip whitespace and replace empty strings with NaN."""
    df = df.copy()
    cols = columns or df.select_dtypes(include="object").columns.tolist()
    for col in cols:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip().replace({"": pd.NA, "nan": pd.NA, "None": pd.NA})
    return df


def basic_clean(
    df: pd.DataFrame,
    date_cols: Optional[List[str]] = None,
    numeric_cols: Optional[List[str]] = None,
) -> pd.DataFrame:
    """Apply a standard cleaning pipeline."""
    logger.info("Applying basic cleaning | shape={}", df.shape)
    df = clean_string_columns(df)
    if date_cols:
        df = coerce_dates(df, date_cols)
    if numeric_cols:
        df = coerce_numeric(df, numeric_cols)
    return df
