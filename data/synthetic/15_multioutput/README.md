# Multioutput and structured targets

[Dataset atlas](../README.md) · [Full metadata](../manifest.json)

All files are generated, not observations of real people or systems. Exclude metadata columns from model features; respect the fixed split. See the manifest for exact feature and target names.

| ID | CSV | Mechanism | Learning objective | Rows |
|---|---|---|---|---:|
| S141 | [shared_linear](S141_shared_linear.csv) | y1=2*x+z; y2=x+2*z; independent noise | Shared linear features | 160 |
| S142 | [opposite](S142_opposite.csv) | y1=2*x; y2=-2*x; independent noise | Antagonistic tasks | 160 |
| S143 | [different_scales](S143_different_scales.csv) | y1=x+noise; y2=1000*z+large noise | Target scale imbalance | 160 |
| S144 | [correlated_errors](S144_correlated_errors.csv) | Both targets share noise term | Correlated residuals | 160 |
| S145 | [nonlinear_pair](S145_nonlinear_pair.csv) | y1=sin(x); y2=z² | Nonlinear outputs | 160 |
| S146 | [three_outputs](S146_three_outputs.csv) | y1=x; y2=z; y3=x*z | Three targets | 160 |
| S147 | [latent_shared](S147_latent_shared.csv) | Both outputs share hidden factor x+z | Shared representation | 160 |
| S148 | [mixed_difficulty](S148_mixed_difficulty.csv) | y1=2*x+small noise; y2=z+large noise | Unequal task difficulty | 160 |
| S149 | [positive_pair](S149_positive_pair.csv) | Both targets lognormal positive | Positive outputs | 160 |
| S150 | [count_pair](S150_count_pair.csv) | Two correlated Poisson counts via common component | Multivariate counts | 160 |
