"""Tests for baseline models."""

import numpy as np
import pandas as pd
from src.modeling.baseline import MajorityBaseline, HistoricalRateBaseline


def test_majority_baseline():
    X = pd.DataFrame({"a": [1, 2, 3, 4]})
    y = pd.Series([0, 0, 0, 1])
    model = MajorityBaseline()
    model.fit(X, y)
    preds = model.predict(X)
    assert len(preds) == 4
    proba = model.predict_proba(X)
    assert proba.shape == (4, 2)


def test_historical_rate_baseline():
    X = pd.DataFrame({"a": [1, 2, 3, 4]})
    y = pd.Series([0, 0, 1, 1])
    model = HistoricalRateBaseline()
    model.fit(X, y)
    assert abs(model.rate_ - 0.5) < 1e-6
    proba = model.predict_proba(X)
    assert np.allclose(proba[:, 1], 0.5)
