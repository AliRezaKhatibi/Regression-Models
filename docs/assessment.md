# Assessment rubric (100 points)

| Dimension | Points | Full-credit evidence |
|---|---:|---|
| Mathematical understanding | 20 | Correct objective, derivation, assumptions, interpretation |
| Data and leakage control | 20 | Provenance, justified split, preprocessing inside folds |
| Model implementation | 15 | Deterministic code, sensible baseline and validated predictions |
| Evaluation | 20 | Appropriate metrics, fixed protocol, uncertainty and failure analysis |
| Reproducibility | 15 | Environment, seeds, runnable scripts, raw output |
| Communication | 10 | Honest figures, limitations, clear report |

## Oral self-check

1. Why is least squares a projection? Answer: the residual is orthogonal to the design column space.
2. Why is R² sometimes negative? Answer: SSE exceeds the evaluated sample's centered SST.
3. Why standardize before Lasso? Answer: coefficient penalties otherwise depend on feature units.
4. Why nested CV? Answer: separate selection from estimation of selection-procedure performance.
5. What does marginal conformal coverage mean? Answer: probability over exchangeable calibration/test samples, not a per-x guarantee.

Use the worked example collection and redo failed questions without viewing the answers.
