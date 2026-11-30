# High dimensional and collinear

[Dataset atlas](../README.md) · [Full metadata](../manifest.json)

All files are generated, not observations of real people or systems. Exclude metadata columns from model features; respect the fixed split. See the manifest for exact feature and target names.

| ID | CSV | Mechanism | Learning objective | Rows |
|---|---|---|---|---:|
| S051 | [sparse_10](S051_sparse_10.csv) | 10 predictors; first 2 active | Sparse coefficients | 160 |
| S052 | [sparse_30](S052_sparse_30.csv) | 30 predictors; first 3 active | Feature selection | 160 |
| S053 | [dense_12](S053_dense_12.csv) | 12 active predictors | Dense signal | 160 |
| S054 | [p_gt_n](S054_p_gt_n.csv) | 80 predictors; 48 total rows | Underdetermined design | 48 |
| S055 | [correlated_10](S055_correlated_10.csv) | 10 predictors with shared factor, rho=.95 | Multicollinearity | 160 |
| S056 | [duplicate_feature](S056_duplicate_feature.csv) | x2=x1 exactly | Rank deficiency | 160 |
| S057 | [near_duplicate](S057_near_duplicate.csv) | x2=x1+0.0001*noise | Near singularity | 160 |
| S058 | [irrelevant_features](S058_irrelevant_features.csv) | 2 relevant and 18 nuisance predictors | Noise features | 160 |
| S059 | [latent_factors](S059_latent_factors.csv) | 20 predictors from 3 latent factors; target depends on factors | Principal-component regression | 160 |
| S060 | [anisotropic](S060_anisotropic.csv) | 12 features scaled across 10^-3 to 10^3 | Scaling effects | 160 |
