# Synthetic Regression Data Atlas — Phase 1

![Atlas](atlas.svg)

**150 actual CSV datasets · 15 families · 25,888 rows · deterministic generation.**

Every CSV is independently generated for a named problem mechanism, not downloaded or copied from real-world data. Some related datasets intentionally vary a distribution, sample size or assumption to support comparative teaching. No private or real personal records are present.

## Start here

1. Pick a family below and read its README.
2. Use [manifest.json](manifest.json) to identify features, targets, metadata, seed, response support and the preassigned split.
3. Train on `train`, select settings on `validation`, evaluate once on `test`.
4. Exclude `row_id`, `split`, and `group_id` from model inputs. Group IDs are for splitting, not predictors. For grouped unseen-site studies, impose an additional site-disjoint split; the default only guarantees group disjointness.
5. For time series, preserve chronology and construct lag features from outcomes available at forecast origin. The raw file intentionally contains no precomputed lagged targets.
6. For shift, contamination and missingness experiments, keep the provided test mechanism intact.

| Family | Dataset IDs | Count |
|---|---|---:|
| [Linear and multivariate](01_linear/README.md) | S001–S010 | 10 |
| [Polynomial and spline-like bases](02_polynomial/README.md) | S011–S020 | 10 |
| [Parametric nonlinear and periodic](03_nonlinear/README.md) | S021–S030 | 10 |
| [Noise and heteroskedasticity](04_noise/README.md) | S031–S040 | 10 |
| [Outliers and robust estimation](05_robust/README.md) | S041–S050 | 10 |
| [High dimensional and collinear](06_dimension/README.md) | S051–S060 | 10 |
| [Count and exposure](07_counts/README.md) | S061–S070 | 10 |
| [Positive and semicontinuous](08_positive/README.md) | S071–S080 | 10 |
| [Conditional quantiles and uncertainty](09_quantiles/README.md) | S081–S090 | 10 |
| [Mixed-type practical tabular](10_tabular/README.md) | S091–S100 | 10 |
| [Missingness and measurement errors](11_missing/README.md) | S101–S110 | 10 |
| [Grouped and hierarchical](12_grouped/README.md) | S111–S120 | 10 |
| [Time series and forecasting](13_time/README.md) | S121–S130 | 10 |
| [Distribution shift](14_shift/README.md) | S131–S140 | 10 |
| [Multioutput and structured targets](15_multioutput/README.md) | S141–S150 | 10 |

## Load one dataset in Python

```python
import json
from pathlib import Path
import pandas as pd
root = Path("data/synthetic")
meta = next(m for m in json.loads((root / "manifest.json").read_text())
            if m["id"] == "S001")
df = pd.read_csv(root / meta["path"])
train = df.loc[df["split"] == "train"]
X = train[meta["feature_columns"]]
y = train[meta["target_columns"][0]]
```

The targets are always explicit. Most datasets have one target named `y`; multioutput examples use `y1`, `y2`, and sometimes `y3`. Empty CSV cells indicate intentional missing feature values. Synthetic domain examples use illustrative units and are not calibrated to real populations. Noise may produce physically implausible values in unconstrained domain examples.

## Inspect and reproduce

From the repository root:

```bash
python scripts/validate_synthetic_atlas.py
python scripts/synthetic_atlas_baseline.py --id S001
python scripts/synthetic_atlas_baseline.py --id S081
python scripts/plot_synthetic_atlas.py
node scripts/generate_synthetic_atlas.cjs /tmp/regression-atlas
```

The generator requires Node.js 18+ (no npm packages). Python scripts use the existing course requirements. The baseline script supports continuous, count and multioutput targets with an illustrative general-purpose linear model; it is not a specialized estimator or a forecasting engine. In particular, temporal datasets need task-specific lag construction.

The gallery generator writes 150 individual data-driven plots and 15 family contact sheets under `.course-output/synthetic-atlas/`. CI archives them as downloadable artifacts. The static atlas graphic above is a navigation diagram, not measured data.

## Research cautions

Fixed splits are suitable for exercises, not definitive scientific conclusions. Multiple independent replications require different seeds and a prespecified experimental protocol. Do not tune on test scores. The synthetic generator stores no hidden oracle features in CSV; mechanisms are provided in the manifest and generator. Grouped, shifted and temporally dependent files are not IID row datasets. Rounding is six decimal places; tiny positive samples are subject to rounding. The data are covered by the repository license, and are intended for research and education.

[Repository start](../../START_HERE.md) · [Advanced laboratories](../../advanced/README.md)

<!-- SYNTHETIC_GALLERY:START -->
## Permanent visual gallery

[Browse all 165 PNGs](../../assets/synthetic-atlas/README.md). Each family page includes its contact sheet and ten individual plots.

- [Linear and multivariate](01_linear/README.md) · [Contact sheet](../../assets/synthetic-atlas/01_linear/contact_sheet.png)
- [Polynomials and nonlinear bases](02_polynomial/README.md) · [Contact sheet](../../assets/synthetic-atlas/02_polynomial/contact_sheet.png)
- [Parametric nonlinear and periodic](03_nonlinear/README.md) · [Contact sheet](../../assets/synthetic-atlas/03_nonlinear/contact_sheet.png)
- [Noise and heteroskedasticity](04_noise/README.md) · [Contact sheet](../../assets/synthetic-atlas/04_noise/contact_sheet.png)
- [Outliers and robust estimation](05_robust/README.md) · [Contact sheet](../../assets/synthetic-atlas/05_robust/contact_sheet.png)
- [High dimensional and collinear](06_dimension/README.md) · [Contact sheet](../../assets/synthetic-atlas/06_dimension/contact_sheet.png)
- [Counts and exposure](07_counts/README.md) · [Contact sheet](../../assets/synthetic-atlas/07_counts/contact_sheet.png)
- [Positive and semicontinuous responses](08_positive/README.md) · [Contact sheet](../../assets/synthetic-atlas/08_positive/contact_sheet.png)
- [Conditional quantiles and uncertainty](09_quantiles/README.md) · [Contact sheet](../../assets/synthetic-atlas/09_quantiles/contact_sheet.png)
- [Mixed-type practical tabular](10_tabular/README.md) · [Contact sheet](../../assets/synthetic-atlas/10_tabular/contact_sheet.png)
- [Missing data and measurement errors](11_missing/README.md) · [Contact sheet](../../assets/synthetic-atlas/11_missing/contact_sheet.png)
- [Grouped and hierarchical regression](12_grouped/README.md) · [Contact sheet](../../assets/synthetic-atlas/12_grouped/contact_sheet.png)
- [Time series and forecasting](13_time/README.md) · [Contact sheet](../../assets/synthetic-atlas/13_time/contact_sheet.png)
- [Distribution shift and extrapolation](14_shift/README.md) · [Contact sheet](../../assets/synthetic-atlas/14_shift/contact_sheet.png)
- [Multioutput and structured targets](15_multioutput/README.md) · [Contact sheet](../../assets/synthetic-atlas/15_multioutput/contact_sheet.png)
<!-- SYNTHETIC_GALLERY:END -->
