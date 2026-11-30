# 11 — Logistic regression (classification companion)

[Course index](../README.md) · [Run the notebook](../notebooks/11_logistic.ipynb)

## Concept
Despite its name, logistic regression predicts class probabilities, not continuous targets. The sigmoid maps log odds to probability. A decision threshold is separate from fitting probabilities.

## Mathematics
$p=1/(1+e^{-z})$; binary log loss is $-[y\log p+(1-y)\log(1-p)]$.

## Worked experiment
The companion notebook generates or loads data with seed 42, constructs a holdout, fits the models, and displays numerical metrics and diagnostic plots. Read the cells in sequence; do not select model settings using test scores.

## Practice
Compare thresholds .3, .5, .7 using precision and recall; choose thresholds on validation data.

## Interpretation checklist
- What quantity does the model estimate?
- What assumptions are needed for prediction and inference?
- What does a systematic residual pattern suggest?
- Which validation split matches the deployment task?

[Further reading](references.md)
