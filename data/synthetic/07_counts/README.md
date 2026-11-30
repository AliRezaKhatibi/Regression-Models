# Counts and exposure

[Dataset atlas](../README.md) · [Full metadata](../manifest.json)

All files are generated, not observations of real people or systems. Exclude metadata columns from model features; respect the fixed split. See the manifest for exact feature and target names.

| ID | CSV | Mechanism | Learning objective | Rows |
|---|---|---|---|---:|
| S061 | [poisson_log](S061_poisson_log.csv) | Poisson(exp(0.5+0.7*x)) | Poisson regression | 160 |
| S062 | [poisson_two_features](S062_poisson_two_features.csv) | Poisson(exp(0.3+0.5*x-0.4*z)) | Multiple log link | 160 |
| S063 | [low_rate](S063_low_rate.csv) | Poisson(exp(-2+0.5*x)) | Many zeros | 160 |
| S064 | [high_rate](S064_high_rate.csv) | Poisson(exp(3+0.3*x)) | High counts | 160 |
| S065 | [overdispersion](S065_overdispersion.csv) | Poisson(mu*Gamma(shape=2,scale=.5)) | Negative-binomial-like mixture | 160 |
| S066 | [strong_overdispersion](S066_strong_overdispersion.csv) | Poisson(mu*Gamma(shape=.4,scale=2.5)) | Strong overdispersion | 160 |
| S067 | [zero_inflation](S067_zero_inflation.csv) | 30% structural zeros plus Poisson | Zero-inflated count model | 160 |
| S068 | [hurdle](S068_hurdle.csv) | Bernoulli(logistic(x)) times (1+Poisson(mu)) | Hurdle counts | 160 |
| S069 | [exposure](S069_exposure.csv) | Poisson(exposure*exp(.2+.5*x)) | Log exposure offset | 160 |
| S070 | [capped_count](S070_capped_count.csv) | min(Poisson(mu),4) | Censored counts | 160 |
