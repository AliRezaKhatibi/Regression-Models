<div align="center">

<img src="assets/banner.svg" alt="Regression Models: a visual course" width="100%">

# Regression Models
**A visual, mathematical and practical course from fundamentals to advanced predictive modeling**

![Python](https://img.shields.io/badge/Python-3.11%2B-087f6d) ![Jupyter](https://img.shields.io/badge/Jupyter-135%20course%20notebooks-bb9149) ![Learning](https://img.shields.io/badge/Level-Beginner%20to%20advanced-164c43)

[Curriculum](#curriculum) · [Quick start](#quick-start) · [Visual atlas](#visual-atlas) · [References](docs/references.md) · [Original notebooks](#original-notebooks)

</div>

## Start here — choose your path

<img src="assets/academy/roadmap.svg" alt="Five-step learning roadmap" width="100%">

**New to regression? Begin with [START HERE](START_HERE.md), then [00 Orientation](notebooks/00_orientation.ipynb).**

| Order | Track | Notebooks | Outcome |
|---|---|---:|---|
| 0 | [Orientation](notebooks/00_orientation.ipynb) | 1 | Run your first model |
| 1 | [Mathematical foundations](math/README.md) | 8 | Derive and understand the objectives |
| 2 | [Core curriculum](#curriculum) | 18 | Fit and evaluate standard models |
| 3 | [Applied laboratory](applied/README.md) | 10 | Build reliable pipelines and uncertainty estimates |
| 4 | [Research laboratory](research/README.md) | 8 | Design reproducible experiments |
| 5 | [Advanced experimental laboratory](advanced/README.md) | 90 | Explore controlled mechanisms and research stress tests |
| 6 | [Capstone](docs/capstone_project.md) | Project | Produce a defensible report |

[Setup / troubleshooting](docs/setup.md) · [Assessment rubric](docs/assessment.md) · [Research protocol](research/protocol.md) · [New visual atlas](assets/academy/README.md)

Every track has an ordered index with notebook and Colab links. Work from theory to example to experiment to self-check.

## Advanced experimental laboratory

<img src="assets/academy/advanced_map.svg" alt="15 families of advanced experiments" width="100%">

**[Explore 90 advanced notebooks](advanced/README.md)** across 15 families. Each family contains six controlled scenarios, runnable calculations, numerical tables, visualizations, and interpretation questions. They complement the 45 core academy notebooks; they do not replace the beginner sequence.

| Numerical conditioning | Validation and shift |
|---|---|
| ![Conditioning](assets/academy/advanced/conditioning.svg) | ![Shift](assets/academy/advanced/shift.svg) |
| ![Optimization](assets/academy/advanced/optimization.svg) | ![Conformal calibration](assets/academy/advanced/conformal.svg) |

[Advanced visual atlas](assets/academy/advanced/README.md) · [Research checklist](research/CHECKLIST.md)

## Synthetic Data Atlas

<img src="data/synthetic/atlas.svg" alt="150 synthetic datasets across 15 regression problem families" width="100%">

**[Browse 150 ready-to-use CSV datasets](data/synthetic/README.md)** — 25,888 observations with documented mechanisms, deterministic seeds, feature and target schemas, fixed splits, and intentionally difficult research scenarios. [Manifest](data/synthetic/manifest.json) · [Generator](scripts/generate_synthetic_atlas.cjs) · [Baseline runner](scripts/synthetic_atlas_baseline.py)

## What you will learn
Start with a constant baseline and ordinary least squares, then progress through optimization, regularization, diagnostics, GLMs, nonlinear and ensemble models, uncertainty, and time-aware evaluation. Logistic regression is included as a classification companion. This is a structured learning collection, not a claim that every statistical regression method is covered.

## Visual atlas
| Ordinary least squares | Polynomial behavior |
|---|---|
| ![OLS](assets/ols.svg) | ![Polynomial](assets/polynomial.svg) |
| Residuals are vertical gaps. | Different function families represent different patterns. |
| ![Residuals](assets/residuals.svg) | ![Sigmoid](assets/sigmoid.svg) |
| A residual plot reveals systematic errors. | A logistic probability curve is not a continuous-target regressor. |

<p align="center"><img src="assets/gradient_descent.gif" width="320" alt="Gradient descent moving toward a least-squares optimum"></p>

The SVGs and GIF are original, deterministic educational illustrations. Notebook plots and metrics are computed by executable Python cells.

## More visual explanations

| Regularization | Uncertainty |
|---|---|
| ![Shrinkage](assets/regularization.svg) | ![Uncertainty](assets/uncertainty.svg) |
| ![Validation](assets/validation.svg) | ![Diagnostics](assets/diagnostics.svg) |
| ![Tree splits](assets/trees.svg) | ![Loss functions](assets/losses.svg) |

[Full visual atlas](assets/README.md) · [18 worked examples and answers](docs/worked_examples.md) · [Data provenance](data/README.md) · [Three practical scripts](examples/README.md)

## Quick start

```bash
git clone https://github.com/AliRezaKhatibi/Regression-Models.git
cd Regression-Models
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements-course.txt
jupyter lab
```

Open lesson 01 or choose a topic below. No external dataset download is required for the new lessons. For Colab, open a notebook from the repository via File > Open notebook > GitHub.

## Curriculum
| # | Theory & practice | Run |
|---|---|---|
| 01 | [Regression foundations](docs/01_foundations.md) | [Notebook](notebooks/01_foundations.ipynb) |
| 02 | [Simple linear regression and OLS](docs/02_ordinary_least_squares.md) | [Notebook](notebooks/02_ordinary_least_squares.ipynb) |
| 03 | [Multiple and multioutput regression](docs/03_multiple_linear.md) | [Notebook](notebooks/03_multiple_linear.ipynb) |
| 04 | [Gradient descent from scratch](docs/04_gradient_descent.md) | [Notebook](notebooks/04_gradient_descent.ipynb) |
| 05 | [Polynomial regression and splines](docs/05_polynomial_splines.md) | [Notebook](notebooks/05_polynomial_splines.ipynb) |
| 06 | [Ridge, Lasso and Elastic Net](docs/06_regularization.md) | [Notebook](notebooks/06_regularization.ipynb) |
| 07 | [Metrics, validation and leakage](docs/07_evaluation.md) | [Notebook](notebooks/07_evaluation.ipynb) |
| 08 | [Assumptions and residual diagnostics](docs/08_diagnostics.md) | [Notebook](notebooks/08_diagnostics.ipynb) |
| 09 | [Robust and quantile regression](docs/09_robust_quantile.md) | [Notebook](notebooks/09_robust_quantile.ipynb) |
| 10 | [Generalized linear models and count regression](docs/10_glm.md) | [Notebook](notebooks/10_glm.ipynb) |
| 11 | [Logistic regression (classification companion)](docs/11_logistic.md) | [Notebook](notebooks/11_logistic.ipynb) |
| 12 | [KNN and support vector regression](docs/12_neighbors_svr.md) | [Notebook](notebooks/12_neighbors_svr.ipynb) |
| 13 | [Trees, random forests and boosting](docs/13_trees_ensembles.md) | [Notebook](notebooks/13_trees_ensembles.ipynb) |
| 14 | [Bayesian regression and Gaussian processes](docs/14_bayesian_gp.md) | [Notebook](notebooks/14_bayesian_gp.ipynb) |
| 15 | [Nonlinear parametric regression](docs/15_nonlinear.md) | [Notebook](notebooks/15_nonlinear.ipynb) |
| 16 | [Neural network regression](docs/16_neural.md) | [Notebook](notebooks/16_neural.ipynb) |
| 17 | [Time-aware regression](docs/17_time_series.md) | [Notebook](notebooks/17_time_series.ipynb) |
| 18 | [Capstone: diabetes benchmark](docs/18_capstone.md) | [Notebook](notebooks/18_capstone.ipynb) |

## Mathematical implementation
[NumPy estimators](src/regression_models/core.py) implement OLS (SVD-backed least squares), gradient descent, Ridge, Lasso coordinate descent and binary logistic regression. [Tests](tests/test_core.py) check basic mathematical invariants. [Example](examples/README.md) runs a simple benchmark.

## Evaluation principles
Split first; learn preprocessing from training data only; tune with cross-validation; report held-out metrics once. MAE and RMSE measure prediction error; R² can be negative. Prediction intervals and coefficient confidence intervals answer different questions. For temporal tasks preserve chronological order.

## Original notebooks
All original material is retained:
- [Linear Regression](Linear%20Regression/) and [original overview](Linear_Regression.ipynb)
- [Multivariate Regression](Multivariate%20Regression/)
- [Polynomial Regression](Polynomial_Regression/)
- [Ridge Regression](Ridge%20Regression/)
- [Original loss notebook](L%28x%29.ipynb)

## Repository map
- `math/`, `applied/`, `research/`: ordered advanced tracks
- `advanced/`: 15 families, 90 executable stress-test notebooks
- `START_HERE.md`: learning path and schedules
- `notebooks/`: orientation and numbered core course
- `docs/`: chapter reading guides and bibliography
- `assets/`: original visual atlas
- `src/`: NumPy implementations
- `tests/`: reproducibility and algorithm tests
- `examples/`: runnable case study
- `scripts/`: notebook validation and additional visual generation

## References and contributions
See [reading list](docs/references.md), [contribution guide](CONTRIBUTING.md), and the repository [license](LICENSE). The learning material is independently written; book text and figures are not reproduced.

**Maintainer:** AliReza Khatibi

<!-- SYNTHETIC_GALLERY:START -->
## Synthetic data visual gallery

[All 165 permanent PNG images](assets/synthetic-atlas/README.md) · [CSV catalog](data/synthetic/README.md)

![Linear regression data examples](assets/synthetic-atlas/01_linear/contact_sheet.png)
<!-- SYNTHETIC_GALLERY:END -->
