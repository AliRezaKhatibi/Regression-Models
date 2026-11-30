# 12 | Validation and experimental design

[Advanced experiment index](../README.md) · [Start here](../../START_HERE.md)

## Mathematical foundation

Choose splits based on the independent unit and prediction time. Preprocessing and tuning must be fit inside training folds. This experiment contrasts valid and invalid protocols; invalid results are explicitly demonstrations.

$\widehat R=\frac{1}{K}\sum_k L(y_k,\hat f_{-k})$

## Experimental sequence

The labs share a controlled protocol. They vary mechanisms, sample sizes or settings; repeat across seeds before interpreting differences as stable effects.

| Lab | Experiment | Research question |
|---|---|---|
| 12.1 | [IID reference](12_01.ipynb) | Verify that random row splitting is appropriate under the stated IID mechanism. |
| 12.2 | [Repeated-subject leakage](12_02.ipynb) | Compare unseen-group generalization with row-level results. |
| 12.3 | [Chronological deployment](12_03.ipynb) | Explain why shuffled evaluation is misleading for future prediction. |
| 12.4 | [Post-outcome target leakage](12_04.ipynb) | Identify a predictor unavailable at deployment time; remove it. |
| 12.5 | [Nested tuning](12_05.ipynb) | Separate inner model selection from outer assessment; compare the printed inner score. |
| 12.6 | [Duplicate-observation leakage](12_06.ipynb) | Group duplicate records before splitting; inspect optimistic row-level scores. |

## Reporting requirements

Record configuration, objective, assumptions, numerical table, figure, failure modes and a one-factor sensitivity analysis. Use [the research protocol](../../research/protocol.md).
