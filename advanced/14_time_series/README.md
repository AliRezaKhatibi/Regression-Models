# 14 | Forecasting, temporal regression and drift

[Advanced experiment index](../README.md) · [Start here](../../START_HERE.md)

## Mathematical foundation

Forecast features must be available at the stated origin. A rolling one-step forecast can use newly observed outcomes; a fixed-origin multi-step forecast cannot use future realized targets.

$y_t=f(y_{t-1},\ldots,y_{t-p},x_t)+\epsilon_t$

## Experimental sequence

The labs share a controlled protocol. They vary mechanisms, sample sizes or settings; repeat across seeds before interpreting differences as stable effects.

| Lab | Experiment | Research question |
|---|---|---|
| 14.1 | [Deterministic trend](14_01.ipynb) | Compare extrapolation by Ridge and forest. |
| 14.2 | [Seasonal signal](14_02.ipynb) | Use known calendar features and compare persistence. |
| 14.3 | [Autoregressive mechanism](14_03.ipynb) | Compare rolling one-step and fixed-origin recursion. |
| 14.4 | [Trend plus seasonality](14_04.ipynb) | Explain which features are known at the forecast origin. |
| 14.5 | [Structural break](14_05.ipynb) | Inspect errors after a change in the target mechanism. |
| 14.6 | [Short series with long lag](14_06.ipynb) | Discuss data loss, overparameterization and validation design. |

## Reporting requirements

Record configuration, objective, assumptions, numerical table, figure, failure modes and a one-factor sensitivity analysis. Use [the research protocol](../../research/protocol.md).
