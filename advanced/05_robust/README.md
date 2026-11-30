# 05 | Robust and quantile regression

[Advanced experiment index](../README.md) · [Start here](../../START_HERE.md)

## Mathematical foundation

Conditional mean, median and quantiles target different functionals. A robust estimator can resist response outliers but is not immune to all leverage contamination. Use pinball loss when evaluating a quantile.

$\rho_\tau(u)=u(\tau-\mathbf 1_{u<0})$

## Experimental sequence

Run these experiments in order. They share a controlled protocol so the effect of changes in sample size, distribution, or model settings is interpretable. A changed random seed is not a statistical replication; repeat configurations across additional seeds for uncertainty estimates.

| Lab | Experiment | Research question |
|---|---|---|
| 05.1 | [Clean Gaussian responses](05_01.ipynb) | Compare median and mean fits when the noise is symmetric. |
| 05.2 | [Vertical outliers](05_02.ipynb) | Compare response-contamination sensitivity on clean test observations. |
| 05.3 | [High leverage contamination](05_03.ipynb) | Inspect whether a robust response loss protects against leverage points. |
| 05.4 | [Heteroskedastic upper quantile](05_04.ipynb) | Check why a linear quantile model may miss a curved spread. |
| 05.5 | [Skewed conditional distribution](05_05.ipynb) | Interpret pinball loss and fraction below predictions. |
| 05.6 | [Heavy-tailed median estimation](05_06.ipynb) | Compare robust losses in the presence of extreme observations. |

## Reporting requirements

Record the configuration, explain the objective and assumptions, interpret the numerical table and figure, identify failure modes, and rerun with a justified one-factor change. Use [the research protocol](../../research/protocol.md) before making claims.
