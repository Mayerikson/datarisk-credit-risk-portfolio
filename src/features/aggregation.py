"""
aggregation.py

Client-level and temporal aggregations used as features.

Author: Data Science Team
Project: Datarisk Credit Risk Scoring
"""

from __future__ import annotations

from typing import List, Optional

import pandas as pd

from src.utils.logger import get_logger

logger = get_logger()


def client_payment_history_features(
    pagamentos: pd.DataFrame,
    client_col: str = "ID_CLIENTE",
    value_col: str = "VALOR",
    delay_col: Optional[str] = None,
) -> pd.DataFrame:
    """Aggregate historical payment behaviour per client.

    IMPORTANT: This function must be called only on past data relative
    to the prediction point (no future leakage).
    """
    logger.info("Building client payment history features")

    agg = {
        value_col: ["count", "sum", "mean", "std", "min", "max"],
    }
    if delay_col and delay_col in pagamentos.columns:
        agg[delay_col] = ["mean", "std", "max", "median"]

    features = pagamentos.groupby(client_col).agg(agg)
    features.columns = ["_".join(col).strip() for col in features.columns.values]
    features = features.reset_index()
    return features
