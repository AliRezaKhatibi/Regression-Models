import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
import numpy as np
from sklearn.linear_model import Lasso
from regression_models import ols,ridge,gradient_descent,lasso,logistic

def test_ols_and_gd():
    X=np.arange(-5,6)[:,None]; y=2+3*X[:,0]
    b,w=ols(X,y); assert np.allclose([b,w[0]],[2,3])
    b,w,h=gradient_descent(X,y); assert np.allclose([b,w[0]],[2,3],atol=1e-5)
    assert h[-1]<h[0]

def test_ridge_shrinkage():
    X=np.arange(-5,6)[:,None]; y=2+3*X[:,0]
    b,w=ridge(X,y,100); assert abs(w[0])<3 and np.isclose(b,2)

def test_lasso_against_sklearn():
    rng=np.random.default_rng(42); X=rng.normal(size=(100,5)); y=X[:,0]*3+rng.normal(size=100)*.1
    b,w=lasso(X,y,.2); m=Lasso(alpha=.2,tol=1e-10).fit(X,y)
    assert np.allclose(w,m.coef_,atol=1e-6) and np.isclose(b,m.intercept_,atol=1e-6)

def test_logistic():
    X=np.array([-2,-1,1,2])[:,None]; y=np.array([0,0,1,1])
    b,w=logistic(X,y); assert np.array_equal((b+X@w>=0).astype(int),y)
