# 05 — Project Conventions

## 1. Code Style

- **PEP 8** + **Black** (line length 88)
- **Ruff** for linting
- **Type hints** mandatory on all public functions and methods
- **Google-style docstrings**

```python
def calculate_delay(due_date: pd.Series, payment_date: pd.Series) -> pd.Series:
    """Calculate payment delay in days.

    Args:
        due_date: Series of due dates.
        payment_date: Series of actual payment dates.

    Returns:
        Series of integer delays (days). Negative values mean early payment.
    """
```

## 2. Module Header

Every Python file must start with:

```python
"""
Module name

Short responsibility description.

Author: Data Science Team
Project: Datarisk Credit Risk Scoring
"""
```

## 3. Imports Order

1. Standard library
2. Third-party
3. Local (`src.*`)

Separated by blank lines. Sorted with `isort`.

## 4. Notebook Structure (mandatory)

Every notebook must contain exactly these sections:

1. Objetivo  
2. Contexto  
3. Perguntas de negócio  
4. Hipóteses  
5. Desenvolvimento  
6. Evidências  
7. Insights  
8. Impacto para o negócio  
9. Decisões  
10. Limitações  
11. Próximos passos  
12. Executive Summary  

## 5. Naming

| Entity | Convention | Example |
|--------|------------|---------|
| Modules | snake_case | `loader.py` |
| Classes | PascalCase | `DataValidator` |
| Functions | snake_case | `load_raw_data` |
| Constants | UPPER_SNAKE | `DEFAULT_DELAY_THRESHOLD` |
| Config keys | snake_case | `target_delay_days` |

## 6. Logging

Use `loguru` via the centralized logger in `src.utils.logger`.

Never use bare `print()` in production modules.

## 7. Testing

- Unit tests for every pure function
- Integration tests for data pipelines
- Minimum coverage target: 70% on `src/`

## 8. No Magic Numbers

All thresholds, paths and hyperparameters must come from `configs/` or constants defined at module level.
