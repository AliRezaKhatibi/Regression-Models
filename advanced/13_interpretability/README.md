# 13 | Model interpretation and sensitivity

[Advanced experiment index](../README.md) · [Start here](../../START_HERE.md)

## Mathematical foundation

Permutation importance measures dependence of a fitted model's predictive performance on a feature under a chosen shuffling scheme. Partial dependence is an average model response, not a causal effect.

$PD_j(z)=n^{-1}\sum_i\hat f(z,x_{i,-j})$

## Experimental sequence

The labs share a controlled protocol. They vary mechanisms, sample sizes or settings; repeat across seeds before interpreting differences as stable effects.

| Lab | Experiment | Research question |
|---|---|---|
| 13.1 | [Independent additive features](13_01.ipynb) | Inspect whether permutation importance identifies informative features. |
| 13.2 | [Correlated predictors](13_02.ipynb) | Explain why shuffling a correlated feature creates unrealistic samples. |
| 13.3 | [Perfectly redundant features](13_03.ipynb) | Inspect how redundancy distributes importance. |
| 13.4 | [Interaction without main effects](13_04.ipynb) | Explain why one-dimensional partial dependence can conceal interactions. |
| 13.5 | [Nonmonotonic feature response](13_05.ipynb) | Compare the curved partial dependence with a linear coefficient. |
| 13.6 | [Null signal negative control](13_06.ipynb) | Use a negative control to avoid interpreting noise as scientific importance. |

## Reporting requirements

Record configuration, objective, assumptions, numerical table, figure, failure modes and a one-factor sensitivity analysis. Use [the research protocol](../../research/protocol.md).
