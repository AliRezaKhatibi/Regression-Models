from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split,KFold,cross_val_score
from sklearn.linear_model import Ridge
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score

def main():
    X,y=load_diabetes(return_X_y=True)
    a,b,c,d=train_test_split(X,y,test_size=.25,random_state=42)
    models={"mean":DummyRegressor(),"ridge":Ridge(1),"forest":RandomForestRegressor(n_estimators=80,random_state=42)}
    cv=KFold(5,shuffle=True,random_state=42)
    scores={k:-cross_val_score(m,a,c,cv=cv,scoring="neg_mean_absolute_error").mean() for k,m in models.items()}
    key=min(scores,key=scores.get); p=models[key].fit(a,c).predict(b)
    print("CV MAE:",scores,"winner:",key,"test MAE:",mean_absolute_error(d,p),"RMSE:",mean_squared_error(d,p)**.5,"R2:",r2_score(d,p))
if __name__=="__main__": main()
