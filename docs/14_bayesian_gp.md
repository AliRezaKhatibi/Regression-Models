# 14 — Bayesian regression and Gaussian processes

[Course index](../README.md) · [Run the notebook](../notebooks/14_bayesian_gp.ipynb)

## Concept
A Gaussian prior plus Gaussian observation noise yields a Gaussian posterior for linear coefficients. Gaussian processes model functions via kernels; uncertainty depends on modeling assumptions and need not be calibrated.

## Mathematics
$p(w\mid X,y)\propto p(y\mid X,w)p(w)$.

## Worked experiment
The companion notebook generates or loads data with seed 42, constructs a holdout, fits the models, and displays numerical metrics and diagnostic plots. Read the cells in sequence; do not select model settings using test scores.

## Practice
Call predict(return_std=True) and plot mean ± 1.96 standard deviations. Distinguish observation from latent uncertainty.

## Interpretation checklist
- What quantity does the model estimate?
- What assumptions are needed for prediction and inference?
- What does a systematic residual pattern suggest?
- Which validation split matches the deployment task?

[Further reading](references.md)
