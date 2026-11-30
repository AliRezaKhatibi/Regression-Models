"""Validate and optionally execute every additional academy notebook."""
from pathlib import Path
import argparse
import ast
import nbformat
from nbclient import NotebookClient

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--execute",action="store_true")
    parser.add_argument("--save",action="store_true")
    args=parser.parse_args()
    root=Path(__file__).resolve().parents[1]
    paths=[root/"notebooks"/"00_orientation.ipynb"]
    for track in ("math","applied","research"):
        paths.extend(sorted((root/track).glob("*.ipynb")))
    assert len(paths)==27, len(paths)
    for path in paths:
        nb=nbformat.read(path,as_version=4); nbformat.validate(nb)
        for cell in nb.cells:
            if cell.cell_type=="code": ast.parse(cell.source)
        if args.execute:
            NotebookClient(nb,timeout=240,kernel_name="python3",resources={"metadata":{"path":str(root)}}).execute()
            if args.save:
                dest=root/".course-output"/"academy"/path.relative_to(root)
                dest.parent.mkdir(parents=True,exist_ok=True); nbformat.write(nb,dest)
        print("PASS",path.relative_to(root),flush=True)
if __name__=="__main__": main()
