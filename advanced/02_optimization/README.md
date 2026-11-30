# 02 | Optimization and convergence

[Advanced experiment index](../README.md) · [Start here](../../START_HERE.md)

## Mathematical foundation

For a quadratic with positive eigenvalues, gradient descent converges when the fixed step lies strictly between zero and twice the reciprocal of the largest eigenvalue. Momentum can accelerate or destabilize; comparisons must use a common budget.

$g=2A^T(Aw-y)/n,\quad H=2A^TA/n$

## Experimental sequence

Run these experiments in order. They share a controlled protocol so the effect of changes in sample size, distribution, or model settings is interpretable. A changed random seed is not a statistical replication; repeat configurations across additional seeds for uncertainty estimates.

| Lab | Experiment | Research question |
|---|---|---|
| 02.1 | [Conservative gradient descent](02_01.ipynb) | Explain why a small step converges slowly. |
| 02.2 | [Near-optimal fixed learning rate](02_02.ipynb) | Compare convergence with the conservative configuration. |
| 02.3 | [Oscillation near the stability boundary](02_03.ipynb) | Connect oscillation to the Hessian's largest eigenvalue. |
| 02.4 | [Divergence beyond the stability boundary](02_04.ipynb) | Identify the growing loss; do not discard the failed run. |
| 02.5 | [Ill-scaled predictors](02_05.ipynb) | Explain why the low-curvature directions converge slowly. |
| 02.6 | [Momentum on anisotropic data](02_06.ipynb) | Compare momentum and plain GD for equal iteration budgets. |

## Reporting requirements

Record the configuration, explain the objective and assumptions, interpret the numerical table and figure, identify failure modes, and rerun with a justified one-factor change. Use [the research protocol](../../research/protocol.md) before making claims.
