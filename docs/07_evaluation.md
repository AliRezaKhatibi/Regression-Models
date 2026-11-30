# 07 — Metrics, validation and leakage

[Course index](../README.md) · [Run the notebook](../notebooks/07_evaluation.ipynb)

## Concept
MAE has the target's units; RMSE penalizes large errors; R² compares squared error against a mean baseline and may be negative. Reserve test data for final evaluation. Fit transforms only on training folds.

## Mathematics
$MAE=n^{-1}\sum|e_i|$, $RMSE=\sqrt{n^{-1}\sum e_i^2}$, $R^2=1-SSE/SST$.

## Worked experiment
The companion notebook generates or loads data with seed 42, constructs a holdout, fits the models, and displays numerical metrics and diagnostic plots. Read the cells in sequence; do not select model settings using test scores.

## Practice
Use cross_val_score with neg_mean_absolute_error on training only; explain the sign convention and why repeated test tuning is leakage.

## Interpretation checklist
- What quantity does the model estimate?
- What assumptions are needed for prediction and inference?
- What does a systematic residual pattern suggest?
- Which validation split matches the deployment task?

[Further reading](references.md)
