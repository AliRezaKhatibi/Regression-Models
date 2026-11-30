# Missing data and measurement errors

[Dataset atlas](../README.md) · [Full metadata](../manifest.json)

All files are generated, not observations of real people or systems. Exclude metadata columns from model features; respect the fixed split. See the manifest for exact feature and target names.

| ID | CSV | Mechanism | Learning objective | Rows |
|---|---|---|---|---:|
| S101 | [mcar10](S101_mcar10.csv) | 10% independent feature missingness | MCAR | 160 |
| S102 | [mcar40](S102_mcar40.csv) | 40% independent feature missingness | High MCAR | 160 |
| S103 | [mar](S103_mar.csv) | x missing with probability logistic(z) | MAR mechanism | 160 |
| S104 | [mnar](S104_mnar.csv) | x missing with probability logistic(x) | MNAR mechanism | 160 |
| S105 | [block_missing](S105_block_missing.csv) | x and z jointly absent for 20% rows | Block missingness | 160 |
| S106 | [measurement_error](S106_measurement_error.csv) | Observed x=true_x+N(0,1) | Errors in variables | 160 |
| S107 | [biased_measurement](S107_biased_measurement.csv) | Observed x=true_x+1 for sensor B | Systematic sensor bias | 160 |
| S108 | [feature_rounding](S108_feature_rounding.csv) | Observed x rounded to integer | Coarse measurements | 160 |
| S109 | [unknown_category](S109_unknown_category.csv) | Test-only category C | Unseen category | 160 |
| S110 | [missing_category](S110_missing_category.csv) | 20% category values missing | Categorical imputation | 160 |
