# Practical examples

- `python examples/benchmark.py`: bundled diabetes dataset, CV selection and holdout.
- `python examples/tabular_pipeline.py`: synthetic housing-like dataset, missing values, categorical encoding and leakage-safe tuning.
- `python examples/count_model.py`: synthetic Poisson counts and exposure offset.

These synthetic examples do not represent real housing prices or incident rates. [Course index](../README.md)

## Research benchmark CLI

```bash
python scripts/benchmark_research.py --dataset diabetes --seed 42 --folds 5 --output .course-output/diabetes
python scripts/benchmark_research.py --dataset synthetic --seed 42 --folds 5 --output .course-output/synthetic
```

Outputs: config and environment JSON, fold-level scores, summary, out-of-fold predictions, comparison and residual plots. Fixed hyperparameters; no test-set tuning. See [protocol](../research/protocol.md).


## Historical data case studies

Run `python examples/real_data_diagnostics.py` to inspect numerical conditioning on Longley and robust estimation on Stackloss. Both are bundled statsmodels teaching datasets. See [advanced laboratory](../advanced/README.md) for 90 additional executable studies.
