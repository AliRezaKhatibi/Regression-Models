# 11 | Prediction uncertainty and calibration

[Advanced experiment index](../README.md) · [Start here](../../START_HERE.md)

## Mathematical foundation

Split conformal intervals use calibration scores independent of training. Exchangeability supports marginal coverage, not conditional coverage at every x. Under shift, coverage can fail.

$q=s_{(\lceil(n+1)(1-\alpha)\rceil)},\quad C(x)=[\hat f(x)-q,\hat f(x)+q]$

## Experimental sequence

The labs share a controlled protocol. They vary mechanisms, sample sizes or settings; repeat across seeds before interpreting differences as stable effects.

| Lab | Experiment | Research question |
|---|---|---|
| 11.1 | [Exchangeable baseline](11_01.ipynb) | Compare coverage to the nominal 90% with a finite test sample. |
| 11.2 | [Small calibration set](11_02.ipynb) | Inspect order-statistic discreteness and interval width. |
| 11.3 | [Insufficient calibration for high confidence](11_03.ipynb) | Explain why a finite interval cannot be guaranteed by this rank rule. |
| 11.4 | [Heteroskedastic data](11_04.ipynb) | Contrast marginal and input-dependent coverage. |
| 11.5 | [Covariate shift](11_05.ipynb) | Demonstrate why exchangeability matters. |
| 11.6 | [Noise distribution shift](11_06.ipynb) | Inspect failure when test noise differs from calibration. |

## Reporting requirements

Record configuration, objective, assumptions, numerical table, figure, failure modes and a one-factor sensitivity analysis. Use [the research protocol](../../research/protocol.md).
