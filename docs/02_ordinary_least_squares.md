# 02 — Simple linear regression and OLS

[Course index](../README.md) · [Run the notebook](../notebooks/02_ordinary_least_squares.ipynb)

## Concept
OLS minimizes squared vertical residuals. Setting the derivative to zero yields the centered covariance divided by centered variance; the intercept passes through the sample means. Prefer QR/SVD least squares to explicit matrix inversion.

## Mathematics
$b_1=\sum_i(x_i-\bar x)(y_i-\bar y)/\sum_i(x_i-\bar x)^2$, $b_0=\bar y-b_1\bar x$.

## Worked experiment
The companion notebook generates or loads data with seed 42, constructs a holdout, fits the models, and displays numerical metrics and diagnostic plots. Read the cells in sequence; do not select model settings using test scores.

## Practice
Compute slope by hand on three points. Compare with np.linalg.lstsq and explain a negative residual.

## Interpretation checklist
- What quantity does the model estimate?
- What assumptions are needed for prediction and inference?
- What does a systematic residual pattern suggest?
- Which validation split matches the deployment task?

[Further reading](references.md)
