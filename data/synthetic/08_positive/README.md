# Positive and semicontinuous responses

[Dataset atlas](../README.md) · [Full metadata](../manifest.json)

All files are generated, not observations of real people or systems. Exclude metadata columns from model features; respect the fixed split. See the manifest for exact feature and target names.

| ID | CSV | Mechanism | Learning objective | Rows |
|---|---|---|---|---:|
| S071 | [gamma_shape2](S071_gamma_shape2.csv) | Gamma(2,mu/2) | Gamma GLM | 160 |
| S072 | [gamma_shape05](S072_gamma_shape05.csv) | Gamma(.5,mu/.5) | Highly skewed positive | 160 |
| S073 | [gamma_shape10](S073_gamma_shape10.csv) | Gamma(10,mu/10) | Lower dispersion | 160 |
| S074 | [lognormal](S074_lognormal.csv) | exp(.5+.6*x+.5*N(0,1)) | Lognormal regression | 160 |
| S075 | [exponential](S075_exponential.csv) | Exp(mean=mu) | Waiting time | 160 |
| S076 | [weibull](S076_weibull.csv) | mu*(-log(U))^(1/1.5) | Weibull positive duration | 160 |
| S077 | [inverse_gaussian](S077_inverse_gaussian.csv) | Inverse Gaussian(mean=mu,shape=3) | Positive skewed GLM | 160 |
| S078 | [compound](S078_compound.csv) | Sum of Poisson(mu) exponential severities | Tweedie-like compound | 160 |
| S079 | [two_part](S079_two_part.csv) | Bernoulli(logistic(x))*Gamma(2,mu/2) | Semicontinuous hurdle | 160 |
| S080 | [bounded_fraction](S080_bounded_fraction.csv) | Beta(a=mu*8,b=(1-mu)*8), mu=logistic(x) | Fractional/beta regression | 160 |

<!-- SYNTHETIC_GALLERY:START -->
## Dataset plots

![Positive and semicontinuous responses contact sheet](../../../assets/synthetic-atlas/08_positive/contact_sheet.png)

### S071 · gamma shape2

[CSV](S071_gamma_shape2.csv) · [Full PNG](../../../assets/synthetic-atlas/08_positive/S071.png)

![S071 data plot](../../../assets/synthetic-atlas/08_positive/S071.png)

### S072 · gamma shape05

[CSV](S072_gamma_shape05.csv) · [Full PNG](../../../assets/synthetic-atlas/08_positive/S072.png)

![S072 data plot](../../../assets/synthetic-atlas/08_positive/S072.png)

### S073 · gamma shape10

[CSV](S073_gamma_shape10.csv) · [Full PNG](../../../assets/synthetic-atlas/08_positive/S073.png)

![S073 data plot](../../../assets/synthetic-atlas/08_positive/S073.png)

### S074 · lognormal

[CSV](S074_lognormal.csv) · [Full PNG](../../../assets/synthetic-atlas/08_positive/S074.png)

![S074 data plot](../../../assets/synthetic-atlas/08_positive/S074.png)

### S075 · exponential

[CSV](S075_exponential.csv) · [Full PNG](../../../assets/synthetic-atlas/08_positive/S075.png)

![S075 data plot](../../../assets/synthetic-atlas/08_positive/S075.png)

### S076 · weibull

[CSV](S076_weibull.csv) · [Full PNG](../../../assets/synthetic-atlas/08_positive/S076.png)

![S076 data plot](../../../assets/synthetic-atlas/08_positive/S076.png)

### S077 · inverse gaussian

[CSV](S077_inverse_gaussian.csv) · [Full PNG](../../../assets/synthetic-atlas/08_positive/S077.png)

![S077 data plot](../../../assets/synthetic-atlas/08_positive/S077.png)

### S078 · compound

[CSV](S078_compound.csv) · [Full PNG](../../../assets/synthetic-atlas/08_positive/S078.png)

![S078 data plot](../../../assets/synthetic-atlas/08_positive/S078.png)

### S079 · two part

[CSV](S079_two_part.csv) · [Full PNG](../../../assets/synthetic-atlas/08_positive/S079.png)

![S079 data plot](../../../assets/synthetic-atlas/08_positive/S079.png)

### S080 · bounded fraction

[CSV](S080_bounded_fraction.csv) · [Full PNG](../../../assets/synthetic-atlas/08_positive/S080.png)

![S080 data plot](../../../assets/synthetic-atlas/08_positive/S080.png)
<!-- SYNTHETIC_GALLERY:END -->
