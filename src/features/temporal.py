"""
temporal.py

Temporal feature engineering that respects the prediction timeline
(no future information is used).

Author: Data Science Team
Project: Datarisk Credit Risk Scoring
"""

from __future__ import annotations

from typing import List, Optional

import pandas as pd

from src.utils.logger import get_logger

logger = get_logger()


def add_date_parts(
    df: pd.DataFrame,
    date_col: str,
    prefix: Optional[str] = None,
) -> pd.DataFrame:
    """Extract calendar features from a datetime column."""
    df = df.copy()
    prefix = prefix or date_col
    s = pd.to_datetime(df[date_col], errors="coerce")

    df[f"{prefix}_year"] = s.dt.year
    df[f"{prefix}_month"] = s.dt.month
    df[f"{prefix}_quarter"] = s.dt.quarter
    df[f"{prefix}_dayofweek"] = s.dt.dayofweek
    df[f"{prefix}_is_month_start"] = s.dt.is_month_start.astype("Int64")
    df[f"{prefix}_is_month_end"] = s.dt.is_month_end.astype("Int64")

    logger.debug("Added date parts from {}", date_col)
    return df


def days_between(
    df: pd.DataFrame,
    start_col: str,
    end_col: str,
    new_col: str = "days_diff",
) -> pd.DataFrame:
    """Compute difference in days between two datetime columns."""
    df = df.copy()
    start = pd.to_datetime(df[start_col], errors="coerce")
    end = pd.to_datetime(df[end_col], errors="coerce")
    df[new_col] = (end - start).dt.days
    return df


def client_tenure_days(
    df: pd.DataFrame,
    cadastro_col: str = "DATA_CADASTRO",
    ref_col: str = "DATA_VENCIMENTO",
) -> pd.DataFrame:
    """Days since client registration at the moment of the invoice (safe feature)."""
    df = df.copy()
    cadastro = pd.to_datetime(df[cadastro_col], errors="coerce")
    ref = pd.to_datetime(df[ref_col], errors="coerce")
    df["tenure_days"] = (ref - cadastro).dt.days.clip(lower=0)
    return df


def lag_features_per_client(
    df: pd.DataFrame,
    client_col: str,
    value_col: str,
    date_col: str,
    lags: List[int] = [1, 2, 3],
) -> pd.DataFrame:
    """Create lag features ordered by date per client. No future leakage."""
    df = df.copy().sort_values([client_col, date_col])
    for lag in lags:
        df[f"{value_col}_lag_{lag}"] = df.groupby(client_col)[value_col].shift(lag)
    logger.info("Created lag features for {} | lags={}", value_col, lags)
    return df
