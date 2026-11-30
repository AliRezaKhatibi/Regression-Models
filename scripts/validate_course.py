"""Validate notebook structure and optionally execute each new notebook."""
from pathlib import Path
import argparse, ast
import nbformat
from nbclient import NotebookClient
root=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser()
parser.add_argument("--execute",action="store_true")
parser.add_argument("--save",action="store_true")
args=parser.parse_args()
paths=sorted((root/"notebooks").glob("[0-9][0-9]_*.ipynb"))
paths=[p for p in paths if not p.name.startswith("00_")]
assert len(paths)==18
for path in paths:
    nb=nbformat.read(path,as_version=4); nbformat.validate(nb)
    for c in nb.cells:
        if c.cell_type=="code": ast.parse(c.source)
    if args.execute:
        NotebookClient(nb,timeout=240,kernel_name="python3",resources={"metadata":{"path":str(root)}}).execute()
    if args.save and args.execute:
        dest=root/".course-output"/"notebooks"; dest.mkdir(parents=True,exist_ok=True)
        nbformat.write(nb,dest/path.name)
    print("PASS",path.name)
