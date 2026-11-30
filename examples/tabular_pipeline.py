"""Synthetic housing-like dataset: leakage-safe preprocessing and tuning."""
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.linear_model import Ridge
from sklearn.model_selection import train_test_split,GridSearchCV,KFold
from sklearn.metrics import mean_absolute_error,r2_score
rng=np.random.default_rng(42)
n=600
area=rng.uniform(40,200,n); age=rng.uniform(0,40,n); zone=rng.choice(["A","B","C"],n)
y=50+2.5*area-1.2*age+np.where(zone=="A",40,0)+rng.normal(0,18,n)
X=pd.DataFrame({"area":area,"age":age,"zone":zone}); X.loc[rng.choice(n,30,replace=False),"area"]=np.nan
a,b,c,d=train_test_split(X,y,test_size=.2,random_state=42)
pre=ColumnTransformer([("num",make_pipeline(SimpleImputer(),StandardScaler()),["area","age"]),("cat",OneHotEncoder(handle_unknown="ignore"),["zone"])])
model=GridSearchCV(make_pipeline(pre,Ridge()),{"ridge__alpha":[.01,.1,1,10,100]},cv=KFold(5,shuffle=True,random_state=42),scoring="neg_mean_absolute_error")
model.fit(a,c); p=model.predict(b)
print("Selected",model.best_params_,"CV MAE",-model.best_score_,"test MAE",mean_absolute_error(d,p),"R2",r2_score(d,p))
