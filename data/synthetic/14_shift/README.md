# Distribution shift and extrapolation

[Dataset atlas](../README.md) · [Full metadata](../manifest.json)

All files are generated, not observations of real people or systems. Exclude metadata columns from model features; respect the fixed split. See the manifest for exact feature and target names.

| ID | CSV | Mechanism | Learning objective | Rows |
|---|---|---|---|---:|
| S131 | [range_shift](S131_range_shift.csv) | Training x in [-1,1], test x in [2,4]; y=2*x+noise | Extrapolation | 200 |
| S132 | [mean_shift](S132_mean_shift.csv) | Test x shifted +2; invariant linear relationship | Covariate shift | 200 |
| S133 | [scale_shift](S133_scale_shift.csv) | Test x variance quadruples; same relationship | Scale shift | 200 |
| S134 | [slope_shift](S134_slope_shift.csv) | Test slope changes from 2 to -1 | Concept drift | 200 |
| S135 | [intercept_shift](S135_intercept_shift.csv) | Test intercept increases 5 | Label mechanism drift | 200 |
| S136 | [noise_shift](S136_noise_shift.csv) | Test noise increases from .5 to 3 | Uncertainty shift | 200 |
| S137 | [nonlinear_extrap](S137_nonlinear_extrap.csv) | Training x in [-1,1], test x in [2,4]; y=x²+noise | Nonlinear extrapolation | 200 |
| S138 | [missing_shift](S138_missing_shift.csv) | Test feature missingness increases to 50% | Missingness drift | 200 |
| S139 | [category_shift](S139_category_shift.csv) | Category C appears only in test | Category drift | 200 |
| S140 | [correlation_shift](S140_correlation_shift.csv) | Train z≈x; test z≈-x; target=2*x+z+noise | Correlation shift | 200 |

<!-- SYNTHETIC_GALLERY:START -->
## Dataset plots

![Distribution shift and extrapolation contact sheet](../../../assets/synthetic-atlas/14_shift/contact_sheet.png)

### S131 · range shift

[CSV](S131_range_shift.csv) · [Full PNG](../../../assets/synthetic-atlas/14_shift/S131.png)

![S131 data plot](../../../assets/synthetic-atlas/14_shift/S131.png)

### S132 · mean shift

[CSV](S132_mean_shift.csv) · [Full PNG](../../../assets/synthetic-atlas/14_shift/S132.png)

![S132 data plot](../../../assets/synthetic-atlas/14_shift/S132.png)

### S133 · scale shift

[CSV](S133_scale_shift.csv) · [Full PNG](../../../assets/synthetic-atlas/14_shift/S133.png)

![S133 data plot](../../../assets/synthetic-atlas/14_shift/S133.png)

### S134 · slope shift

[CSV](S134_slope_shift.csv) · [Full PNG](../../../assets/synthetic-atlas/14_shift/S134.png)

![S134 data plot](../../../assets/synthetic-atlas/14_shift/S134.png)

### S135 · intercept shift

[CSV](S135_intercept_shift.csv) · [Full PNG](../../../assets/synthetic-atlas/14_shift/S135.png)

![S135 data plot](../../../assets/synthetic-atlas/14_shift/S135.png)

### S136 · noise shift

[CSV](S136_noise_shift.csv) · [Full PNG](../../../assets/synthetic-atlas/14_shift/S136.png)

![S136 data plot](../../../assets/synthetic-atlas/14_shift/S136.png)

### S137 · nonlinear extrap

[CSV](S137_nonlinear_extrap.csv) · [Full PNG](../../../assets/synthetic-atlas/14_shift/S137.png)

![S137 data plot](../../../assets/synthetic-atlas/14_shift/S137.png)

### S138 · missing shift

[CSV](S138_missing_shift.csv) · [Full PNG](../../../assets/synthetic-atlas/14_shift/S138.png)

![S138 data plot](../../../assets/synthetic-atlas/14_shift/S138.png)

### S139 · category shift

[CSV](S139_category_shift.csv) · [Full PNG](../../../assets/synthetic-atlas/14_shift/S139.png)

![S139 data plot](../../../assets/synthetic-atlas/14_shift/S139.png)

### S140 · correlation shift

[CSV](S140_correlation_shift.csv) · [Full PNG](../../../assets/synthetic-atlas/14_shift/S140.png)

![S140 data plot](../../../assets/synthetic-atlas/14_shift/S140.png)
<!-- SYNTHETIC_GALLERY:END -->
