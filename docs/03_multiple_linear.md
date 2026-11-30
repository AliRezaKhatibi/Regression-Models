# 03 — Multiple and multioutput regression

[Course index](../README.md) · [Run the notebook](../notebooks/03_multiple_linear.ipynb)

## Concept
Multiple regression uses several predictors for one response; multivariate regression can mean several responses. Coefficients are conditional associations. Correlated columns can make individual estimates unstable.

## Mathematics
$\hat y=X\beta+b$; solve $\min_\beta\|y-X\beta\|_2^2$.

## Worked experiment
The companion notebook generates or loads data with seed 42, constructs a holdout, fits the models, and displays numerical metrics and diagnostic plots. Read the cells in sequence; do not select model settings using test scores.

## Practice
Fit two targets with np.column_stack and inspect coefficient shapes; increase collinearity.

## Interpretation checklist
- What quantity does the model estimate?
- What assumptions are needed for prediction and inference?
- What does a systematic residual pattern suggest?
- Which validation split matches the deployment task?

[Further reading](references.md)
