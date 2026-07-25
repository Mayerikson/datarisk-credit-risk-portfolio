"""
train.py

Training pipelines for credit risk models.

Author: Data Science Team
Project: Datarisk Credit Risk Scoring
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Optional, Tuple

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

from src.utils.config import get_config, PROJECT_ROOT
from src.utils.logger import get_logger

logger = get_logger()


def train_random_forest(
    X: pd.DataFrame,
    y: pd.Series,
    params: Optional[Dict[str, Any]] = None,
) -> RandomForestClassifier:
    """Train a Random Forest classifier."""
    cfg = get_config()
    p = params or {
        "n_estimators": cfg.modeling.random_forest.n_estimators,
        "max_depth": cfg.modeling.random_forest.max_depth,
        "min_samples_leaf": cfg.modeling.random_forest.min_samples_leaf,
        "n_jobs": cfg.modeling.random_forest.n_jobs,
        "random_state": cfg.project.random_seed,
        "class_weight": "balanced",
    }
    logger.info("Training RandomForest with params={}", p)
    model = RandomForestClassifier(**p)
    model.fit(X, y)
    return model


def train_xgboost(
    X: pd.DataFrame,
    y: pd.Series,
    params: Optional[Dict[str, Any]] = None,
):
    """Train an XGBoost classifier (if installed)."""
    try:
        from xgboost import XGBClassifier
    except ImportError:
        raise ImportError("xgboost is not installed. Run: pip install xgboost")

    cfg = get_config()
    p = params or {
        "n_estimators": cfg.modeling.xgboost.n_estimators,
        "max_depth": cfg.modeling.xgboost.max_depth,
        "learning_rate": cfg.modeling.xgboost.learning_rate,
        "subsample": cfg.modeling.xgboost.subsample,
        "colsample_bytree": cfg.modeling.xgboost.colsample_bytree,
        "random_state": cfg.project.random_seed,
        "eval_metric": "logloss",
        "use_label_encoder": False,
    }
    logger.info("Training XGBoost with params={}", p)
    model = XGBClassifier(**p)
    model.fit(X, y)
    return model


def train_lightgbm(
    X: pd.DataFrame,
    y: pd.Series,
    params: Optional[Dict[str, Any]] = None,
):
    """Train a LightGBM classifier (if installed)."""
    try:
        from lightgbm import LGBMClassifier
    except ImportError:
        raise ImportError("lightgbm is not installed. Run: pip install lightgbm")

    cfg = get_config()
    p = params or {
        "n_estimators": cfg.modeling.lightgbm.n_estimators,
        "max_depth": cfg.modeling.lightgbm.max_depth,
        "learning_rate": cfg.modeling.lightgbm.learning_rate,
        "subsample": cfg.modeling.lightgbm.subsample,
        "colsample_bytree": cfg.modeling.lightgbm.colsample_bytree,
        "random_state": cfg.project.random_seed,
        "class_weight": "balanced",
    }
    logger.info("Training LightGBM with params={}", p)
    model = LGBMClassifier(**p)
    model.fit(X, y)
    return model


def save_model(model: Any, name: str) -> Path:
    """Persist a trained model to the models directory."""
    cfg = get_config()
    path = PROJECT_ROOT / cfg.paths.models / f"{name}.joblib"
    path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, path)
    logger.info("Model saved to {}", path)
    return path


def load_model(name: str) -> Any:
    """Load a previously saved model."""
    cfg = get_config()
    path = PROJECT_ROOT / cfg.paths.models / f"{name}.joblib"
    if not path.exists():
        raise FileNotFoundError(f"Model not found: {path}")
    return joblib.load(path)
