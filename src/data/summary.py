"""
summary.py

High-level data summary utilities used by notebooks and reports.

Author: Data Science Team
Project: Datarisk Credit Risk Scoring
"""

from __future__ import annotations

from typing import Dict, Optional

import pandas as pd

from src.utils.logger import get_logger

logger = get_logger()


def dataset_overview(data: Dict[str, pd.DataFrame]) -> pd.DataFrame:
    """Return a compact overview of all datasets."""
    rows = []
    for name, df in data.items():
        rows.append(
            {
                "dataset": name,
                "rows": len(df),
                "columns": df.shape[1],
                "memory_mb": round(df.memory_usage(deep=True).sum() / (1024 ** 2), 2),
                "null_pct_avg": round(df.isna().mean().mean() * 100, 2),
                "duplicated_rows": int(df.duplicated().sum()),
            }
        )
    return pd.DataFrame(rows)


def column_summary(df: pd.DataFrame, top_n: int = 5) -> pd.DataFrame:
    """Produce a per-column summary suitable for Markdown tables."""
    rows = []
    for col in df.columns:
        s = df[col]
        rows.append(
            {
                "column": col,
                "dtype": str(s.dtype),
                "null_pct": round(s.isna().mean() * 100, 2),
                "nunique": s.nunique(dropna=True),
                "example": str(s.dropna().iloc[0]) if s.notna().any() else None,
            }
        )
    return pd.DataFrame(rows)


def value_counts_table(
    series: pd.Series,
    normalize: bool = True,
    top: int = 15,
) -> pd.DataFrame:
    """Return a tidy value-counts DataFrame."""
    vc = series.value_counts(dropna=False, normalize=normalize).head(top)
    return (
        vc.reset_index()
        .rename(columns={"index": series.name or "value", series.name or 0: "pct" if normalize else "count"})
    )
