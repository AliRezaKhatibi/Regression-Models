"""Small educational NumPy estimators; each returns intercept, coefficients."""
import numpy as np

def _xy(X, y):
    X=np.asarray(X,dtype=float); y=np.asarray(y,dtype=float)
    if X.ndim==1: X=X[:,None]
    if X.ndim!=2 or y.ndim!=1 or len(X)!=len(y) or not len(y) or not np.isfinite(X).all() or not np.isfinite(y).all():
        raise ValueError("Expected finite nonempty 2D X and 1D y")
    return X,y

def ols(X,y):
    X,y=_xy(X,y)
    beta=np.linalg.lstsq(np.column_stack((np.ones(len(X)),X)),y,rcond=None)[0]
    return beta[0],beta[1:]

def ridge(X,y,alpha=1.):
    X,y=_xy(X,y)
    if alpha<0: raise ValueError("alpha must be nonnegative")
    if alpha==0: return ols(X,y)
    Z=X-X.mean(0); v=y-y.mean()
    w=np.linalg.lstsq(np.vstack((Z,np.sqrt(alpha)*np.eye(X.shape[1]))),np.r_[v,np.zeros(X.shape[1])],rcond=None)[0]
    return y.mean()-X.mean(0)@w,w

def gradient_descent(X,y,lr=None,steps=1000):
    X,y=_xy(X,y); A=np.column_stack((np.ones(len(X)),X))
    L=2*np.linalg.norm(A,2)**2/len(y)
    lr=1/L if lr is None else lr
    if lr<=0 or steps<1: raise ValueError("invalid step settings")
    b=np.zeros(A.shape[1]); history=[]
    for _ in range(steps):
        e=A@b-y; history.append(np.mean(e**2)); b-=lr*2*A.T@e/len(y)
        if not np.isfinite(b).all(): raise FloatingPointError("divergence")
    return b[0],b[1:],np.asarray(history)

def lasso(X,y,alpha=.1,steps=2000,tol=1e-9):
    X,y=_xy(X,y)
    if alpha<0 or steps<1 or tol<=0: raise ValueError("invalid settings")
    if alpha==0: return ols(X,y)
    Z=X-X.mean(0); v=y-y.mean(); n=len(y)
    w=np.zeros(Z.shape[1]); residual=v.copy()
    for _ in range(steps):
        old=w.copy()
        for j in range(len(w)):
            col=Z[:,j]; residual+=col*w[j]; norm=col@col/n
            rho=col@residual/n
            w[j]=np.sign(rho)*max(abs(rho)-alpha,0)/norm if norm>0 else 0.
            residual-=col*w[j]
        if np.max(np.abs(w-old),initial=0)<tol: break
    return y.mean()-X.mean(0)@w,w

def logistic(X,y,lr=None,steps=2000):
    X,y=_xy(X,y)
    if not np.isin(y,[0,1]).all(): raise ValueError("binary labels required")
    A=np.column_stack((np.ones(len(y)),X)); b=np.zeros(A.shape[1])
    L=.25*np.linalg.norm(A,2)**2/len(y); lr=1/L if lr is None else lr
    if lr<=0 or steps<1: raise ValueError("invalid step settings")
    for _ in range(steps):
        p=np.exp(-np.logaddexp(0,-A@b)); b-=lr*A.T@(p-y)/len(y)
    return b[0],b[1:]
