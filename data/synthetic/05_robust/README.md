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
