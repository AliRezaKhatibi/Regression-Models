# Data provenance

New notebooks generate deterministic synthetic data or use the [bundled diabetes dataset](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_diabetes.html). No third-party dataset is copied into the new course. Record provenance, license, missingness, group/time splits and leakage before adding data. Never commit private records.


Historical examples also use bundled [Longley](https://www.statsmodels.org/stable/datasets/generated/longley.html) and [Stackloss](https://www.statsmodels.org/stable/datasets/generated/stackloss.html) data, with explicit limitations. The advanced benchmark includes scikit-learn Friedman synthetic regression and generated sparse linear data.


## Phase 1 synthetic atlas

[Browse 150 actual CSV datasets](synthetic/README.md) across 15 problem families. Every dataset has a documented generation mechanism, seed, explicit target/feature schema and fixed split. See [manifest](synthetic/manifest.json) for complete metadata.
