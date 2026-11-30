# Outliers and robust estimation

[Dataset atlas](../README.md) · [Full metadata](../manifest.json)

All files are generated, not observations of real people or systems. Exclude metadata columns from model features; respect the fixed split. See the manifest for exact feature and target names.

| ID | CSV | Mechanism | Learning objective | Rows |
|---|---|---|---|---:|
| S041 | [vertical_positive](S041_vertical_positive.csv) | 10% training responses shifted +15 | Vertical outliers | 160 |
| S042 | [vertical_negative](S042_vertical_negative.csv) | 10% training responses shifted -15 | Asymmetric contamination | 160 |
| S043 | [two_sided](S043_two_sided.csv) | 10% training responses shifted ±15 | Two-sided outliers | 160 |
| S044 | [good_leverage](S044_good_leverage.csv) | 10% training x values at ±12, follow trend | Good leverage | 160 |
| S045 | [bad_leverage](S045_bad_leverage.csv) | 10% training x values at ±12, reverse trend | Bad leverage | 160 |
| S046 | [cluster_outliers](S046_cluster_outliers.csv) | Training cluster near x=1, y shifted +10 | Cluster contamination | 160 |
| S047 | [rare_extreme](S047_rare_extreme.csv) | 1% training responses shifted +100 | Rare extreme values | 160 |
| S048 | [label_swap](S048_label_swap.csv) | 10% training responses replaced by unrelated draws | Corrupted labels | 160 |
| S049 | [truncated_target](S049_truncated_target.csv) | y=clip(2*x+noise,-2,2) | Censoring/clipping | 160 |
| S050 | [quantized_target](S050_quantized_target.csv) | y=round(2*x+noise) | Measurement rounding | 160 |

<!-- SYNTHETIC_GALLERY:START -->
## Dataset plots

![Outliers and robust estimation contact sheet](../../../assets/synthetic-atlas/05_robust/contact_sheet.png)

### S041 · vertical positive

[CSV](S041_vertical_positive.csv) · [Full PNG](../../../assets/synthetic-atlas/05_robust/S041.png)

![S041 data plot](../../../assets/synthetic-atlas/05_robust/S041.png)

### S042 · vertical negative

[CSV](S042_vertical_negative.csv) · [Full PNG](../../../assets/synthetic-atlas/05_robust/S042.png)

![S042 data plot](../../../assets/synthetic-atlas/05_robust/S042.png)

### S043 · two sided

[CSV](S043_two_sided.csv) · [Full PNG](../../../assets/synthetic-atlas/05_robust/S043.png)

![S043 data plot](../../../assets/synthetic-atlas/05_robust/S043.png)

### S044 · good leverage

[CSV](S044_good_leverage.csv) · [Full PNG](../../../assets/synthetic-atlas/05_robust/S044.png)

![S044 data plot](../../../assets/synthetic-atlas/05_robust/S044.png)

### S045 · bad leverage

[CSV](S045_bad_leverage.csv) · [Full PNG](../../../assets/synthetic-atlas/05_robust/S045.png)

![S045 data plot](../../../assets/synthetic-atlas/05_robust/S045.png)

### S046 · cluster outliers

[CSV](S046_cluster_outliers.csv) · [Full PNG](../../../assets/synthetic-atlas/05_robust/S046.png)

![S046 data plot](../../../assets/synthetic-atlas/05_robust/S046.png)

### S047 · rare extreme

[CSV](S047_rare_extreme.csv) · [Full PNG](../../../assets/synthetic-atlas/05_robust/S047.png)

![S047 data plot](../../../assets/synthetic-atlas/05_robust/S047.png)

### S048 · label swap

[CSV](S048_label_swap.csv) · [Full PNG](../../../assets/synthetic-atlas/05_robust/S048.png)

![S048 data plot](../../../assets/synthetic-atlas/05_robust/S048.png)

### S049 · truncated target

[CSV](S049_truncated_target.csv) · [Full PNG](../../../assets/synthetic-atlas/05_robust/S049.png)

![S049 data plot](../../../assets/synthetic-atlas/05_robust/S049.png)

### S050 · quantized target

[CSV](S050_quantized_target.csv) · [Full PNG](../../../assets/synthetic-atlas/05_robust/S050.png)

![S050 data plot](../../../assets/synthetic-atlas/05_robust/S050.png)
<!-- SYNTHETIC_GALLERY:END -->
