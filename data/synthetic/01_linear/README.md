# Linear and multivariate

[Dataset atlas](../README.md) · [Full metadata](../manifest.json)

All files are generated, not observations of real people or systems. Exclude metadata columns from model features; respect the fixed split. See the manifest for exact feature and target names.

| ID | CSV | Mechanism | Learning objective | Rows |
|---|---|---|---|---:|
| S001 | [simple_positive](S001_simple_positive.csv) | y=2+3*x+N(0,0.5²) | OLS slope recovery | 160 |
| S002 | [simple_negative](S002_simple_negative.csv) | y=5-2*x+N(0,1) | Negative relationship | 160 |
| S003 | [zero_signal](S003_zero_signal.csv) | y=4+N(0,1) | Null control | 160 |
| S004 | [through_origin](S004_through_origin.csv) | y=4*x+N(0,0.4²) | Intercept restriction | 160 |
| S005 | [multiple_additive](S005_multiple_additive.csv) | y=1+2*x-3*z+0.5*w+N(0,0.6²) | Multiple regression | 160 |
| S006 | [interaction](S006_interaction.csv) | y=2+x+z+3*x*z+N(0,0.5²) | Interaction terms | 160 |
| S007 | [binary_indicator](S007_binary_indicator.csv) | y=1+2*x+4*group+N(0,0.5²) | Indicator coding | 160 |
| S008 | [different_scales](S008_different_scales.csv) | y=1+0.002*x+40*z+N(0,0.5²) | Scaling and conditioning | 160 |
| S009 | [weak_signal](S009_weak_signal.csv) | y=0.15*x+N(0,3²) | Low signal-to-noise | 160 |
| S010 | [offset](S010_offset.csv) | y=10000+0.2*x+N(0,0.1²) | Intercept and numerical precision | 160 |

<!-- SYNTHETIC_GALLERY:START -->
## Dataset plots

![Linear and multivariate contact sheet](../../../assets/synthetic-atlas/01_linear/contact_sheet.png)

### S001 · simple positive

[CSV](S001_simple_positive.csv) · [Full PNG](../../../assets/synthetic-atlas/01_linear/S001.png)

![S001 data plot](../../../assets/synthetic-atlas/01_linear/S001.png)

### S002 · simple negative

[CSV](S002_simple_negative.csv) · [Full PNG](../../../assets/synthetic-atlas/01_linear/S002.png)

![S002 data plot](../../../assets/synthetic-atlas/01_linear/S002.png)

### S003 · zero signal

[CSV](S003_zero_signal.csv) · [Full PNG](../../../assets/synthetic-atlas/01_linear/S003.png)

![S003 data plot](../../../assets/synthetic-atlas/01_linear/S003.png)

### S004 · through origin

[CSV](S004_through_origin.csv) · [Full PNG](../../../assets/synthetic-atlas/01_linear/S004.png)

![S004 data plot](../../../assets/synthetic-atlas/01_linear/S004.png)

### S005 · multiple additive

[CSV](S005_multiple_additive.csv) · [Full PNG](../../../assets/synthetic-atlas/01_linear/S005.png)

![S005 data plot](../../../assets/synthetic-atlas/01_linear/S005.png)

### S006 · interaction

[CSV](S006_interaction.csv) · [Full PNG](../../../assets/synthetic-atlas/01_linear/S006.png)

![S006 data plot](../../../assets/synthetic-atlas/01_linear/S006.png)

### S007 · binary indicator

[CSV](S007_binary_indicator.csv) · [Full PNG](../../../assets/synthetic-atlas/01_linear/S007.png)

![S007 data plot](../../../assets/synthetic-atlas/01_linear/S007.png)

### S008 · different scales

[CSV](S008_different_scales.csv) · [Full PNG](../../../assets/synthetic-atlas/01_linear/S008.png)

![S008 data plot](../../../assets/synthetic-atlas/01_linear/S008.png)

### S009 · weak signal

[CSV](S009_weak_signal.csv) · [Full PNG](../../../assets/synthetic-atlas/01_linear/S009.png)

![S009 data plot](../../../assets/synthetic-atlas/01_linear/S009.png)

### S010 · offset

[CSV](S010_offset.csv) · [Full PNG](../../../assets/synthetic-atlas/01_linear/S010.png)

![S010 data plot](../../../assets/synthetic-atlas/01_linear/S010.png)
<!-- SYNTHETIC_GALLERY:END -->
