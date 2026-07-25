"""
profiler.py

Produces a comprehensive data profile (schema, distributions,
missingness, cardinality, basic stats).

Author: Data Science Team
Project: Datarisk Credit Risk Scoring
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

import numpy as np
import pandas as pd

from src.utils.logger import get_logger

logger = get_logger()


class DataProfiler:
    """Generate a rich profile of one or more DataFrames.

    Usage
    -----
    >>> profiler = DataProfiler()
    >>> profile = profiler.profile(df, name="cadastral")
    >>> profiler.profile_all(data_dict)
    """

    def __init__(self) -> None:
        self.profiles: Dict[str, pd.DataFrame] = {}

    def _infer_type(self, series: pd.Series) -> str:
        """Heuristic type classification."""
        if pd.api.types.is_datetime64_any_dtype(series):
            return "datetime"
        if pd.api.types.is_bool_dtype(series):
            return "boolean"
        if pd.api.types.is_numeric_dtype(series):
            return "numeric"
        nunique = series.nunique(dropna=True)
        if nunique < 50 and nunique / max(len(series), 1) < 0.05:
            return "categorical"
        return "text"

    def profile_column(self, series: pd.Series, name: str) -> Dict[str, Any]:
        """Profile a single column."""
        total = len(series)
        null_count = series.isna().sum()
        null_pct = null_count / total if total else 0.0
        nunique = series.nunique(dropna=True)
        inferred = self._infer_type(series)

        result: Dict[str, Any] = {
            "column": name,
            "dtype": str(series.dtype),
            "inferred_type": inferred,
            "count": total,
            "null_count": int(null_count),
            "null_pct": round(null_pct * 100, 2),
            "nunique": int(nunique),
            "unique_pct": round(nunique / total * 100, 2) if total else 0.0,
        }

        if inferred == "numeric":
            desc = series.describe(percentiles=[0.01, 0.05, 0.25, 0.5, 0.75, 0.95, 0.99])
            result.update(
                {
                    "mean": round(float(desc.get("mean", np.nan)), 4),
                    "std": round(float(desc.get("std", np.nan)), 4),
                    "min": float(desc.get("min", np.nan)),
                    "p01": float(desc.get("1%", np.nan)),
                    "p05": float(desc.get("5%", np.nan)),
                    "p25": float(desc.get("25%", np.nan)),
                    "p50": float(desc.get("50%", np.nan)),
                    "p75": float(desc.get("75%", np.nan)),
                    "p95": float(desc.get("95%", np.nan)),
                    "p99": float(desc.get("99%", np.nan)),
                    "max": float(desc.get("max", np.nan)),
                }
            )
        elif inferred in ("categorical", "boolean"):
            top = series.value_counts(dropna=True).head(10)
            result["top_values"] = top.to_dict()

        return result

    def profile(
        self,
        df: pd.DataFrame,
        name: str = "dataset",
    ) -> pd.DataFrame:
        """Profile every column of a DataFrame.

        Returns:
            DataFrame with one row per column.
        """
        logger.info("Profiling dataset '{}' (shape={})", name, df.shape)
        rows = [self.profile_column(df[col], col) for col in df.columns]
        profile_df = pd.DataFrame(rows)
        self.profiles[name] = profile_df
        return profile_df

    def profile_all(self, data: Dict[str, pd.DataFrame]) -> Dict[str, pd.DataFrame]:
        """Profile every dataset in the dictionary."""
        for name, df in data.items():
            self.profile(df, name=name)
        return self.profiles

    def summary_table(self) -> pd.DataFrame:
        """High-level summary across all profiled datasets."""
        rows = []
        for name, profile in self.profiles.items():
            rows.append(
                {
                    "dataset": name,
                    "n_columns": len(profile),
                    "avg_null_pct": round(profile["null_pct"].mean(), 2),
                    "high_null_cols": int((profile["null_pct"] > 30).sum()),
                    "numeric_cols": int((profile["inferred_type"] == "numeric").sum()),
                    "categorical_cols": int((profile["inferred_type"] == "categorical").sum()),
                }
            )
        return pd.DataFrame(rows)
