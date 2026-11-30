# Worked examples and answers

[Course index](../README.md)

## 01 · Foundations

**Worked solution.** For targets 2,4,6 the optimal constant under squared error is 4. SSE=8 and MSE=8/3. For targets 2,4,100, the median 4 minimizes absolute loss while the mean 106/3 minimizes squared loss.

**Self-check and interpretation.** Why does the optimal prediction change with loss? Because losses weight errors differently.

## 02 · Ordinary least squares

**Worked solution.** For x=(0,1,2), y=(1,3,4), centered cross-product=3 and centered squared predictor sum=2. Slope=3/2, intercept=7/6. Predicted values are 7/6,8/3,25/6, residuals −1/6,1/3,−1/6, and SSE=1/6.

**Self-check and interpretation.** If all x values coincide, the slope is not identifiable.

## 03 · Multiple linear regression

**Worked solution.** For y=10+2×area−3×age, area=4 and age=2 give 12. Increasing area by 5 at fixed age raises predicted y by 10. Coefficients are conditional associations.

**Self-check and interpretation.** Identical predictor columns prevent unique individual coefficients; their sum may still be identifiable.

## 04 · Gradient descent

**Worked solution.** For x=(1,2), y=(2,4), no intercept, and w=0, MSE=10, gradient=−10. With step .1, w becomes 1 then 1.5. Hessian=5, so a constant step strictly between 0 and .4 converges.

**Self-check and interpretation.** With step .5 the error multiplier is −1.5, and the iteration diverges.

## 05 · Polynomial and splines

**Worked solution.** At x=2, degree-three features are (2,4,8). The function 1+2x−.5x² predicts 3. It is nonlinear in x but linear in its coefficients.

**Self-check and interpretation.** A degree n−1 polynomial can interpolate n distinct points, but interpolation is not generalization.

## 06 · Ridge, Lasso and Elastic Net

**Worked solution.** For centered x,y with xᵀx=10 and xᵀy=20, OLS slope=2; Ridge with SSE+10w² gives slope=1. For Lasso with unit variance, z=xᵀy/n=.3 and alpha=.5, soft thresholding gives zero.

**Self-check and interpretation.** Do not compare alpha across libraries without checking the loss normalization.

## 07 · Evaluation

**Worked solution.** For y=(2,4,6) and prediction=(3,4,4), MAE=1, MSE=5/3, RMSE≈1.291, R²=1−5/8=.375.

**Self-check and interpretation.** R² is not accuracy, and can be negative; MAPE can be undefined at zero.

## 08 · Diagnostics

**Worked solution.** A fan in residuals suggests nonconstant variance. HC3 estimates a different coefficient covariance without changing OLS coefficients. High leverage can yield a small residual if a point pulls the line toward itself.

**Self-check and interpretation.** Investigate data quality and influence; do not discard observations only because they are inconvenient.

## 09 · Robust and quantile regression

**Worked solution.** For tau=.9, pinball loss at residual 2 equals 1.8; at −2 it equals .2. For tau=.5 the loss is half absolute error.

**Self-check and interpretation.** Independent quantile fits can cross, and marginal interval coverage does not guarantee conditional coverage.

## 10 · GLMs

**Worked solution.** For log mean=.5+.7x, at x=1 expected count≈3.32. A one-unit increase multiplies expected count by exp(.7)≈2.01. For exposure e use log(e) as an offset.

**Self-check and interpretation.** Double exposure at fixed rate doubles the expected count.

## 11 · Logistic regression

**Worked solution.** Log odds log(3) implies odds 3 and probability .75. A probability .6 is positive at threshold .5 but negative at threshold .7.

**Self-check and interpretation.** Changing a threshold does not refit the model; select thresholds on validation data.

## 12 · KNN and SVR

**Worked solution.** Three equally weighted neighbors with responses 2,5,8 predict 5. With epsilon=.5, residual .3 has zero epsilon-insensitive loss; residual −1.2 has loss .7.

**Self-check and interpretation.** Distance models depend on feature scale and typically extrapolate poorly.

## 13 · Trees and ensembles

**Worked solution.** Parent targets 1,2,8,9 have mean 5 and SSE=50. Split into (1,2) and (8,9); total child SSE=1. Improvement=49.

**Self-check and interpretation.** A single-point leaf has zero training error but can generalize poorly.

## 14 · Bayesian regression

**Worked solution.** Let w~N(0,1), y|w~N(w,1), observe y=2. Posterior precision=2, variance=.5, mean=1. Future noisy observation variance=1.5.

**Self-check and interpretation.** A credible interval is model-dependent; validate prediction coverage empirically.

## 15 · Nonlinear regression

**Worked solution.** For 4exp(−.7x)+1, f(0)=5 and f(2)≈1.986. The derivative with respect to decay b is −ax exp(−bx).

**Self-check and interpretation.** If all x are near zero, decay and amplitude can be hard to identify.

## 16 · Neural regression

**Worked solution.** For f(x)=2 ReLU(x−1)+.5, f(0)=.5, f(1)=.5, f(3)=4.5. The activation introduces a breakpoint.

**Self-check and interpretation.** Without nonlinear activations, stacked affine layers remain affine.

## 17 · Time-aware regression

**Worked solution.** If y at times 1–4 is 3,4,6,5, persistence predicts 6 at time 4, absolute error 1. In a two-step forecast from time 3, the actual value at time 4 is unavailable.

**Self-check and interpretation.** Specify forecast origin and horizon; never use unavailable future inputs.

## 18 · Capstone

**Worked solution.** Training-fold MAEs A=(42,40,44) average 42; B=(38,46,39) average 41. Choose B for prespecified MAE, then evaluate on held-out data once.

**Self-check and interpretation.** Selecting among many candidates introduces optimism; nested CV evaluates the selection procedure.
