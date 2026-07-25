# Credit Risk Scoring — Datarisk Case (Junior DS)

**Author:** [mayerikson](https://github.com/mayerikson)

> **Portfolio Project** | Professional-grade credit risk modeling pipeline  
> Inspired by engineering standards from Nubank, iFood, Mercado Livre, Stone and QuintoAndar.

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Ruff](https://img.shields.io/badge/lint-ruff-red)](https://github.com/astral-sh/ruff)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## 1. Overview

This repository contains a complete **end-to-end credit risk scoring solution** developed as a response to the [Datarisk Junior Data Scientist technical case](https://github.com/datarisk-io/datarisk-case-ds-junior).

**Business problem**: Predict the probability that a monthly invoice will become delinquent (payment delay ≥ 5 days).

The solution is designed not only to solve the case, but to serve as a **production-ready portfolio project** demonstrating:

- Software Engineering best practices
- Data Engineering & Data Quality
- Exploratory Data Analysis
- Feature Engineering (temporal-safe)
- Machine Learning (baseline + tree ensembles)
- Model Explainability (SHAP, Permutation Importance)
- Business translation & risk analysis
- Professional documentation & decision logging

---

## 2. Project Architecture

```
datarisk-credit-risk/
├── configs/                 # YAML configuration files
├── data/
│   ├── raw/                 # Original CSVs (gitignored)
│   ├── processed/           # Cleaned & feature-engineered datasets
│   └── external/            # Any external enrichment
├── docs/                    # Project documentation
│   ├── 01_project_blueprint.md
│   ├── 02_data_dictionary.md
│   ├── 03_decision_log.md
│   ├── 04_risk_register.md
│   └── 05_project_conventions.md
├── models/                  # Serialized models & artifacts
├── notebooks/               # Orchestration + storytelling only
│   ├── 00_project_setup.ipynb
│   ├── 00_build_src.ipynb
│   ├── 01_data_loading_understanding.ipynb
│   ├── 02_exploratory_data_analysis.ipynb
│   ├── 03_target_definition.ipynb
│   ├── 04_feature_engineering.ipynb
│   ├── 05_baseline_model.ipynb
│   ├── 06_model_comparison.ipynb
│   ├── 07_model_interpretability.ipynb
│   └── 08_business_report.ipynb
├── reports/figures/         # Generated plots
├── src/                     # All reusable production code
│   ├── data/                # Loading, validation, profiling, leakage
│   ├── features/            # Feature engineering modules
│   ├── modeling/            # Train, evaluate, explain, predict
│   ├── visualization/       # Plotting utilities
│   └── utils/               # Config, logger, helpers
├── tests/                   # Unit & integration tests
├── Makefile
├── pyproject.toml
├── requirements.txt
└── README.md
```

---

## 3. How to Run

```bash
# 1. Clone the repository
git clone <your-repo-url>
cd datarisk-credit-risk

# 2. Create virtual environment
python -m venv .venv
source .venv/bin/activate   # Linux/Mac
# .venv\Scripts\activate    # Windows

# 3. Install dependencies
make install-dev

# 4. Place raw data files in data/raw/
#    - base_cadastral.csv
#    - base_info.csv
#    - base_pagamentos_desenvolvimento.csv
#    - base_pagamentos_teste.csv

# 5. Execute notebooks in order (or use the Makefile targets later)
```

---

## 4. Key Results (temporal validation, cut=2020-12)

| Metric    | Baseline | Random Forest | XGBoost | **LightGBM** |
|-----------|----------|---------------|---------|--------------|
| ROC-AUC   | 0.500    | 0.938         | 0.934   | **0.936**    |
| PR-AUC    | 0.063    | 0.564         | 0.561   | **0.591**    |
| KS        | 0.000    | **0.754**     | 0.718   | 0.728        |
| Brier     | 0.059    | 0.118         | **0.071** | 0.082      |

**Target rate:** 7.02% | **Best model:** LightGBM | **Suggested threshold:** 0.15 (recall 96%, flag 34%)

**COVID note:** Default rate spiked to 14–16% in Feb–Mar 2020, then normalized. Model validated on post-peak period.

---

## 5. Business Impact

- **Priorização de cobrança:** threshold 0,15 captura ~96% dos inadimplentes acionando ~34% da base.
- **Drivers de risco:** histórico de atraso do cliente (hist_inad_rate, hist_atraso_mean) domina o score.
- **COVID:** pico de inadimplência em fev–mar/2020 (14–16%), com normalização posterior; modelo validado no período pós-pico.
- **Calibração:** o modelo ordena bem (KS ~0,73); para expected loss, calibração adicional é recomendada.

## 6. Next Steps

- [ ] Calibração isotônica / Platt scaling
- [ ] Monitoramento PSI/CSI por safra
- [ ] Política diferenciada para clientes novos (sem histórico)
- [ ] (Opcional) API de scoring e tuning com Optuna
---

## License

MIT License — feel free to use this project as a reference for your own portfolio.
