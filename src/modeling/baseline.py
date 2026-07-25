"""
baseline.py

Simple baseline models for credit risk scoring.

Author: Data Science Team
Project: Datarisk Credit Risk Scoring
"""

from __future__ import annotations

from typing import Any, Dict, Optional

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, ClassifierMixin
from sklearn.dummy import DummyClassifier

from src.utils.logger import get_logger

logger = get_logger()


class MajorityBaseline(BaseEstimator, ClassifierMixin):
    """Always predicts the majority class (or a fixed probability)."""

    def __init__(self, strategy: str = "most_frequent") -> None:
        self.strategy = strategy
        self.model_ = DummyClassifier(strategy=strategy)

    def fit(self, X: pd.DataFrame, y: pd.Series) -> "MajorityBaseline":
        logger.info("Fitting MajorityBaseline (strategy={})", self.strategy)
        self.model_.fit(X, y)
        return self

    def predict(self, X: pd.DataFrame) -> np.ndarray:
        return self.model_.predict(X)

    def predict_proba(self, X: pd.DataFrame) -> np.ndarray:
        return self.model_.predict_proba(X)


class HistoricalRateBaseline(BaseEstimator, ClassifierMixin):
    """Predicts the global historical default rate for every observation."""

    def __init__(self) -> None:
        self.rate_: float = 0.0

    def fit(self, X: pd.DataFrame, y: pd.Series) -> "HistoricalRateBaseline":
        self.rate_ = float(y.mean())
        logger.info("Historical default rate = {:.4f}", self.rate_)
        return self

    def predict(self, X: pd.DataFrame) -> np.ndarray:
        return (np.full(len(X), self.rate_) >= 0.5).astype(int)

    def predict_proba(self, X: pd.DataFrame) -> np.ndarray:
        proba = np.full((len(X), 2), 1.0 - self.rate_)
        proba[:, 1] = self.rate_
        return proba
