# 03 | Regularization and high dimensions

[Advanced experiment index](../README.md) · [Start here](../../START_HERE.md)

## Mathematical foundation

L1 promotes sparsity while L2 stabilizes estimates; correlated predictors and feature scale affect which coefficients are selected. Choose penalty strength using training-only validation, not the test set.

$\min_w\;\frac{1}{2n}\|y-Xw\|^2+\lambda_1\|w\|_1+\lambda_2\|w\|_2^2$

## Experimental sequence

Run these experiments in order. They share a controlled protocol so the effect of changes in sample size, distribution, or model settings is interpretable. A changed random seed is not a statistical replication; repeat configurations across additional seeds for uncertainty estimates.

| Lab | Experiment | Research question |
|---|---|---|
| 03.1 | [Sparse signals](03_01.ipynb) | Which penalty best recovers sparse signal under this mechanism? |
| 03.2 | [Dense signals](03_02.ipynb) | Compare shrinkage when all coefficients are nonzero. |
| 03.3 | [Strong collinearity](03_03.ipynb) | Separate predictive quality from support recovery. |
| 03.4 | [More features than training observations](03_04.ipynb) | Explain instability and why a regularized fit can help. |
| 03.5 | [Weak signal with high noise](03_05.ipynb) | Compare selected penalty and held-out errors; discuss uncertainty. |
| 03.6 | [Larger sample and sparse signal](03_06.ipynb) | Compare recovery with the smaller-sample experiments. |

## Reporting requirements

Record the configuration, explain the objective and assumptions, interpret the numerical table and figure, identify failure modes, and rerun with a justified one-factor change. Use [the research protocol](../../research/protocol.md) before making claims.
