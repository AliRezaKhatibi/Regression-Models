# 07 | Nonlinear bases and smooth models

[Advanced experiment index](../README.md) · [Start here](../../START_HERE.md)

## Mathematical foundation

Polynomial, spline and radial basis models are linear in coefficients but nonlinear in the original feature. Model complexity and boundary behavior matter; validation must match the intended prediction region.

$f(x)=\sum_{j=1}^p\beta_j\phi_j(x)$

## Experimental sequence

The labs share a controlled protocol. They vary mechanisms, sample sizes or settings; repeat across seeds before interpreting differences as stable effects.

| Lab | Experiment | Research question |
|---|---|---|
| 07.1 | [Smooth sinusoid](07_01.ipynb) | Compare approximation error across different bases. |
| 07.2 | [Small-sample overfitting](07_02.ipynb) | Distinguish flexible approximation from estimation variance. |
| 07.3 | [Nondifferentiable kink](07_03.ipynb) | Explain smooth-model bias around a cusp. |
| 07.4 | [Discontinuity](07_04.ipynb) | Inspect how continuous bases approximate a jump. |
| 07.5 | [Localized peak](07_05.ipynb) | Compare local and global basis behavior. |
| 07.6 | [Extrapolation beyond observed domain](07_06.ipynb) | Evaluate a genuine shifted input region; explain extrapolation assumptions. |

## Reporting requirements

Record configuration, objective, assumptions, numerical table, figure, failure modes and a one-factor sensitivity analysis. Use [the research protocol](../../research/protocol.md).
