"""Synthetic count data: Poisson GLM with exposure offset."""
import numpy as np
import statsmodels.api as sm
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_poisson_deviance
rng=np.random.default_rng(42)
x=rng.normal(size=300); exposure=rng.uniform(.5,4,300); y=rng.poisson(exposure*np.exp(.5+.7*x))
X=sm.add_constant(x)
train,test=train_test_split(np.arange(len(y)),test_size=.25,random_state=42)
model=sm.GLM(y[train],X[train],family=sm.families.Poisson(),offset=np.log(exposure[train])).fit()
p=model.predict(X[test],offset=np.log(exposure[test]))
print("Parameters",model.params,"test deviance",mean_poisson_deviance(y[test],p))
