# 01 — Regression foundations

[Course index](../README.md) · [Run the notebook](../notebooks/01_foundations.ipynb)

## Concept
A regression model estimates a numerical response from predictors. Distinguish prediction from causal inference; an association is not an intervention. The conditional mean minimizes expected squared loss. Compare against a constant baseline.

## Mathematics
$\hat y=\bar y_{train}$ minimizes training squared error among constant predictions.

## Worked experiment
The companion notebook generates or loads data with seed 42, constructs a holdout, fits the models, and displays numerical metrics and diagnostic plots. Read the cells in sequence; do not select model settings using test scores.

## Practice
Change noise from 2 to 8 and compare test MAE. Why does the constant baseline matter?

## Interpretation checklist
- What quantity does the model estimate?
- What assumptions are needed for prediction and inference?
- What does a systematic residual pattern suggest?
- Which validation split matches the deployment task?

[Further reading](references.md)
