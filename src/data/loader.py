"""
loader.py

Responsible for loading raw CSV files into pandas DataFrames
with consistent typing and basic sanity checks.

Author: Data Science Team
Project: Datarisk Credit Risk Scoring
"""

from __future__ import annotations

from pathlib import Path
from typing import Dict, Optional, Tuple

import pandas as pd

from src.utils.config import PROJECT_ROOT, get_config
from src.utils.logger import get_logger

logger = get_logger()


class DataLoader:
    """Load all raw datasets required by the credit risk pipeline.

    Usage
    -----
    >>> loader = DataLoader()
    >>> data = loader.load_all()
    >>> cadastral = data["cadastral"]
    """

    def __init__(self, raw_dir: Optional[Path] = None) -> None:
        """
        Args:
            raw_dir: Directory containing the raw CSV files.
                     Defaults to the path defined in config.
        """
        cfg = get_config()
        self.cfg = cfg
        self.raw_dir = Path(raw_dir) if raw_dir else cfg.paths.resolve("raw_data")
        self.files = cfg.data.files
        self.sep = cfg.data.separator
        self.encoding = cfg.data.encoding

        if not self.raw_dir.exists():
            raise FileNotFoundError(
                f"Raw data directory does not exist: {self.raw_dir}\n"
                "Please place the CSV files inside data/raw/"
            )

    def _read_csv(
        self,
        filename: str,
        dtype: Optional[Dict[str, str]] = None,
        parse_dates: Optional[list] = None,
    ) -> pd.DataFrame:
        """Internal helper to read a single CSV with project defaults."""
        path = self.raw_dir / filename
        if not path.exists():
            raise FileNotFoundError(f"File not found: {path}")

        logger.info("Loading {} ...", filename)

        df = pd.read_csv(
            path,
            sep=self.sep,
            encoding=self.encoding,
            dtype=dtype,
            parse_dates=parse_dates,
            low_memory=False,
        )

        logger.info(
            "  → shape={} | memory={:.2f} MB",
            df.shape,
            df.memory_usage(deep=True).sum() / (1024 ** 2),
        )
        return df

    def load_cadastral(self) -> pd.DataFrame:
        """Load client cadastral (static) information."""
        # Keep everything as string initially; typing will be refined later
        return self._read_csv(self.files.cadastral, dtype=str)

    def load_info(self) -> pd.DataFrame:
        """Load monthly client information (renda, funcionários, etc.)."""
        return self._read_csv(self.files.info, dtype=str)

    def load_pagamentos_dev(self) -> pd.DataFrame:
        """Load development (training) payment history."""
        return self._read_csv(self.files.pagamentos_dev, dtype=str)

    def load_pagamentos_test(self) -> pd.DataFrame:
        """Load test (scoring) payment data."""
        return self._read_csv(self.files.pagamentos_test, dtype=str)

    def load_all(self) -> Dict[str, pd.DataFrame]:
        """Load every raw dataset and return a dictionary.

        Returns:
            Dict with keys: cadastral, info, pagamentos_dev, pagamentos_test.
        """
        logger.info("Starting full data load from {}", self.raw_dir)

        data = {
            "cadastral": self.load_cadastral(),
            "info": self.load_info(),
            "pagamentos_dev": self.load_pagamentos_dev(),
            "pagamentos_test": self.load_pagamentos_test(),
        }

        logger.info("All datasets loaded successfully.")
        return data

    def summary(self, data: Optional[Dict[str, pd.DataFrame]] = None) -> pd.DataFrame:
        """Return a quick overview table of all loaded datasets."""
        if data is None:
            data = self.load_all()

        rows = []
        for name, df in data.items():
            rows.append(
                {
                    "dataset": name,
                    "rows": len(df),
                    "columns": len(df.columns),
                    "memory_mb": round(df.memory_usage(deep=True).sum() / (1024 ** 2), 2),
                    "null_pct": round(df.isna().mean().mean() * 100, 2),
                }
            )
        return pd.DataFrame(rows)
