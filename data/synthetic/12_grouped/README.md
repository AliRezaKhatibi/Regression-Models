# Grouped and hierarchical regression

[Dataset atlas](../README.md) · [Full metadata](../manifest.json)

All files are generated, not observations of real people or systems. Exclude metadata columns from model features; respect the fixed split. See the manifest for exact feature and target names.

| ID | CSV | Mechanism | Learning objective | Rows |
|---|---|---|---|---:|
| S111 | [random_intercept](S111_random_intercept.csv) | y=1+2*x+u_group+noise | Random intercept | 240 |
| S112 | [random_slope](S112_random_slope.csv) | y=1+(2+u_group)*x+noise | Random slope | 240 |
| S113 | [both](S113_both.csv) | y=1+u_group+(2+v_group)*x+noise | Mixed effects | 240 |
| S114 | [unequal_groups](S114_unequal_groups.csv) | Random intercept; unequal group sizes | Cluster imbalance | 240 |
| S115 | [group_confounding](S115_group_confounding.csv) | x shifted by group effect; y=2*x+u_group+noise | Group confounding | 240 |
| S116 | [within_between](S116_within_between.csv) | y=2*(x-group_mean)+4*group_mean+noise | Within/between effects | 240 |
| S117 | [nested_sites](S117_nested_sites.csv) | y=2*x+site effect+group effect+noise | Nested hierarchy | 240 |
| S118 | [group_hetero](S118_group_hetero.csv) | y=2*x+group effect+group-dependent noise | Group variance | 240 |
| S119 | [fingerprints](S119_fingerprints.csv) | y=group effect+noise; features identify group | Group leakage stress | 240 |
| S120 | [repeated_measure](S120_repeated_measure.csv) | y=1+0.5*time+group effect+noise | Repeated measurements | 240 |

<!-- SYNTHETIC_GALLERY:START -->
## Dataset plots

![Grouped and hierarchical regression contact sheet](../../../assets/synthetic-atlas/12_grouped/contact_sheet.png)

### S111 · random intercept

[CSV](S111_random_intercept.csv) · [Full PNG](../../../assets/synthetic-atlas/12_grouped/S111.png)

![S111 data plot](../../../assets/synthetic-atlas/12_grouped/S111.png)

### S112 · random slope

[CSV](S112_random_slope.csv) · [Full PNG](../../../assets/synthetic-atlas/12_grouped/S112.png)

![S112 data plot](../../../assets/synthetic-atlas/12_grouped/S112.png)

### S113 · both

[CSV](S113_both.csv) · [Full PNG](../../../assets/synthetic-atlas/12_grouped/S113.png)

![S113 data plot](../../../assets/synthetic-atlas/12_grouped/S113.png)

### S114 · unequal groups

[CSV](S114_unequal_groups.csv) · [Full PNG](../../../assets/synthetic-atlas/12_grouped/S114.png)

![S114 data plot](../../../assets/synthetic-atlas/12_grouped/S114.png)

### S115 · group confounding

[CSV](S115_group_confounding.csv) · [Full PNG](../../../assets/synthetic-atlas/12_grouped/S115.png)

![S115 data plot](../../../assets/synthetic-atlas/12_grouped/S115.png)

### S116 · within between

[CSV](S116_within_between.csv) · [Full PNG](../../../assets/synthetic-atlas/12_grouped/S116.png)

![S116 data plot](../../../assets/synthetic-atlas/12_grouped/S116.png)

### S117 · nested sites

[CSV](S117_nested_sites.csv) · [Full PNG](../../../assets/synthetic-atlas/12_grouped/S117.png)

![S117 data plot](../../../assets/synthetic-atlas/12_grouped/S117.png)

### S118 · group hetero

[CSV](S118_group_hetero.csv) · [Full PNG](../../../assets/synthetic-atlas/12_grouped/S118.png)

![S118 data plot](../../../assets/synthetic-atlas/12_grouped/S118.png)

### S119 · fingerprints

[CSV](S119_fingerprints.csv) · [Full PNG](../../../assets/synthetic-atlas/12_grouped/S119.png)

![S119 data plot](../../../assets/synthetic-atlas/12_grouped/S119.png)

### S120 · repeated measure

[CSV](S120_repeated_measure.csv) · [Full PNG](../../../assets/synthetic-atlas/12_grouped/S120.png)

![S120 data plot](../../../assets/synthetic-atlas/12_grouped/S120.png)
<!-- SYNTHETIC_GALLERY:END -->
