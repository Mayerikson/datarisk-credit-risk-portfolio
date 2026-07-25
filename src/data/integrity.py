"""
integrity.py

Referential integrity and consistency checks between datasets.

Author: Data Science Team
Project: Datarisk Credit Risk Scoring
"""

from __future__ import annotations

from typing import Dict, List, Optional, Set

import pandas as pd

from src.utils.logger import get_logger

logger = get_logger()


class IntegrityChecker:
    """Verify referential integrity and key consistency across tables.

    Usage
    -----
    >>> checker = IntegrityChecker()
    >>> report = checker.run(data)
    """

    def __init__(self) -> None:
        self.findings: List[Dict] = []

    def _log_finding(self, check: str, passed: bool, message: str, **kwargs) -> None:
        self.findings.append(
            {"check": check, "passed": passed, "message": message, **kwargs}
        )
        level = "info" if passed else "warning"
        getattr(logger, level)("[{}] {} — {}", check, "PASS" if passed else "FAIL", message)

    def check_primary_key(
        self,
        df: pd.DataFrame,
        key_cols: List[str],
        name: str,
    ) -> None:
        """Verify that the key is unique and non-null."""
        nulls = df[key_cols].isna().any(axis=1).sum()
        dups = df.duplicated(subset=key_cols).sum()
        passed = nulls == 0 and dups == 0
        msg = f"nulls={nulls} | duplicates={dups}"
        self._log_finding(f"{name}.pk", passed, msg, nulls=nulls, duplicates=dups)

    def check_foreign_key(
        self,
        child: pd.DataFrame,
        parent: pd.DataFrame,
        key: str,
        child_name: str,
        parent_name: str,
    ) -> None:
        """Verify that every key in child exists in parent."""
        child_keys: Set = set(child[key].dropna().unique())
        parent_keys: Set = set(parent[key].dropna().unique())
        orphans = child_keys - parent_keys
        n_orphans = len(orphans)
        passed = n_orphans == 0
        msg = f"orphan keys={n_orphans}"
        if n_orphans > 0 and n_orphans <= 10:
            msg += f" | examples={list(orphans)[:5]}"
        self._log_finding(
            f"{child_name}->{parent_name}.fk",
            passed,
            msg,
            n_orphans=n_orphans,
        )

    def check_coverage(
        self,
        left: pd.DataFrame,
        right: pd.DataFrame,
        key: str,
        left_name: str,
        right_name: str,
    ) -> None:
        """Report how many keys of left appear in right."""
        left_keys = set(left[key].dropna().unique())
        right_keys = set(right[key].dropna().unique())
        intersection = left_keys & right_keys
        coverage = len(intersection) / len(left_keys) if left_keys else 0.0
        msg = f"coverage={coverage:.1%} ({len(intersection)}/{len(left_keys)})"
        self._log_finding(
            f"{left_name}∩{right_name}.coverage",
            True,  # informational
            msg,
            coverage=coverage,
        )

    def run(self, data: Dict[str, pd.DataFrame]) -> pd.DataFrame:
        """Execute the full integrity suite.

        Expected keys in data: cadastral, info, pagamentos_dev, pagamentos_test.
        """
        self.findings = []
        logger.info("Running referential integrity checks")

        cadastral = data.get("cadastral")
        info = data.get("info")
        pag_dev = data.get("pagamentos_dev")
        pag_test = data.get("pagamentos_test")

        if cadastral is not None:
            self.check_primary_key(cadastral, ["ID_CLIENTE"], "cadastral")

        if info is not None:
            self.check_primary_key(info, ["ID_CLIENTE", "SAFRA_REF"], "info")

        if cadastral is not None and info is not None:
            self.check_foreign_key(info, cadastral, "ID_CLIENTE", "info", "cadastral")
            self.check_coverage(cadastral, info, "ID_CLIENTE", "cadastral", "info")

        if cadastral is not None and pag_dev is not None:
            self.check_foreign_key(pag_dev, cadastral, "ID_CLIENTE", "pagamentos_dev", "cadastral")
            self.check_coverage(cadastral, pag_dev, "ID_CLIENTE", "cadastral", "pagamentos_dev")

        if cadastral is not None and pag_test is not None:
            self.check_foreign_key(pag_test, cadastral, "ID_CLIENTE", "pagamentos_test", "cadastral")

        if pag_dev is not None and info is not None:
            # Optional: check safra alignment later
            pass

        return pd.DataFrame(self.findings)
