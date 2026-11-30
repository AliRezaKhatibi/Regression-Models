# 17 — Time-aware regression

[Course index](../README.md) · [Run the notebook](../notebooks/17_time_series.ipynb)

## Concept
Temporal order matters. Random splitting leaks future information when predicting the future. Lagged features must use information available at forecast origin; multi-step forecasts need special treatment.

## Mathematics
$y_t=b+w_1y_{t-1}+w_2y_{t-2}+\epsilon_t$.

## Worked experiment
The companion notebook generates or loads data with seed 42, constructs a holdout, fits the models, and displays numerical metrics and diagnostic plots. Read the cells in sequence; do not select model settings using test scores.

## Practice
Use TimeSeriesSplit on training only. Compare against the last observed value and evaluate fixed-origin multi-step forecasts.

## Interpretation checklist
- What quantity does the model estimate?
- What assumptions are needed for prediction and inference?
- What does a systematic residual pattern suggest?
- Which validation split matches the deployment task?

[Further reading](references.md)
