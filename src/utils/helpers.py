"""
helpers.py

Generic utility functions used across the project.

Author: Data Science Team
Project: Datarisk Credit Risk Scoring
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Optional, Union

import pandas as pd


def ensure_dir(path: Union[str, Path]) -> Path:
    """Create directory if it does not exist and return the Path object."""
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p


def memory_usage_mb(df: pd.DataFrame) -> float:
    """Return approximate memory usage of a DataFrame in megabytes."""
    return df.memory_usage(deep=True).sum() / (1024 ** 2)


def reduce_memory_usage(df: pd.DataFrame, verbose: bool = False) -> pd.DataFrame:
    """Downcast numeric columns to reduce memory footprint.

    Args:
        df: Input DataFrame.
        verbose: If True, print memory reduction.

    Returns:
        DataFrame with optimized dtypes.
    """
    start_mem = memory_usage_mb(df)

    for col in df.columns:
        col_type = df[col].dtype

        if col_type != object and col_type.name != "category":
            c_min = df[col].min()
            c_max = df[col].max()

            if str(col_type).startswith("int"):
                if c_min >= 0:
                    if c_max < 255:
                        df[col] = df[col].astype("uint8")
                    elif c_max < 65535:
                        df[col] = df[col].astype("uint16")
                    elif c_max < 4294967295:
                        df[col] = df[col].astype("uint32")
                else:
                    if c_min > -128 and c_max < 127:
                        df[col] = df[col].astype("int8")
                    elif c_min > -32768 and c_max < 32767:
                        df[col] = df[col].astype("int16")
                    elif c_min > -2147483648 and c_max < 2147483647:
                        df[col] = df[col].astype("int32")
            else:
                df[col] = df[col].astype("float32")

    end_mem = memory_usage_mb(df)
    if verbose:
        print(f"Memory: {start_mem:.2f} MB → {end_mem:.2f} MB "
              f"({100 * (start_mem - end_mem) / start_mem:.1f}% reduction)")

    return df


def list_files(directory: Union[str, Path], pattern: str = "*") -> List[Path]:
    """Return sorted list of files matching a pattern inside a directory."""
    path = Path(directory)
    if not path.exists():
        return []
    return sorted(path.glob(pattern))
