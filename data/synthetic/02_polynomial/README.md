# Polynomials and nonlinear bases

[Dataset atlas](../README.md) · [Full metadata](../manifest.json)

All files are generated, not observations of real people or systems. Exclude metadata columns from model features; respect the fixed split. See the manifest for exact feature and target names.

| ID | CSV | Mechanism | Learning objective | Rows |
|---|---|---|---|---:|
| S011 | [quadratic](S011_quadratic.csv) | y=1+2*x-0.7*x²+noise | Quadratic basis | 160 |
| S012 | [cubic](S012_cubic.csv) | y=x³-2*x+noise | Cubic basis | 160 |
| S013 | [quartic](S013_quartic.csv) | y=0.15*x⁴-x²+noise | Quartic basis | 160 |
| S014 | [quintic](S014_quintic.csv) | y=0.05*x⁵-0.5*x³+x+noise | Higher-order basis | 160 |
| S015 | [hinge](S015_hinge.csv) | y=1+x+3*max(x-0.5,0)+noise | Linear spline | 160 |
| S016 | [two_knots](S016_two_knots.csv) | y=x+2*max(x+1,0)-3*max(x-1,0)+noise | Multiple spline knots | 160 |
| S017 | [absolute](S017_absolute.csv) | y=abs(x)+noise | Nondifferentiable cusp | 160 |
| S018 | [step](S018_step.csv) | y=3*I(x>0)+noise | Discontinuous response | 160 |
| S019 | [rbf_peak](S019_rbf_peak.csv) | y=4*exp(-2*x²)+noise | Localized radial basis | 160 |
| S020 | [two_dim_surface](S020_two_dim_surface.csv) | y=x²+0.5*z²-x*z+noise | Polynomial surface | 160 |
