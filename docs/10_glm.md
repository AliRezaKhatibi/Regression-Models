# 10 — Generalized linear models and count regression

[Course index](../README.md) · [Run the notebook](../notebooks/10_glm.ipynb)

## Concept
GLMs link a conditional mean to a linear predictor. Poisson regression uses a log link and positive mean for counts; exposure and overdispersion require consideration. Gamma models suit strictly positive skewed responses.

## Mathematics
$\log E[Y\mid X]=b+Xw$.

## Worked experiment
The companion notebook generates or loads data with seed 42, constructs a holdout, fits the models, and displays numerical metrics and diagnostic plots. Read the cells in sequence; do not select model settings using test scores.

## Practice
Compare Poisson deviance for positive predictions only; investigate overdispersion and offsets in statsmodels.

## Interpretation checklist
- What quantity does the model estimate?
- What assumptions are needed for prediction and inference?
- What does a systematic residual pattern suggest?
- Which validation split matches the deployment task?

[Further reading](references.md)
