# 15 | Research benchmarks and reproducibility

[Advanced experiment index](../README.md) · [Start here](../../START_HERE.md)

## Mathematical foundation

A benchmark must predeclare task, split, metrics, baselines and candidate configurations. Paired differences on held-out cases are more informative than comparing unrelated scores. Bootstrap intervals here condition on fitted models and IID test cases.

$\Delta_i=|y_i-\hat y_{A,i}|-|y_i-\hat y_{B,i}|$

## Experimental sequence

The labs share a controlled protocol. They vary mechanisms, sample sizes or settings; repeat across seeds before interpreting differences as stable effects.

| Lab | Experiment | Research question |
|---|---|---|
| 15.1 | [Bundled real diabetes dataset](15_01.ipynb) | Report held-out results and explicitly limit clinical claims. |
| 15.2 | [Sparse linear synthetic benchmark](15_02.ipynb) | Compare models when the known mechanism is linear. |
| 15.3 | [High-noise linear benchmark](15_03.ipynb) | Inspect whether practical differences remain clear under noise. |
| 15.4 | [Friedman nonlinear benchmark](15_04.ipynb) | Compare linear and nonlinear estimators on a known interaction mechanism. |
| 15.5 | [Small-sample nonlinear benchmark](15_05.ipynb) | Interpret uncertainty when the test sample is small. |
| 15.6 | [Larger nonlinear benchmark](15_06.ipynb) | Contrast sample efficiency; do not claim universal model dominance. |

## Reporting requirements

Record configuration, objective, assumptions, numerical table, figure, failure modes and a one-factor sensitivity analysis. Use [the research protocol](../../research/protocol.md).
