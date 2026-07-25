"""
leakage.py

Detection of potential data leakage sources.

Author: Data Science Team
Project: Datarisk Credit Risk Scoring
"""

from __future__ import annotations

from typing import Dict, List, Optional, Set

import pandas as pd

from src.utils.logger import get_logger

logger = get_logger()


class LeakageDetector:
    """Identify columns and patterns that may introduce leakage.

    Leakage sources typically examined:
    - Columns that contain information only known after the event
    - Target-related columns present in the feature matrix
    - Future timestamps used as features
    - Perfect predictors (near 100% correlation with target)

    Usage
    -----
    >>> detector = LeakageDetector(target_col="inadimplencia")
    >>> report = detector.scan(features_df, target_series)
    """

    # Columns that are almost always leakage in credit risk
    KNOWN_LEAKAGE_PATTERNS = {
        "data_pagamento",
        "data_pagto",
        "dt_pagamento",
        "status_pagamento",
        "dias_atraso",
        "atraso",
        "inadimplencia",
        "default",
        "target",
        "label",
        "y",
    }

    def __init__(self, target_col: str = "inadimplencia") -> None:
        self.target_col = target_col
        self.findings: List[Dict] = []

    def _add(self, check: str, severity: str, message: str, **kwargs) -> None:
        self.findings.append(
            {
                "check": check,
                "severity": severity,
                "message": message,
                **kwargs,
            }
        )
        logger.warning("[LEAKAGE][{}] {} — {}", severity.upper(), check, message)

    def check_forbidden_columns(self, columns: List[str]) -> None:
        """Flag columns whose names match known leakage patterns."""
        lower_map = {c.lower(): c for c in columns}
        for pattern in self.KNOWN_LEAKAGE_PATTERNS:
            if pattern in lower_map:
                self._add(
                    "forbidden_column",
                    "critical",
                    f"Column '{lower_map[pattern]}' matches known leakage pattern '{pattern}'",
                    column=lower_map[pattern],
                )

    def check_target_in_features(
        self,
        feature_cols: List[str],
    ) -> None:
        """Ensure the target column itself is not present among features."""
        if self.target_col in feature_cols:
            self._add(
                "target_in_features",
                "critical",
                f"Target column '{self.target_col}' is present in the feature matrix",
            )

    def check_high_cardinality_ids(
        self,
        df: pd.DataFrame,
        threshold: float = 0.9,
    ) -> None:
        """Flag columns that look like pure identifiers (almost unique)."""
        n = len(df)
        for col in df.columns:
            nunique = df[col].nunique(dropna=True)
            if nunique / max(n, 1) > threshold:
                self._add(
                    "high_cardinality_id",
                    "warning",
                    f"Column '{col}' has {nunique}/{n} unique values "
                    f"({nunique/n:.1%}) — possible identifier",
                    column=col,
                )

    def check_perfect_correlation(
        self,
        X: pd.DataFrame,
        y: pd.Series,
        threshold: float = 0.99,
    ) -> None:
        """Detect numeric features with near-perfect correlation to the target."""
        if y.nunique() < 2:
            return
        numeric = X.select_dtypes(include="number")
        for col in numeric.columns:
            try:
                corr = abs(numeric[col].corr(y))
                if corr >= threshold:
                    self._add(
                        "perfect_correlation",
                        "critical",
                        f"Feature '{col}' has |corr|={corr:.4f} with target",
                        column=col,
                        correlation=corr,
                    )
            except Exception:
                continue

    def scan(
        self,
        X: pd.DataFrame,
        y: Optional[pd.Series] = None,
    ) -> pd.DataFrame:
        """Run the full leakage scan.

        Args:
            X: Feature matrix (should NOT contain the target).
            y: Optional target series for correlation checks.

        Returns:
            DataFrame of findings.
        """
        self.findings = []
        logger.info("Scanning for potential data leakage")

        self.check_forbidden_columns(list(X.columns))
        self.check_target_in_features(list(X.columns))
        self.check_high_cardinality_ids(X)

        if y is not None:
            self.check_perfect_correlation(X, y)

        if not self.findings:
            logger.info("No obvious leakage patterns detected.")

        return pd.DataFrame(self.findings)
