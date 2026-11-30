# Advanced experimental laboratory | 90 notebooks

![Advanced learning roadmap](../assets/academy/advanced_map.svg)

[Start here](../START_HERE.md) · [Research protocol](../research/protocol.md) · [Visual atlas](../assets/academy/advanced/README.md)

Complete the orientation, core course and the appropriate math/application labs before attempting this track. Each family contains six intentionally related experiments: a reference configuration and alternative mechanisms or settings. These are 90 executable experiments, not 90 distinct algorithms. Shared protocols are intentional to support reproducibility and comparison.

## Choose a family
| Family | Focus | Six experiments |
|---|---|---|
| [01 · Numerical linear algebra](01_numerical/README.md) | conditioning, rank, noise, pseudoinverse | [First notebook](01_numerical/01_01.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Regression-Models/blob/main/advanced/01_numerical/01_01.ipynb) |
| [02 · Optimization](02_optimization/README.md) | learning rates, scaling, momentum, divergence | [First notebook](02_optimization/02_01.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Regression-Models/blob/main/advanced/02_optimization/02_01.ipynb) |
| [03 · Regularization](03_regularization/README.md) | sparsity, high dimension, collinearity | [First notebook](03_regularization/03_01.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Regression-Models/blob/main/advanced/03_regularization/03_01.ipynb) |
| [04 · Statistical inference](04_inference/README.md) | coverage, heavy tails, dependence | [First notebook](04_inference/04_01.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Regression-Models/blob/main/advanced/04_inference/04_01.ipynb) |
| [05 · Robust and quantile](05_robust/README.md) | outliers, leverage, asymmetric loss | [First notebook](05_robust/05_01.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Regression-Models/blob/main/advanced/05_robust/05_01.ipynb) |
| [06 · GLMs](06_glm/README.md) | Poisson, overdispersion, Gamma, compound responses | [First notebook](06_glm/06_01.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Regression-Models/blob/main/advanced/06_glm/06_01.ipynb) |
| [07 · Nonlinear bases](07_basis/README.md) | splines, polynomial, RBF, extrapolation | [First notebook](07_basis/07_01.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Regression-Models/blob/main/advanced/07_basis/07_01.ipynb) |
| [08 · Kernels and Gaussian processes](08_kernels/README.md) | length scales, uncertainty, smoothness | [First notebook](08_kernels/08_01.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Regression-Models/blob/main/advanced/08_kernels/08_01.ipynb) |
| [09 · Tree ensembles](09_ensembles/README.md) | interactions, noise, depth, capacity | [First notebook](09_ensembles/09_01.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Regression-Models/blob/main/advanced/09_ensembles/09_01.ipynb) |
| [10 · Neural regression](10_neural/README.md) | capacity, sample size, training curves | [First notebook](10_neural/10_01.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Regression-Models/blob/main/advanced/10_neural/10_01.ipynb) |
| [11 · Conformal uncertainty](11_uncertainty/README.md) | calibration size, coverage, shift | [First notebook](11_uncertainty/11_01.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Regression-Models/blob/main/advanced/11_uncertainty/11_01.ipynb) |
| [12 · Validation design](12_validation/README.md) | group, temporal, duplicate, target leakage | [First notebook](12_validation/12_01.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Regression-Models/blob/main/advanced/12_validation/12_01.ipynb) |
| [13 · Interpretability](13_interpretability/README.md) | permutation, PDP, correlation, controls | [First notebook](13_interpretability/13_01.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Regression-Models/blob/main/advanced/13_interpretability/13_01.ipynb) |
| [14 · Time series](14_time_series/README.md) | trend, seasonality, drift, recursive forecasting | [First notebook](14_time_series/14_01.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Regression-Models/blob/main/advanced/14_time_series/14_01.ipynb) |
| [15 · Research benchmarks](15_benchmarks/README.md) | paired comparisons, synthetic and bundled data | [First notebook](15_benchmarks/15_01.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Regression-Models/blob/main/advanced/15_benchmarks/15_01.ipynb) |

## How to work through a family

1. Read its README and derive the mathematical expression.
2. Predict the baseline result before executing.
3. Execute the six configurations and record results.
4. For a scientific comparison, hold the seed and other factors fixed when changing one variable; repeat across seeds and report variability. The supplied cases are teaching scenarios, not a factorial experiment.
5. Save the figures and write the observed mechanism, limitations, and a follow-up hypothesis.
6. Run an independent dataset or simulation when possible.

## Execute from a terminal

```bash
python scripts/validate_advanced.py --family 01 --execute --save
python scripts/validate_advanced.py --family 12 --execute --save
python scripts/validate_advanced.py --execute --save
```

Results are stored under `.course-output/advanced/`. All labs are standalone Jupyter notebooks; they require no external data download. Use the [setup guide](../docs/setup.md) to install dependencies.

Next: [Capstone and scientific report](../docs/capstone_project.md).
