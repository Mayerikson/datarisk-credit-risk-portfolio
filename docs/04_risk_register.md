# 04 — Risk Register

| ID | Risk | Category | Probability | Impact | Mitigation | Status |
|----|------|----------|-------------|--------|------------|--------|
| R-001 | Data leakage via future information in features | Technical | High | Critical | Strict temporal feature engineering + leakage module | Open |
| R-002 | Target leakage (payment date used incorrectly) | Technical | Medium | Critical | Target created only after due date logic is validated | Open |
| R-003 | High class imbalance | Modeling | High | High | Use PR-AUC, class weights, threshold optimization | Open |
| R-004 | Concept drift between train and test safras | Business | Medium | High | Monitor PSI/CSI; time-based validation | Open |
| R-005 | Missing values in critical fields (renda, funcionários) | Data Quality | Medium | Medium | Explicit imputation strategy + missing indicators | Open |
| R-006 | PII exposure (e-mail, CEP) | Compliance | Low | High | Never use e-mail as feature; hash or drop | Open |
| R-007 | Overfitting on small client base | Modeling | Medium | High | Strong regularization + temporal CV | Open |
| R-008 | Model not calibrated for expected loss | Business | Medium | High | Isotonic / Platt scaling + business simulation | Open |

---

## Risk Review Cadence

- After each major notebook (01–08)
- Before any model is considered “final”
- Before generating the submission file

| R-009 | Concept drift em choques macro (ex.: COVID fev-mar/2020) | Business | Medium | High | Monitorar taxa e PSI por safra; flag de regime de stress | Open |
| R-010 | Calibração imperfeita nos decis altos (proba > taxa real) | Modeling | Medium | Medium | Isotonic / Platt scaling antes de expected loss | Open |
| R-011 | Clientes novos sem histórico comportamental | Modeling | High | Medium | Política separada; features cadastrais + valor | Open |
