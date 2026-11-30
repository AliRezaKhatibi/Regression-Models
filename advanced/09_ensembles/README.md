# 09 | Trees, forests and boosting

[Advanced experiment index](../README.md) · [Start here](../../START_HERE.md)

## Mathematical foundation

Trees partition feature space. Bagging averages unstable learners; boosting fits a sequence of weak learners to reduce a loss. More depth or trees does not guarantee better generalization.

$\hat f_{forest}(x)=B^{-1}\sum_b T_b(x)$

## Experimental sequence

The labs share a controlled protocol. They vary mechanisms, sample sizes or settings; repeat across seeds before interpreting differences as stable effects.

| Lab | Experiment | Research question |
|---|---|---|
| 09.1 | [Additive nonlinear signal](09_01.ipynb) | Compare variance reduction and boosting on a smooth additive mechanism. |
| 09.2 | [Strong interactions](09_02.ipynb) | Investigate how trees discover interactions without explicit polynomial features. |
| 09.3 | [Piecewise constant response](09_03.ipynb) | Explain why axis-aligned partitions match this data mechanism. |
| 09.4 | [High noise](09_04.ipynb) | Inspect the train/test gap and the risk of fitting noise. |
| 09.5 | [Shallow trees](09_05.ipynb) | Explain representational limits of depth-one trees for interactions. |
| 09.6 | [Low sample linear target](09_06.ipynb) | Contrast tree variance with a simple linear reference in a follow-up experiment. |

## Reporting requirements

Record configuration, objective, assumptions, numerical table, figure, failure modes and a one-factor sensitivity analysis. Use [the research protocol](../../research/protocol.md).
