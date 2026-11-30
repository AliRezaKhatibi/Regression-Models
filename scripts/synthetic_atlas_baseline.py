"""A leakage-aware introductory baseline for non-temporal synthetic datasets."""
import argparse,json
from pathlib import Path
import pandas as pd
import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import Ridge
from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score

def run(dataset_id):
    root=Path(__file__).resolve().parents[1]/"data"/"synthetic"
    m=next((m for m in json.loads((root/"manifest.json").read_text()) if m["id"]==dataset_id),None)
    if m is None: raise ValueError("Unknown dataset ID")
    if m["split_policy"]=="chronological": raise ValueError("Use a time-aware forecast model and construct lags at forecast origin; this baseline is tabular only.")
    d=pd.read_csv(root/m["path"]); cols=m["feature_columns"]; targets=m["target_columns"]
    train=d[d.split=="train"]; test=d[d.split=="test"]; X=train[cols]; T=test[cols]
    y=train[targets].to_numpy(); v=test[targets].to_numpy()
    if len(targets)==1: y=y.ravel(); v=v.ravel()
    nums=list(X.select_dtypes(include="number").columns); cats=[c for c in cols if c not in nums]
    transforms=[]
    if nums: transforms.append(("num",make_pipeline(SimpleImputer(strategy="median"),StandardScaler()),nums))
    if cats: transforms.append(("cat",make_pipeline(SimpleImputer(strategy="most_frequent"),OneHotEncoder(handle_unknown="ignore")),cats))
    for name,model in [("Mean",DummyRegressor()),("Ridge",make_pipeline(ColumnTransformer(transforms),Ridge(alpha=1)))]:
        pred=model.fit(X,y).predict(T)
        print(name, "MAE",mean_absolute_error(v,pred,multioutput="raw_values"),"RMSE",np.sqrt(mean_squared_error(v,pred,multioutput="raw_values")),"R2",r2_score(v,pred,multioutput="raw_values"))
    print("Fixed model settings; no tuning. Ridge is an illustrative baseline, not a support-constrained count or positive-response estimator.")
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--id",required=True);run(p.parse_args().id)
