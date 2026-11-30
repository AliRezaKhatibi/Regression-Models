# 13 — Trees, random forests and boosting

[Course index](../README.md) · [Run the notebook](../notebooks/13_trees_ensembles.ipynb)

## Concept
Trees partition feature space into regions with piecewise constant predictions. Bagging reduces variance through averaging; boosting sequentially corrects prediction errors. Depth and learning rate control complexity.

## Mathematics
For a leaf, $\hat y=\mathrm{mean}(y_{leaf})$ under squared loss.

## Worked experiment
The companion notebook generates or loads data with seed 42, constructs a holdout, fits the models, and displays numerical metrics and diagnostic plots. Read the cells in sequence; do not select model settings using test scores.

## Practice
Plot train and CV error versus tree depth; contrast bagging and boosting.

## Interpretation checklist
- What quantity does the model estimate?
- What assumptions are needed for prediction and inference?
- What does a systematic residual pattern suggest?
- Which validation split matches the deployment task?

[Further reading](references.md)
