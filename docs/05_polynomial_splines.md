# 05 — Polynomial regression and splines

[Course index](../README.md) · [Run the notebook](../notebooks/05_polynomial_splines.ipynb)

## Concept
A linear model can represent nonlinear functions through transformed features. High degree may interpolate noise and extrapolate wildly; splines use local basis functions.

## Mathematics
$\hat y=b+\sum_{j=1}^{d}w_jx^j$.

## Worked experiment
The companion notebook generates or loads data with seed 42, constructs a holdout, fits the models, and displays numerical metrics and diagnostic plots. Read the cells in sequence; do not select model settings using test scores.

## Practice
Compare degrees 1, 3, 5, 15 using cross-validation, and inspect predictions outside the training range.

## Interpretation checklist
- What quantity does the model estimate?
- What assumptions are needed for prediction and inference?
- What does a systematic residual pattern suggest?
- Which validation split matches the deployment task?

[Further reading](references.md)
