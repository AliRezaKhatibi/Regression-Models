# 15 — Nonlinear parametric regression

[Course index](../README.md) · [Run the notebook](../notebooks/15_nonlinear.ipynb)

## Concept
Nonlinear parameters require iterative fitting; initialization and identifiability matter. A linear-in-parameters polynomial is not nonlinear parametric regression in this sense.

## Mathematics
$y=a\exp(-bx)+c+\epsilon$.

## Worked experiment
The companion notebook generates or loads data with seed 42, constructs a holdout, fits the models, and displays numerical metrics and diagnostic plots. Read the cells in sequence; do not select model settings using test scores.

## Practice
Change initial values and compare parameter estimates; bootstrap training samples for uncertainty.

## Interpretation checklist
- What quantity does the model estimate?
- What assumptions are needed for prediction and inference?
- What does a systematic residual pattern suggest?
- Which validation split matches the deployment task?

[Further reading](references.md)
