# 06 | Count and positive-response models

[Advanced experiment index](../README.md) · [Start here](../../START_HERE.md)

## Mathematical foundation

A generalized linear model links a conditional mean to predictors; the likelihood or deviance should reflect response support. Negative OLS count predictions are not valid count means. A misspecified variance can affect inference.

$g(\mu)=x^T\beta,\quad V(\mu)\propto\mu^p$

## Experimental sequence

Run these experiments in order. They share a controlled protocol so the effect of changes in sample size, distribution, or model settings is interpretable. A changed random seed is not a statistical replication; repeat configurations across additional seeds for uncertainty estimates.

| Lab | Experiment | Research question |
|---|---|---|
| 06.1 | [Poisson counts](06_01.ipynb) | Compare count support and deviance. |
| 06.2 | [Moderately overdispersed counts](06_02.ipynb) | Explain why overdispersion can affect standard errors. |
| 06.3 | [Strongly overdispersed counts](06_03.ipynb) | Inspect extreme counts; propose a negative-binomial extension. |
| 06.4 | [Gamma positive response](06_04.ipynb) | Contrast log-linked positive models with OLS. |
| 06.5 | [Highly skewed positive response](06_05.ipynb) | Compare error sensitivity when the target is strongly skewed. |
| 06.6 | [Zero plus positive compound response](06_06.ipynb) | Explain why a Tweedie-type model is relevant without claiming exact distribution matching. |

## Reporting requirements

Record the configuration, explain the objective and assumptions, interpret the numerical table and figure, identify failure modes, and rerun with a justified one-factor change. Use [the research protocol](../../research/protocol.md) before making claims.
