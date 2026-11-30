# 16 — Neural network regression

[Course index](../README.md) · [Run the notebook](../notebooks/16_neural.ipynb)

## Concept
An MLP composes affine maps and nonlinear activations. Scale features and targets; use validation for architecture selection. Small tabular datasets often favor simpler models.

## Mathematics
$f(x)=W_2\sigma(W_1x+b_1)+b_2$.

## Worked experiment
The companion notebook generates or loads data with seed 42, constructs a holdout, fits the models, and displays numerical metrics and diagnostic plots. Read the cells in sequence; do not select model settings using test scores.

## Practice
Compare hidden sizes and regularization on training validation folds; inspect learning curves.

## Interpretation checklist
- What quantity does the model estimate?
- What assumptions are needed for prediction and inference?
- What does a systematic residual pattern suggest?
- Which validation split matches the deployment task?

[Further reading](references.md)
