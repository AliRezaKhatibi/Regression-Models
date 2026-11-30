# 08 — Assumptions and residual diagnostics

[Course index](../README.md) · [Run the notebook](../notebooks/08_diagnostics.ipynb)

## Concept
OLS coefficient inference needs additional assumptions, beyond predictive usefulness. Inspect residuals vs fitted, Q-Q plots, leverage and Cook's distance. Heteroskedasticity can invalidate classical standard errors; HC3 is an alternative under suitable conditions.

## Mathematics
$e_i=y_i-\hat y_i$; leverage is the diagonal of $X(X^TX)^{-1}X^T$ for full-rank design.

## Worked experiment
The companion notebook generates or loads data with seed 42, constructs a holdout, fits the models, and displays numerical metrics and diagnostic plots. Read the cells in sequence; do not select model settings using test scores.

## Practice
Compare classical and HC3 standard errors; look for a fan in the residual plot.

## Interpretation checklist
- What quantity does the model estimate?
- What assumptions are needed for prediction and inference?
- What does a systematic residual pattern suggest?
- Which validation split matches the deployment task?

[Further reading](references.md)
