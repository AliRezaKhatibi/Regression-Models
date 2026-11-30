"""Generate individual data plots plus a contact sheet per family."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"data"/"synthetic"
OUT=ROOT/".course-output"/"synthetic-atlas"
COLORS={"train":"#087f6d","validation":"#bb9149","test":"#637c9e"}
def plot(ax,df,m,small=False):
    # For mixed-type data choose a numeric feature when available. Time uses its explicit time column.
    cols=m["feature_columns"]; nums=[k for k in cols if pd.api.types.is_numeric_dtype(df[k])]
    x=nums[0] if nums else "row_id"
    y=m["target_columns"][0]
    for split,c in COLORS.items():
        d=df[df.split==split]; ax.scatter(d[x],d[y],s=9 if small else 15,alpha=.65,color=c,label=split)
    ax.set_title(m["id"]+" · "+m["name"].replace("_"," "),fontsize=8 if small else 13)
    ax.set_xlabel(x,fontsize=8);ax.set_ylabel(y,fontsize=8);ax.grid(alpha=.15)
    if not small: ax.legend()
def main():
    meta=json.loads((DATA/"manifest.json").read_text()); OUT.mkdir(parents=True,exist_ok=True)
    plt.rcParams.update({"figure.facecolor":"#faf7ee","axes.facecolor":"#faf7ee"})
    for family in sorted({m["family"] for m in meta}):
        items=[m for m in meta if m["family"]==family];dest=OUT/family;dest.mkdir(exist_ok=True)
        fig,axs=plt.subplots(2,5,figsize=(16,7))
        for ax,m in zip(axs.ravel(),items):
            df=pd.read_csv(DATA/m["path"]);plot(ax,df,m,small=True)
            f,a=plt.subplots(figsize=(7,4));plot(a,df,m);f.tight_layout();f.savefig(dest/(m["id"]+".png"),dpi=110);plt.close(f)
        fig.suptitle(family.replace("_"," "));fig.tight_layout();fig.savefig(dest/"contact_sheet.png",dpi=130);plt.close(fig)
    print("Generated 150 individual plots and 15 contact sheets")
if __name__=="__main__": main()
