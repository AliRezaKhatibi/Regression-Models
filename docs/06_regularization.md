# 06 — Ridge, Lasso and Elastic Net

[Course index](../README.md) · [Run the notebook](../notebooks/06_regularization.ipynb)

## Concept
Ridge shrinks coefficients continuously; Lasso can make coefficients exactly zero; Elastic Net combines penalties. Standardize predictors inside the training pipeline. Penalty conventions differ between libraries.

## Mathematics
Ridge: $\|y-Xw\|^2+\alpha\|w\|_2^2$. Lasso: $\|y-Xw\|^2/(2n)+\alpha\|w\|_1$.

## Worked experiment
The companion notebook generates or loads data with seed 42, constructs a holdout, fits the models, and displays numerical metrics and diagnostic plots. Read the cells in sequence; do not select model settings using test scores.

## Practice
Sweep alpha using CV only on training data; count nonzero coefficients.

## Interpretation checklist
- What quantity does the model estimate?
- What assumptions are needed for prediction and inference?
- What does a systematic residual pattern suggest?
- Which validation split matches the deployment task?

[Further reading](references.md)
