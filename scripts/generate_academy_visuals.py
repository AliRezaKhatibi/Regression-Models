"""Generate original numerical plots and animations from deterministic examples."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation,PillowWriter
from sklearn.linear_model import LinearRegression,Ridge,Lasso
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import make_pipeline
out=Path(__file__).resolve().parents[1]/"assets"/"academy"/"generated"
out.mkdir(parents=True,exist_ok=True)
rng=np.random.default_rng(42)
plt.rcParams.update({"figure.facecolor":"#faf7ee","axes.facecolor":"#faf7ee","axes.grid":True,"grid.alpha":.2})
def save(fig,name):
    fig.tight_layout(); fig.savefig(out/(name+".png"),dpi=160); plt.close(fig)
x=rng.uniform(-1,1,(35,1)); y=np.sin(3*x[:,0])+rng.normal(0,.25,35); grid=np.linspace(-1,1,150)[:,None]
fig,ax=plt.subplots(figsize=(8,4)); ax.scatter(x[:,0],y,s=15,color="#173e37"); ax.plot(grid[:,0],np.sin(3*grid[:,0]),ls=":",label="truth")
for d in (1,3,9): ax.plot(grid[:,0],make_pipeline(PolynomialFeatures(d,include_bias=False),LinearRegression()).fit(x,y).predict(grid),label=f"degree {d}")
ax.legend(); ax.set_title("Polynomial fit and complexity"); save(fig,"polynomial_complexity")
A=rng.normal(size=(100,8)); b=A@np.array([3.,-2.,1.,0,0,0,0,0])+rng.normal(0,.5,100)
for name,cls in [("ridge",Ridge),("lasso",Lasso)]:
    alpha=np.logspace(-3,2,60); paths=np.array([cls(alpha=a).fit(A,b).coef_ for a in alpha]); fig,ax=plt.subplots(); ax.semilogx(alpha,paths); ax.set(xlabel="alpha",ylabel="coefficient",title=name+" paths"); save(fig,name+"_paths")
xx=np.linspace(-2,2,80); yy=2*xx+1+rng.normal(0,.3,80); D=np.c_[np.ones(len(xx)),xx]; w=np.zeros(2); history=[]
for _ in range(30):
    history.append(w.copy()); w-=.16*2*D.T@(D@w-yy)/len(yy)
fig,ax=plt.subplots(figsize=(7,4)); ax.scatter(xx,yy,s=12,color="#173e37"); line,=ax.plot(xx,D@history[0],color="#bb9149",lw=3); ax.set_ylim(-4,6); title=ax.set_title("Gradient descent fitting")
def update(i):
    line.set_ydata(D@history[i]); title.set_text(f"Gradient descent: iteration {i}"); return line,title
FuncAnimation(fig,update,frames=len(history),interval=120).save(out/"line_fitting.gif",writer=PillowWriter(fps=8)); plt.close(fig)
fig,ax=plt.subplots(figsize=(7,4)); ax.scatter(x[:,0],y,s=15,color="#173e37"); line,=ax.plot(grid[:,0],np.zeros(len(grid)),color="#087f6d"); ax.set_ylim(-2,2); title=ax.set_title("Polynomial model degree")
fits=[make_pipeline(PolynomialFeatures(d,include_bias=False),LinearRegression()).fit(x,y).predict(grid) for d in range(1,11)]
def update_degree(i):
    line.set_ydata(fits[i]); title.set_text(f"Polynomial degree {i+1}"); return line,title
FuncAnimation(fig,update_degree,frames=10,interval=600).save(out/"polynomial_degree.gif",writer=PillowWriter(fps=2)); plt.close(fig)
fig,ax=plt.subplots(figsize=(7,4)); a=np.linspace(-3,3,300); ax.plot(a,a*a,label="squared"); ax.plot(a,abs(a),label="absolute"); ax.plot(a,np.where(abs(a)<=1,.5*a*a,abs(a)-.5),label="Huber"); ax.legend(); ax.set(xlabel="Residual",ylabel="Loss"); save(fig,"loss_comparison")
