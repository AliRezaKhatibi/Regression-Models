# Conditional quantiles and uncertainty

[Dataset atlas](../README.md) · [Full metadata](../manifest.json)

All files are generated, not observations of real people or systems. Exclude metadata columns from model features; respect the fixed split. See the manifest for exact feature and target names.

| ID | CSV | Mechanism | Learning objective | Rows |
|---|---|---|---|---:|
| S081 | [homogeneous](S081_homogeneous.csv) | y=2*x+N(0,1) | Constant quantile spread | 160 |
| S082 | [heterogeneous](S082_heterogeneous.csv) | y=2*x+N(0,(.2+abs(x))²) | Varying spread | 160 |
| S083 | [asymmetric](S083_asymmetric.csv) | y=x+Exp(1+abs(x)) | Asymmetric intervals | 160 |
| S084 | [bimodal](S084_bimodal.csv) | y=x+choice(-3,3)+N(0,.4²) | Multimodal response | 160 |
| S085 | [conditional_mixture](S085_conditional_mixture.csv) | y=x+3*Bernoulli(logistic(2*x))+noise | Changing mixture weight | 160 |
| S086 | [varying_tail](S086_varying_tail.csv) | y=x+t(3)*(0.3+abs(x)) | Heavy conditional tails | 160 |
| S087 | [floor](S087_floor.csv) | y=max(0,2*x+noise) | Lower-bound censoring | 160 |
| S088 | [ceiling](S088_ceiling.csv) | y=min(3,2*x+noise) | Upper-bound censoring | 160 |
| S089 | [quantile_crossing_lab](S089_quantile_crossing_lab.csv) | y=sin(x)+N(0,(.4+.4*x²)²) | Nonlinear conditional quantiles | 160 |
| S090 | [rare_tail](S090_rare_tail.csv) | y=x+Exp(1)*I(U<.08)*10+noise | Upper-tail risk | 160 |

<!-- SYNTHETIC_GALLERY:START -->
## Dataset plots

![Conditional quantiles and uncertainty contact sheet](../../../assets/synthetic-atlas/09_quantiles/contact_sheet.png)

### S081 · homogeneous

[CSV](S081_homogeneous.csv) · [Full PNG](../../../assets/synthetic-atlas/09_quantiles/S081.png)

![S081 data plot](../../../assets/synthetic-atlas/09_quantiles/S081.png)

### S082 · heterogeneous

[CSV](S082_heterogeneous.csv) · [Full PNG](../../../assets/synthetic-atlas/09_quantiles/S082.png)

![S082 data plot](../../../assets/synthetic-atlas/09_quantiles/S082.png)

### S083 · asymmetric

[CSV](S083_asymmetric.csv) · [Full PNG](../../../assets/synthetic-atlas/09_quantiles/S083.png)

![S083 data plot](../../../assets/synthetic-atlas/09_quantiles/S083.png)

### S084 · bimodal

[CSV](S084_bimodal.csv) · [Full PNG](../../../assets/synthetic-atlas/09_quantiles/S084.png)

![S084 data plot](../../../assets/synthetic-atlas/09_quantiles/S084.png)

### S085 · conditional mixture

[CSV](S085_conditional_mixture.csv) · [Full PNG](../../../assets/synthetic-atlas/09_quantiles/S085.png)

![S085 data plot](../../../assets/synthetic-atlas/09_quantiles/S085.png)

### S086 · varying tail

[CSV](S086_varying_tail.csv) · [Full PNG](../../../assets/synthetic-atlas/09_quantiles/S086.png)

![S086 data plot](../../../assets/synthetic-atlas/09_quantiles/S086.png)

### S087 · floor

[CSV](S087_floor.csv) · [Full PNG](../../../assets/synthetic-atlas/09_quantiles/S087.png)

![S087 data plot](../../../assets/synthetic-atlas/09_quantiles/S087.png)

### S088 · ceiling

[CSV](S088_ceiling.csv) · [Full PNG](../../../assets/synthetic-atlas/09_quantiles/S088.png)

![S088 data plot](../../../assets/synthetic-atlas/09_quantiles/S088.png)

### S089 · quantile crossing lab

[CSV](S089_quantile_crossing_lab.csv) · [Full PNG](../../../assets/synthetic-atlas/09_quantiles/S089.png)

![S089 data plot](../../../assets/synthetic-atlas/09_quantiles/S089.png)

### S090 · rare tail

[CSV](S090_rare_tail.csv) · [Full PNG](../../../assets/synthetic-atlas/09_quantiles/S090.png)

![S090 data plot](../../../assets/synthetic-atlas/09_quantiles/S090.png)
<!-- SYNTHETIC_GALLERY:END -->
