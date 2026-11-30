from pathlib import Path
import sys
import json
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from benchmark_research import run

def test_benchmark_outputs(tmp_path):
    scores,preds=run("synthetic",42,3,tmp_path)
    assert len(scores)==15
    assert len(preds)==400*5
    assert preds.groupby(["model","row"]).size().eq(1).all()
    assert np.isfinite(scores[["mae","rmse","r2"]]).all().all()
    for name in ("config.json","environment.json","summary.csv","scores.csv","predictions.csv","comparison.png","residuals.png"):
        assert (tmp_path/name).stat().st_size>0
    assert json.loads((tmp_path/"config.json").read_text())["seed"]==42
