# 04 | Inference and sampling distributions

[Advanced experiment index](../README.md) · [Start here](../../START_HERE.md)

## Mathematical foundation

Classical intervals rely on model and sampling assumptions. HC3 is heteroskedasticity-consistent asymptotically, not a guarantee in every small sample. Repeated independent simulations estimate coverage.

$\hat\beta=(X^TX)^{-1}X^Ty,\quad\operatorname{Var}(\hat\beta\mid X)=\sigma^2(X^TX)^{-1}$

## Experimental sequence

Run these experiments in order. They share a controlled protocol so the effect of changes in sample size, distribution, or model settings is interpretable. A changed random seed is not a statistical replication; repeat configurations across additional seeds for uncertainty estimates.

| Lab | Experiment | Research question |
|---|---|---|
| 04.1 | [Classical normal errors](04_01.ipynb) | Compare empirical coverage to nominal 95% and Monte Carlo standard error. |
| 04.2 | [Heteroskedastic errors](04_02.ipynb) | Compare classical and HC3 intervals without changing point estimates. |
| 04.3 | [Heavy-tailed errors](04_03.ipynb) | Inspect outlier-driven sampling variability. |
| 04.4 | [Skewed errors in small samples](04_04.ipynb) | Explain why asymptotic approximations may be imperfect. |
| 04.5 | [Serially correlated errors](04_05.ipynb) | Explain why neither interval necessarily corrects dependence; investigate HAC separately. |
| 04.6 | [Omitted nonlinear term](04_06.ipynb) | Explain why a symmetric design can preserve a slope despite misspecification; inspect residual shape. |

## Reporting requirements

Record the configuration, explain the objective and assumptions, interpret the numerical table and figure, identify failure modes, and rerun with a justified one-factor change. Use [the research protocol](../../research/protocol.md) before making claims.
