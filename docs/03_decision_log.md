# 03 — Decision Log

All significant technical and business decisions are recorded here for full auditability.

| ID | Date | Decision | Rationale | Alternatives Considered | Owner |
|----|------|----------|-----------|--------------------------|-------|
| D-001 | 2026-07-25 | Project structure follows modular `src/` + notebooks as orchestration only | Industry standard (Nubank, iFood, QuintoAndar). Enables reuse, testing and future productionization | Monolithic notebook | Staff DS |
| D-002 | 2026-07-25 | Target definition: delay ≥ 5 days | Explicitly stated in public analyses of the case and common market practice for short-term commercial credit | ≥ 1 day, ≥ 30 days, never paid | Staff DS |
| D-003 | TBD | Time-based validation strategy | Prevents leakage and reflects real deployment | Random k-fold | - |
| D-004 | TBD | Primary metric: PR-AUC + KS | Class imbalance expected; ranking ability is more important than accuracy | ROC-AUC only | - |

---

## How to use this log

Every time a non-trivial decision is made (feature definition, model choice, threshold, data exclusion, etc.), add a new row with:

- Clear rationale
- Alternatives that were discarded and why
- Impact on business or technical risk

| D-005 | 2026-07-25 | Feature engineering modules separated by concern (temporal / categorical / numerical / aggregation) | Facilitates testing and reuse; follows SOLID | Monolithic feature script | Staff DS |
| D-006 | 2026-07-25 | Primary metrics: PR-AUC + KS + Brier | Reflects ranking quality and calibration needed in credit | Accuracy / F1 only | Staff DS |
| D-007 | 2026-07-25 | All notebooks follow the mandatory 12-section structure | Forces business thinking and documentation quality | Free-form notebooks | Staff DS |
| D-008 | 2026-07-25 | LeakageDetector as mandatory gate before training | Prevents the most common production failure in credit models | Manual review only | Staff DS |
