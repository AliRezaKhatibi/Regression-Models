# 01 | Numerical linear algebra and solvers

[Advanced experiment index](../README.md) · [Start here](../../START_HERE.md)

## Mathematical foundation

SVD gives a minimum-norm least-squares solution. Forming the Gram matrix squares the condition number for full-column-rank systems. A small residual is not proof of accurate coefficients.

$\min_w\|Aw-y\|^2,\quad\kappa(A)=\sigma_{max}/\sigma_{min}$

## Experimental sequence

Run these experiments in order. They share a controlled protocol so the effect of changes in sample size, distribution, or model settings is interpretable. A changed random seed is not a statistical replication; repeat configurations across additional seeds for uncertainty estimates.

| Lab | Experiment | Research question |
|---|---|---|
| 01.1 | [Well-conditioned overdetermined systems](01_01.ipynb) | Recover known coefficients in noiseless data. Explain why residual and coefficient errors differ. |
| 01.2 | [Moderate conditioning](01_02.ipynb) | Compare the Gram-matrix solve to SVD; calculate the squared condition number. |
| 01.3 | [Severe ill-conditioning](01_03.ipynb) | Inspect rounding error without observation noise; compare coefficient error. |
| 01.4 | [Noise amplification](01_04.ipynb) | Contrast residual fit with coefficient recovery under noisy observations. |
| 01.5 | [Underdetermined inverse problem](01_05.ipynb) | Explain why the true coefficients are not uniquely recoverable despite a near-zero residual. |
| 01.6 | [Truncated spectrum as regularization](01_06.ipynb) | Compare coefficient norms and error; vary the truncation cutoff. |

## Reporting requirements

Record the configuration, explain the objective and assumptions, interpret the numerical table and figure, identify failure modes, and rerun with a justified one-factor change. Use [the research protocol](../../research/protocol.md) before making claims.
