# 09 — Robust and quantile regression

[Course index](../README.md) · [Run the notebook](../notebooks/09_robust_quantile.ipynb)

## Concept
Squared loss is sensitive to outliers. Huber loss is quadratic near zero and linear in the tails. Quantile regression estimates conditional quantiles using asymmetric absolute loss; separate estimates may cross.

## Mathematics
$\rho_\tau(u)=u(\tau-\mathbf{1}_{u<0})$.

## Worked experiment
The companion notebook generates or loads data with seed 42, constructs a holdout, fits the models, and displays numerical metrics and diagnostic plots. Read the cells in sequence; do not select model settings using test scores.

## Practice
Fit quantiles .1 and .9 and estimate test coverage; explain why this is not a confidence interval for the mean.

## Interpretation checklist
- What quantity does the model estimate?
- What assumptions are needed for prediction and inference?
- What does a systematic residual pattern suggest?
- Which validation split matches the deployment task?

[Further reading](references.md)
