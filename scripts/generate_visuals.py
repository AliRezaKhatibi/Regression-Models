"""Additional computed figures and a true gradient descent GIF."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation,PillowWriter
from sklearn.linear_model import Ridge,Lasso
out=Path(__file__).resolve().parents[1]/"assets"/"generated"
out.mkdir(parents=True,exist_ok=True)
rng=np.random.default_rng(42)
X=rng.normal(size=(100,8)); y=X@np.array([3,-2,1,0,0,0,0,0])+rng.normal(0,.5,100)
alphas=np.logspace(-3,2,60)
for name,cls in [("ridge",Ridge),("lasso",Lasso)]:
    paths=np.array([cls(alpha=a).fit(X,y).coef_ for a in alphas])
    fig,ax=plt.subplots(); ax.semilogx(alphas,paths); ax.set(xlabel="Alpha",ylabel="Coefficient",title=name+" paths"); fig.savefig(out/(name+".png"),dpi=150); plt.close(fig)
x=np.linspace(-2,2,80); y=2*x+1; ws=np.linspace(-2,4,100)
loss=lambda w: np.mean((w*x+1-y)**2)
w=-1.; history=[]
for _ in range(24):
    history.append(w); w-=.08*2*np.mean(x*(w*x+1-y))
fig,ax=plt.subplots(); ax.plot(ws,[loss(v) for v in ws]); dot,=ax.plot([],[],"o"); ax.set(xlabel="Slope",ylabel="MSE")
def update(i): dot.set_data([history[i]],[loss(history[i])]); return dot,
FuncAnimation(fig,update,frames=len(history),interval=120).save(out/"gradient_descent.gif",writer=PillowWriter(fps=8)); plt.close(fig)
