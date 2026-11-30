# 08 | Kernel methods and Gaussian processes

[Advanced experiment index](../README.md) · [Start here](../../START_HERE.md)

## Mathematical foundation

Kernel ridge combines regularization with a similarity kernel. Gaussian-process intervals are model-based; empirical coverage depends on the kernel, noise specification and data-generating process.

$K_{ij}=k(x_i,x_j),\quad \hat f(x)=k_x^T(K+\lambda I)^{-1}y$

## Experimental sequence

The labs share a controlled protocol. They vary mechanisms, sample sizes or settings; repeat across seeds before interpreting differences as stable effects.

| Lab | Experiment | Research question |
|---|---|---|
| 08.1 | [Smooth kernel baseline](08_01.ipynb) | Compare kernel ridge and GP posterior mean with matched assumptions. |
| 08.2 | [Very short length scale](08_02.ipynb) | Explain weak interpolation and uncertainty between points. |
| 08.3 | [Very long length scale](08_03.ipynb) | Inspect oversmoothing and model misspecification. |
| 08.4 | [High observation noise](08_04.ipynb) | Compare noisy observation coverage and function estimation. |
| 08.5 | [Sparse training locations](08_05.ipynb) | Inspect uncertainty in gaps and outside the training range. |
| 08.6 | [Nonsmooth target](08_06.ipynb) | Compare smooth RBF with Matérn near a nondifferentiable point. |

## Reporting requirements

Record configuration, objective, assumptions, numerical table, figure, failure modes and a one-factor sensitivity analysis. Use [the research protocol](../../research/protocol.md).
