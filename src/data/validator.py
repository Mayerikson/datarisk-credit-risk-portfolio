"""
validator.py

Data quality validation layer.
Performs schema, completeness and basic business-rule checks.

Author: Data Science Team
Project: Datarisk Credit Risk Scoring
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

import pandas as pd

from src.utils.logger import get_logger

logger = get_logger()


@dataclass
class ValidationResult:
    """Container for the outcome of a validation run."""

    name: str
    passed: bool
    message: str
    details: Dict[str, Any] = field(default_factory=dict)


class DataValidator:
    """Validate raw datasets against expected schema and quality rules.

    Usage
    -----
    >>> validator = DataValidator()
    >>> results = validator.validate_all(data_dict)
    >>> validator.report(results)
    """

    # Expected columns (will be refined after first real load)
    EXPECTED_COLUMNS: Dict[str, List[str]] = {
        "cadastral": [
            "ID_CLIENTE",
            "DATA_CADASTRO",
            "DDD",
            "FLAG_PF",
            "SEGMENTO_INDUSTRIAL",
            "DOMINIO_EMAIL",
            "PORTE",
            "CEP_2_DIG",
        ],
        "info": [
            "ID_CLIENTE",
            "SAFRA_REF",
            "RENDA_MES_ANTERIOR",
            "NO_FUNCIONARIOS",
        ],
        "pagamentos_dev": [
            "ID_CLIENTE",
            "SAFRA_REF",
            "DATA_EMISSAO_DOCUMENTO",
            "DATA_PAGAMENTO",
            "DATA_VENCIMENTO",
            "VALOR_A_PAGAR",
            "TAXA",
        ],
        "pagamentos_test": [
            "ID_CLIENTE",
            "SAFRA_REF",
            "DATA_EMISSAO_DOCUMENTO",
            "DATA_VENCIMENTO",
            "VALOR_A_PAGAR",
            "TAXA",
        ],
    }

    def __init__(self, strict: bool = False) -> None:
        """
        Args:
            strict: If True, raise on any failed check. Otherwise only log.
        """
        self.strict = strict
        self.results: List[ValidationResult] = []

    def _add(self, result: ValidationResult) -> None:
        self.results.append(result)
        level = "info" if result.passed else "warning"
        getattr(logger, level)("[{}] {} — {}", result.name, "PASS" if result.passed else "FAIL", result.message)
        if self.strict and not result.passed:
            raise ValueError(f"Validation failed: {result.name} — {result.message}")

    def check_not_empty(self, name: str, df: pd.DataFrame) -> ValidationResult:
        passed = len(df) > 0
        return ValidationResult(
            name=f"{name}.not_empty",
            passed=passed,
            message=f"rows={len(df)}" if passed else "DataFrame is empty",
            details={"rows": len(df)},
        )

    def check_columns(
        self,
        name: str,
        df: pd.DataFrame,
        expected: Optional[List[str]] = None,
    ) -> ValidationResult:
        expected = expected or self.EXPECTED_COLUMNS.get(name, [])
        missing = [c for c in expected if c not in df.columns]
        extra = [c for c in df.columns if c not in expected]

        passed = len(missing) == 0
        msg = "All expected columns present"
        if missing:
            msg = f"Missing columns: {missing}"
        if extra:
            msg += f" | Extra columns: {extra}"

        return ValidationResult(
            name=f"{name}.columns",
            passed=passed,
            message=msg,
            details={"missing": missing, "extra": extra, "observed": list(df.columns)},
        )

    def check_duplicates(
        self,
        name: str,
        df: pd.DataFrame,
        subset: Optional[List[str]] = None,
    ) -> ValidationResult:
        if subset is None:
            n_dup = df.duplicated().sum()
        else:
            n_dup = df.duplicated(subset=subset).sum()

        passed = n_dup == 0
        return ValidationResult(
            name=f"{name}.duplicates",
            passed=passed,
            message=f"duplicate rows={n_dup}",
            details={"n_duplicates": int(n_dup)},
        )

    def check_null_rate(
        self,
        name: str,
        df: pd.DataFrame,
        threshold: float = 0.5,
    ) -> ValidationResult:
        null_pct = df.isna().mean()
        high_null = null_pct[null_pct > threshold].to_dict()
        passed = len(high_null) == 0
        return ValidationResult(
            name=f"{name}.null_rate",
            passed=passed,
            message="No column exceeds null threshold" if passed else f"High null columns: {high_null}",
            details={"null_pct": null_pct.to_dict(), "threshold": threshold},
        )

    def validate_dataset(
        self,
        name: str,
        df: pd.DataFrame,
        key_columns: Optional[List[str]] = None,
    ) -> List[ValidationResult]:
        """Run the full suite of checks for a single dataset."""
        results = []
        results.append(self.check_not_empty(name, df))
        results.append(self.check_columns(name, df))
        results.append(self.check_duplicates(name, df, subset=key_columns))
        results.append(self.check_null_rate(name, df))
        for r in results:
            self._add(r)
        return results

    def validate_all(self, data: Dict[str, pd.DataFrame]) -> List[ValidationResult]:
        """Validate every dataset in the dictionary."""
        self.results = []
        logger.info("Starting validation of {} datasets", len(data))

        key_map = {
            "cadastral": ["ID_CLIENTE"],
            "info": ["ID_CLIENTE", "SAFRA_REF"],
            "pagamentos_dev": None,  # will refine later
            "pagamentos_test": None,
        }

        for name, df in data.items():
            self.validate_dataset(name, df, key_columns=key_map.get(name))

        n_pass = sum(1 for r in self.results if r.passed)
        n_fail = len(self.results) - n_pass
        logger.info("Validation finished | passed={} | failed={}", n_pass, n_fail)
        return self.results

    def report(self, results: Optional[List[ValidationResult]] = None) -> pd.DataFrame:
        """Return a tidy DataFrame with all validation results."""
        results = results or self.results
        return pd.DataFrame(
            [
                {
                    "check": r.name,
                    "passed": r.passed,
                    "message": r.message,
                }
                for r in results
            ]
        )
