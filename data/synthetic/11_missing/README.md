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

<!-- SYNTHETIC_GALLERY:START -->
## Dataset plots

![Missing data and measurement errors contact sheet](../../../assets/synthetic-atlas/11_missing/contact_sheet.png)

### S101 · mcar10

[CSV](S101_mcar10.csv) · [Full PNG](../../../assets/synthetic-atlas/11_missing/S101.png)

![S101 data plot](../../../assets/synthetic-atlas/11_missing/S101.png)

### S102 · mcar40

[CSV](S102_mcar40.csv) · [Full PNG](../../../assets/synthetic-atlas/11_missing/S102.png)

![S102 data plot](../../../assets/synthetic-atlas/11_missing/S102.png)

### S103 · mar

[CSV](S103_mar.csv) · [Full PNG](../../../assets/synthetic-atlas/11_missing/S103.png)

![S103 data plot](../../../assets/synthetic-atlas/11_missing/S103.png)

### S104 · mnar

[CSV](S104_mnar.csv) · [Full PNG](../../../assets/synthetic-atlas/11_missing/S104.png)

![S104 data plot](../../../assets/synthetic-atlas/11_missing/S104.png)

### S105 · block missing

[CSV](S105_block_missing.csv) · [Full PNG](../../../assets/synthetic-atlas/11_missing/S105.png)

![S105 data plot](../../../assets/synthetic-atlas/11_missing/S105.png)

### S106 · measurement error

[CSV](S106_measurement_error.csv) · [Full PNG](../../../assets/synthetic-atlas/11_missing/S106.png)

![S106 data plot](../../../assets/synthetic-atlas/11_missing/S106.png)

### S107 · biased measurement

[CSV](S107_biased_measurement.csv) · [Full PNG](../../../assets/synthetic-atlas/11_missing/S107.png)

![S107 data plot](../../../assets/synthetic-atlas/11_missing/S107.png)

### S108 · feature rounding

[CSV](S108_feature_rounding.csv) · [Full PNG](../../../assets/synthetic-atlas/11_missing/S108.png)

![S108 data plot](../../../assets/synthetic-atlas/11_missing/S108.png)

### S109 · unknown category

[CSV](S109_unknown_category.csv) · [Full PNG](../../../assets/synthetic-atlas/11_missing/S109.png)

![S109 data plot](../../../assets/synthetic-atlas/11_missing/S109.png)

### S110 · missing category

[CSV](S110_missing_category.csv) · [Full PNG](../../../assets/synthetic-atlas/11_missing/S110.png)

![S110 data plot](../../../assets/synthetic-atlas/11_missing/S110.png)
<!-- SYNTHETIC_GALLERY:END -->
