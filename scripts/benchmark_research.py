"""Fixed-budget, paired-fold regression benchmark with provenance and plots."""
import argparse, json, platform, sys, time
from pathlib import Path
import numpy as np
import pandas as pd
import sklearn
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import load_diabetes,make_regression
from sklearn.model_selection import KFold
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import Ridge,Lasso
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor,GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score

def run(dataset="diabetes",seed=42,folds=5,output=Path(".course-output/benchmark")):
    if folds<2: raise ValueError("folds must be at least 2")
    if dataset=="diabetes": X,y=load_diabetes(return_X_y=True)
    elif dataset=="synthetic": X,y=make_regression(n_samples=400,n_features=12,n_informative=6,noise=15,random_state=seed)
    else: raise ValueError(dataset)
    output=Path(output); output.mkdir(parents=True,exist_ok=True)
    models={
        "mean":lambda:DummyRegressor(),
        "ridge":lambda:make_pipeline(StandardScaler(),Ridge(10)),
        "lasso":lambda:make_pipeline(StandardScaler(),Lasso(1)),
        "forest":lambda:RandomForestRegressor(n_estimators=80,min_samples_leaf=3,random_state=seed,n_jobs=1),
        "boosting":lambda:GradientBoostingRegressor(random_state=seed)}
    rows=[]; pred=[]
    for k,(a,b) in enumerate(KFold(folds,shuffle=True,random_state=seed).split(X)):
        assert not np.intersect1d(a,b).size
        for name,factory in models.items():
            m=factory(); t=time.perf_counter(); m.fit(X[a],y[a]); fit_time=time.perf_counter()-t; p=m.predict(X[b])
            rows.append(dict(fold=k,model=name,n_train=len(a),n_test=len(b),mae=mean_absolute_error(y[b],p),rmse=mean_squared_error(y[b],p)**.5,r2=r2_score(y[b],p),fit_seconds=fit_time))
            pred.extend(dict(fold=k,model=name,row=int(i),observed=float(y[i]),prediction=float(v)) for i,v in zip(b,p))
    scores=pd.DataFrame(rows); predictions=pd.DataFrame(pred)
    summary=scores.groupby("model",sort=True).agg(mae_mean=("mae","mean"),mae_fold_sd=("mae","std"),rmse_mean=("rmse","mean"),r2_mean=("r2","mean"),fit_seconds_median=("fit_seconds","median")).sort_values("mae_mean")
    scores.to_csv(output/"scores.csv",index=False); summary.to_csv(output/"summary.csv"); predictions.to_csv(output/"predictions.csv",index=False)
    (output/"config.json").write_text(json.dumps(dict(dataset=dataset,seed=seed,folds=folds,primary_metric="MAE",split="shuffled KFold",tuning="none; fixed hyperparameters",models={name:repr(factory()) for name,factory in models.items()}),indent=2))
    (output/"environment.json").write_text(json.dumps(dict(python=sys.version,platform=platform.platform(),numpy=np.__version__,pandas=pd.__version__,sklearn=sklearn.__version__),indent=2))
    fig,ax=plt.subplots(figsize=(8,4)); summary.mae_mean.plot.bar(ax=ax,yerr=summary.mae_fold_sd,color="#087f6d"); ax.set_ylabel("MAE (mean ± fold SD)"); fig.tight_layout(); fig.savefig(output/"comparison.png",dpi=150); plt.close(fig)
    fig,ax=plt.subplots(figsize=(7,4))
    for name,df in predictions.groupby("model"): ax.scatter(df.prediction,df.observed-df.prediction,s=7,alpha=.3,label=name)
    ax.axhline(0,color="#bb9149"); ax.set(xlabel="Prediction",ylabel="Residual"); ax.legend(); fig.tight_layout(); fig.savefig(output/"residuals.png",dpi=150); plt.close(fig)
    print(summary.to_string())
    return scores,predictions

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--dataset",choices=["diabetes","synthetic"],default="diabetes"); p.add_argument("--seed",type=int,default=42); p.add_argument("--folds",type=int,default=5); p.add_argument("--output",type=Path,default=Path(".course-output/benchmark"))
    a=p.parse_args(); run(a.dataset,a.seed,a.folds,a.output)
if __name__=="__main__": main()
