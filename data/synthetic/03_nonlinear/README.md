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
