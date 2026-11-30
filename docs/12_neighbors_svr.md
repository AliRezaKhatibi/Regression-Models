# 12 — KNN and support vector regression

[Course index](../README.md) · [Run the notebook](../notebooks/12_neighbors_svr.ipynb)

## Concept
KNN averages nearby targets and is sensitive to scaling and dimensionality. SVR uses an epsilon-insensitive loss and kernel similarity; C, epsilon and gamma control fit.

## Mathematics
$L_\epsilon(e)=\max(0,|e|-\epsilon)$.

## Worked experiment
The companion notebook generates or loads data with seed 42, constructs a holdout, fits the models, and displays numerical metrics and diagnostic plots. Read the cells in sequence; do not select model settings using test scores.

## Practice
Use training CV to tune neighbors, C and gamma. Compare predictions beyond observed inputs.

## Interpretation checklist
- What quantity does the model estimate?
- What assumptions are needed for prediction and inference?
- What does a systematic residual pattern suggest?
- Which validation split matches the deployment task?

[Further reading](references.md)
