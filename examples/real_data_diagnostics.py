"""Bundled historical datasets: conditioning and robust regression."""
import numpy as np
import statsmodels.api as sm
from sklearn.linear_model import LinearRegression,HuberRegressor,Ridge
from sklearn.model_selection import LeaveOneOut,cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error

def main():
    data=sm.datasets.longley.load_pandas(); X=np.asarray(data.exog); y=np.asarray(data.endog)
    Z=StandardScaler().fit_transform(X)
    print("Longley descriptive condition number:",np.linalg.cond(Z))
    print("OLS coefficients:",LinearRegression().fit(Z,y).coef_)
    print("Ridge coefficients:",Ridge(1).fit(Z,y).coef_)
    print("Descriptive fit only; this ordered historical series is not a random-split forecast.")
    data=sm.datasets.stackloss.load_pandas(); X=np.asarray(data.exog); y=np.asarray(data.endog)
    for m in [LinearRegression(),make_pipeline(StandardScaler(),HuberRegressor(max_iter=2000))]:
        p=cross_val_predict(m,X,y,cv=LeaveOneOut()); print("Stackloss LOOCV:",m,mean_absolute_error(y,p))
    print("LOOCV assumes exchangeable rows; no external validation claim.")
if __name__=="__main__": main()
