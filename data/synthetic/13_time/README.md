# Time series and forecasting

[Dataset atlas](../README.md) · [Full metadata](../manifest.json)

All files are generated, not observations of real people or systems. Exclude metadata columns from model features; respect the fixed split. See the manifest for exact feature and target names.

| ID | CSV | Mechanism | Learning objective | Rows |
|---|---|---|---|---:|
| S121 | [trend](S121_trend.csv) | y_t=.04*t+noise | Linear trend | 240 |
| S122 | [seasonal](S122_seasonal.csv) | y_t=3*sin(2*pi*t/12)+noise | Seasonal signal | 240 |
| S123 | [trend_season](S123_trend_season.csv) | y_t=.03*t+2*sin(2*pi*t/12)+noise | Trend and season | 240 |
| S124 | [ar1](S124_ar1.csv) | y_t=.8*y_(t-1)+noise | AR(1) | 240 |
| S125 | [ar2](S125_ar2.csv) | y_t=.6*y_(t-1)-.3*y_(t-2)+noise | AR(2) | 240 |
| S126 | [random_walk](S126_random_walk.csv) | y_t=y_(t-1)+noise | Nonstationarity | 240 |
| S127 | [mean_reversion](S127_mean_reversion.csv) | y_t=5+.6*(y_(t-1)-5)+noise | Mean reversion | 240 |
| S128 | [structural_break](S128_structural_break.csv) | y_t=.03*t+4*I(t>=test_start)+noise | Regime change | 240 |
| S129 | [variance_break](S129_variance_break.csv) | Noise increases at test_start | Variance drift | 240 |
| S130 | [exogenous](S130_exogenous.csv) | y_t=.5*y_(t-1)+2*known_x_t+noise | Known exogenous input | 240 |
