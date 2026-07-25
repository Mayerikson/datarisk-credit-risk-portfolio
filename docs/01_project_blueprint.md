# 01 — Project Blueprint

## 1. Business Problem

Predict the **probability of delinquency** (inadimplência) for monthly invoices.

**Definition of target (to be confirmed in notebook 03):**  
A payment is considered delinquent when `DATA_PAGAMENTO - DATA_VENCIMENTO ≥ 5 days`.

## 2. Success Metrics

### Technical
- ROC-AUC
- PR-AUC (primary — class imbalance expected)
- KS Statistic
- Brier Score / Calibration
- Stability over time (PSI / CSI)

### Business
- Expected Loss reduction
- Ability to rank clients by risk for collection prioritization
- Explainability for credit policy decisions

## 3. Scope

### In Scope
- End-to-end pipeline from raw CSVs to scored probabilities
- Feature engineering without leakage
- Model comparison (Baseline + RF + XGBoost + LightGBM)
- Full explainability
- Business translation

### Out of Scope (for this portfolio version)
- Real-time API serving
- Continuous training / MLOps platform
- External data enrichment (bureau, etc.)

## 4. Data Sources

| File | Description | Grain |
|------|-------------|-------|
| `base_cadastral.csv` | Client static attributes | 1 row per client |
| `base_info.csv` | Monthly financial snapshot | 1 row per client × safra |
| `base_pagamentos_desenvolvimento.csv` | Historical invoices (train) | 1 row per invoice |
| `base_pagamentos_teste.csv` | Recent invoices (score) | 1 row per invoice |

## 5. High-Level Architecture

```
Raw CSVs
   ↓
Data Loading + Validation + Integrity Checks
   ↓
Target Definition (temporal safe)
   ↓
Feature Engineering (aggregation + temporal + categorical)
   ↓
Train / Validation split (time-based when possible)
   ↓
Modeling (Baseline → Ensembles)
   ↓
Explainability + Error Analysis
   ↓
Business Report + Recommendations
```

## 6. Risks & Assumptions

See `04_risk_register.md`.

## 7. Delivery Cadence

This project is built incrementally following the sequence defined by the Staff DS:

1. Project Setup
2. Config
3. Loader
4. Validator
5. Profiler
6. Integrity
7. Leakage
8. Summary
9. Notebooks 01 → 08
