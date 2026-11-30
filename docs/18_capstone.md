# 18 — Capstone: diabetes benchmark

[Course index](../README.md) · [Run the notebook](../notebooks/18_capstone.ipynb)

## Concept
Use a public bundled dataset, a baseline, fixed holdout and identical training folds. Select by CV, refit the winner and evaluate once on holdout. This is an educational dataset, not clinical advice.

## Mathematics
$\mathrm{CV\ MAE}=K^{-1}\sum_k MAE_k$.

## Worked experiment
The companion notebook generates or loads data with seed 42, constructs a holdout, fits the models, and displays numerical metrics and diagnostic plots. Read the cells in sequence; do not select model settings using test scores.

## Practice
Repeat with nested CV; explain uncertainty and why this dataset cannot establish clinical usefulness.

## Interpretation checklist
- What quantity does the model estimate?
- What assumptions are needed for prediction and inference?
- What does a systematic residual pattern suggest?
- Which validation split matches the deployment task?

[Further reading](references.md)
