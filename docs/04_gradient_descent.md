# 04 — Gradient descent from scratch

[Course index](../README.md) · [Run the notebook](../notebooks/04_gradient_descent.ipynb)

## Concept
For mean squared error, the gradient points uphill; subtract it. Feature scaling changes the curvature and a learning rate that works on one dataset can diverge on another.

## Mathematics
$\nabla_w L=2X^T(Xw+b-y)/n$, $\partial_b L=2\,\mathrm{mean}(Xw+b-y)$.

## Worked experiment
The companion notebook generates or loads data with seed 42, constructs a holdout, fits the models, and displays numerical metrics and diagnostic plots. Read the cells in sequence; do not select model settings using test scores.

## Practice
Implement the full batch update below and plot its loss for several learning rates.

## Interpretation checklist
- What quantity does the model estimate?
- What assumptions are needed for prediction and inference?
- What does a systematic residual pattern suggest?
- Which validation split matches the deployment task?

[Further reading](references.md)
