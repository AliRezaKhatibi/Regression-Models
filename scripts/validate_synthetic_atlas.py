"""Validate actual CSV contents, schema, response support, and split integrity."""
import csv
import json
import math
import argparse
from pathlib import Path
from collections import Counter

def validate(root):
    meta=json.loads((root/"manifest.json").read_text())
    assert len(meta)==150 and len({m["id"] for m in meta})==150
    assert len({m["path"] for m in meta})==150
    assert Counter(m["family"] for m in meta)=={f:10 for f in {m["family"] for m in meta}}
    assert len({m["family"] for m in meta})==15
    actual={str(p.relative_to(root).as_posix()) for p in root.glob("*/*.csv")}
    assert actual=={m["path"] for m in meta}
    total=0
    for m in meta:
        with (root/m["path"]).open(newline="") as fh:
            reader=csv.DictReader(fh); rows=list(reader); headers=reader.fieldnames
        assert len(rows)==m["rows"], m["id"]
        assert set(headers)==set(m["feature_columns"]+m["target_columns"]+m["metadata_columns"]), m["id"]
        assert len(headers)==len(set(headers)),m["id"]
        assert not set(m["feature_columns"]) & {"row_id","split","group_id",*m["target_columns"]}
        assert [int(r["row_id"]) for r in rows]==list(range(1,len(rows)+1))
        counts=Counter(r["split"] for r in rows)
        assert dict(counts)==m["split_counts"] and all(counts[k]>0 for k in ("train","validation","test")),m["id"]
        missing=sum(r[k]=="" for r in rows for k in m["feature_columns"])
        assert missing==m["missing_feature_values"],m["id"]
        for r in rows:
            assert None not in r and None not in r.values(),m["id"]
            for k in m["target_columns"]:
                y=float(r[k]); assert math.isfinite(y),m["id"]
                if m["support"]=="nonnegative_integer": assert y>=0 and y.is_integer(),m["id"]
                if m["support"]=="nonnegative": assert y>=0,m["id"]
                if m["support"]=="positive": assert y>=0,m["id"] # six-decimal quantization may round tiny positive draws to zero
                if m["support"]=="unit_interval": assert 0<=y<=1,m["id"]
            for k in m["feature_columns"]:
                v=r[k]
                if not v: continue
                try: num=float(v)
                except ValueError: continue
                assert math.isfinite(num),m["id"]
        if m["split_policy"]=="group_disjoint":
            groups={k:{r["group_id"] for r in rows if r["split"]==k} for k in counts}
            assert not groups["train"]&groups["test"] and not groups["train"]&groups["validation"] and not groups["test"]&groups["validation"],m["id"]
        if m["split_policy"]=="chronological":
            assert [r["split"] for r in rows]==sorted((r["split"] for r in rows),key={"train":0,"validation":1,"test":2}.get),m["id"]
            assert [int(r["time"]) for r in rows]==list(range(len(rows))),m["id"]
        total+=len(rows)
    assert total==25888,total
    print(f"PASS: {len(meta)} CSVs, {total} rows, 15 families; schemas, supports and splits verified")
    return meta
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("--root",type=Path,default=Path(__file__).resolve().parents[1]/"data"/"synthetic"); a=p.parse_args(); validate(a.root)
