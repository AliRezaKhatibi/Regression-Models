# Noise and heteroskedasticity

[Dataset atlas](../README.md) · [Full metadata](../manifest.json)

All files are generated, not observations of real people or systems. Exclude metadata columns from model features; respect the fixed split. See the manifest for exact feature and target names.

| ID | CSV | Mechanism | Learning objective | Rows |
|---|---|---|---|---:|
| S031 | [low_gaussian](S031_low_gaussian.csv) | y=2*x+N(0,0.1²) | Low noise | 160 |
| S032 | [high_gaussian](S032_high_gaussian.csv) | y=2*x+N(0,5²) | High noise | 160 |
| S033 | [uniform_noise](S033_uniform_noise.csv) | y=2*x+U(-2,2) | Bounded errors | 160 |
| S034 | [laplace_noise](S034_laplace_noise.csv) | y=2*x+Laplace(0,1) | Heavy exponential tails | 160 |
| S035 | [student_t3](S035_student_t3.csv) | y=2*x+t(3) | Heavy tails | 160 |
| S036 | [skewed_noise](S036_skewed_noise.csv) | y=2*x+Exp(1)-1 | Right-skewed errors | 160 |
| S037 | [linear_hetero](S037_linear_hetero.csv) | y=2*x+N(0,(0.2+abs(x))²) | Fan-shaped residuals | 160 |
| S038 | [quadratic_hetero](S038_quadratic_hetero.csv) | y=2*x+N(0,(0.2+x²)²) | Nonlinear variance | 160 |
| S039 | [mixture_noise](S039_mixture_noise.csv) | y=2*x+mixture of N(0,0.3²) and N(0,5²) | Contaminated noise | 160 |
| S040 | [multiplicative](S040_multiplicative.csv) | y=exp(0.4*x+N(0,0.5²)) | Lognormal multiplicative error | 160 |

<!-- SYNTHETIC_GALLERY:START -->
## Dataset plots

![Noise and heteroskedasticity contact sheet](../../../assets/synthetic-atlas/04_noise/contact_sheet.png)

### S031 · low gaussian

[CSV](S031_low_gaussian.csv) · [Full PNG](../../../assets/synthetic-atlas/04_noise/S031.png)

![S031 data plot](../../../assets/synthetic-atlas/04_noise/S031.png)

### S032 · high gaussian

[CSV](S032_high_gaussian.csv) · [Full PNG](../../../assets/synthetic-atlas/04_noise/S032.png)

![S032 data plot](../../../assets/synthetic-atlas/04_noise/S032.png)

### S033 · uniform noise

[CSV](S033_uniform_noise.csv) · [Full PNG](../../../assets/synthetic-atlas/04_noise/S033.png)

![S033 data plot](../../../assets/synthetic-atlas/04_noise/S033.png)

### S034 · laplace noise

[CSV](S034_laplace_noise.csv) · [Full PNG](../../../assets/synthetic-atlas/04_noise/S034.png)

![S034 data plot](../../../assets/synthetic-atlas/04_noise/S034.png)

### S035 · student t3

[CSV](S035_student_t3.csv) · [Full PNG](../../../assets/synthetic-atlas/04_noise/S035.png)

![S035 data plot](../../../assets/synthetic-atlas/04_noise/S035.png)

### S036 · skewed noise

[CSV](S036_skewed_noise.csv) · [Full PNG](../../../assets/synthetic-atlas/04_noise/S036.png)

![S036 data plot](../../../assets/synthetic-atlas/04_noise/S036.png)

### S037 · linear hetero

[CSV](S037_linear_hetero.csv) · [Full PNG](../../../assets/synthetic-atlas/04_noise/S037.png)

![S037 data plot](../../../assets/synthetic-atlas/04_noise/S037.png)

### S038 · quadratic hetero

[CSV](S038_quadratic_hetero.csv) · [Full PNG](../../../assets/synthetic-atlas/04_noise/S038.png)

![S038 data plot](../../../assets/synthetic-atlas/04_noise/S038.png)

### S039 · mixture noise

[CSV](S039_mixture_noise.csv) · [Full PNG](../../../assets/synthetic-atlas/04_noise/S039.png)

![S039 data plot](../../../assets/synthetic-atlas/04_noise/S039.png)

### S040 · multiplicative

[CSV](S040_multiplicative.csv) · [Full PNG](../../../assets/synthetic-atlas/04_noise/S040.png)

![S040 data plot](../../../assets/synthetic-atlas/04_noise/S040.png)
<!-- SYNTHETIC_GALLERY:END -->
