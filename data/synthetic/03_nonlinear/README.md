# Parametric nonlinear and periodic

[Dataset atlas](../README.md) · [Full metadata](../manifest.json)

All files are generated, not observations of real people or systems. Exclude metadata columns from model features; respect the fixed split. See the manifest for exact feature and target names.

| ID | CSV | Mechanism | Learning objective | Rows |
|---|---|---|---|---:|
| S021 | [exponential_decay](S021_exponential_decay.csv) | y=5*exp(-0.7*x)+1+noise | Decay parameter fitting | 160 |
| S022 | [exponential_growth](S022_exponential_growth.csv) | y=exp(0.5*x)+noise | Growth law | 160 |
| S023 | [logarithmic](S023_logarithmic.csv) | y=2*log(1+x)+noise | Log response | 160 |
| S024 | [power_law](S024_power_law.csv) | y=1.5*x^1.7+noise | Power law | 160 |
| S025 | [saturation](S025_saturation.csv) | y=8*x/(1.5+x)+noise | Michaelis-Menten type | 160 |
| S026 | [logistic_curve](S026_logistic_curve.csv) | y=10/(1+exp(-2*(x-2.5)))+noise | Continuous sigmoid regression | 160 |
| S027 | [gompertz](S027_gompertz.csv) | y=10*exp(-exp(1.5-0.8*x))+noise | Asymmetric growth | 160 |
| S028 | [sinusoid](S028_sinusoid.csv) | y=3*sin(2*x)+noise | Periodic regression | 160 |
| S029 | [harmonics](S029_harmonics.csv) | y=2*sin(x)+sin(3*x)+noise | Multiple frequencies | 160 |
| S030 | [damped_oscillation](S030_damped_oscillation.csv) | y=4*exp(-0.3*x)*cos(3*x)+noise | Damped oscillation | 160 |

<!-- SYNTHETIC_GALLERY:START -->
## Dataset plots

![Parametric nonlinear and periodic contact sheet](../../../assets/synthetic-atlas/03_nonlinear/contact_sheet.png)

### S021 · exponential decay

[CSV](S021_exponential_decay.csv) · [Full PNG](../../../assets/synthetic-atlas/03_nonlinear/S021.png)

![S021 data plot](../../../assets/synthetic-atlas/03_nonlinear/S021.png)

### S022 · exponential growth

[CSV](S022_exponential_growth.csv) · [Full PNG](../../../assets/synthetic-atlas/03_nonlinear/S022.png)

![S022 data plot](../../../assets/synthetic-atlas/03_nonlinear/S022.png)

### S023 · logarithmic

[CSV](S023_logarithmic.csv) · [Full PNG](../../../assets/synthetic-atlas/03_nonlinear/S023.png)

![S023 data plot](../../../assets/synthetic-atlas/03_nonlinear/S023.png)

### S024 · power law

[CSV](S024_power_law.csv) · [Full PNG](../../../assets/synthetic-atlas/03_nonlinear/S024.png)

![S024 data plot](../../../assets/synthetic-atlas/03_nonlinear/S024.png)

### S025 · saturation

[CSV](S025_saturation.csv) · [Full PNG](../../../assets/synthetic-atlas/03_nonlinear/S025.png)

![S025 data plot](../../../assets/synthetic-atlas/03_nonlinear/S025.png)

### S026 · logistic curve

[CSV](S026_logistic_curve.csv) · [Full PNG](../../../assets/synthetic-atlas/03_nonlinear/S026.png)

![S026 data plot](../../../assets/synthetic-atlas/03_nonlinear/S026.png)

### S027 · gompertz

[CSV](S027_gompertz.csv) · [Full PNG](../../../assets/synthetic-atlas/03_nonlinear/S027.png)

![S027 data plot](../../../assets/synthetic-atlas/03_nonlinear/S027.png)

### S028 · sinusoid

[CSV](S028_sinusoid.csv) · [Full PNG](../../../assets/synthetic-atlas/03_nonlinear/S028.png)

![S028 data plot](../../../assets/synthetic-atlas/03_nonlinear/S028.png)

### S029 · harmonics

[CSV](S029_harmonics.csv) · [Full PNG](../../../assets/synthetic-atlas/03_nonlinear/S029.png)

![S029 data plot](../../../assets/synthetic-atlas/03_nonlinear/S029.png)

### S030 · damped oscillation

[CSV](S030_damped_oscillation.csv) · [Full PNG](../../../assets/synthetic-atlas/03_nonlinear/S030.png)

![S030 data plot](../../../assets/synthetic-atlas/03_nonlinear/S030.png)
<!-- SYNTHETIC_GALLERY:END -->
