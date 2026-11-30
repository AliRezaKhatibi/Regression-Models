# Reproducible regression research protocol

## Pre-specification

Record the scientific question; prediction target and units; population and observation unit; data version and license; split policy; primary and secondary metrics; candidate models and tuning budgets; seeds; exclusion rules; and practical effect size. Decide before inspecting the final test set.

## Experimental design

- Use common outer folds for all candidates. Tune only within inner folds if tuning is performed.
- Preserve groups or chronology where deployment demands it.
- Include a naive baseline and a simple linear reference.
- Log failures and convergence warnings rather than removing unfavorable runs.
- Report raw fold-level results and the environment. Fold scores are dependent; avoid presenting their standard deviation as an independent-study confidence interval.
- Use paired resampling only when the observation-unit assumptions are defensible. For repeated subjects use cluster resampling; for time series consider block methods.

## Research output structure

```text
experiment/
  config.json
  environment.json
  scores.csv
  summary.csv
  predictions.csv
  figures/
  report.md
```

## Interpretation

An internal benchmark is not external validation. Predictive association is not causality. Synthetic experiments demonstrate behavior under specified mechanisms, not universal superiority. Report practical effect sizes, uncertainty, compute budget and failure modes.

## Replication

Run the benchmark command in [setup](../docs/setup.md). Fixed model hyperparameters are used, not a hyperparameter search. Repeat with alternative seeds, datasets and split mechanisms only as a clearly labeled sensitivity analysis.
