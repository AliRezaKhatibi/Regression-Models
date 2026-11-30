"""Validate and optionally execute the 90 advanced labs, with family/shard selection."""
from pathlib import Path
import argparse
import ast
import nbformat
from nbclient import NotebookClient

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--family",choices=[f"{i:02}" for i in range(1,16)])
    parser.add_argument("--shard",type=int,choices=[0,1,2])
    parser.add_argument("--execute",action="store_true")
    parser.add_argument("--save",action="store_true")
    args=parser.parse_args()
    root=Path(__file__).resolve().parents[1]
    all_paths=sorted((root/"advanced").glob("*/*.ipynb"))
    if len(all_paths)!=90:
        raise RuntimeError(f"Expected 90 advanced labs, found {len(all_paths)}")
    paths=all_paths
    if args.family: paths=[p for p in paths if p.parent.name.startswith(args.family+"_")]
    if args.shard is not None: paths=[p for p in paths if (int(p.parent.name[:2])-1)%3==args.shard]
    if not paths: parser.error("No notebooks match the selection")
    for path in paths:
        nb=nbformat.read(path,as_version=4); nbformat.validate(nb)
        for cell in nb.cells:
            if cell.cell_type=="code": ast.parse(cell.source)
        if args.execute:
            NotebookClient(nb,timeout=240,kernel_name="python3",resources={"metadata":{"path":str(root)}}).execute()
            if args.save:
                dest=root/".course-output"/"advanced"/path.relative_to(root/"advanced")
                dest.parent.mkdir(parents=True,exist_ok=True); nbformat.write(nb,dest)
        print("PASS",path.relative_to(root),flush=True)
    print(f"Validated {len(paths)} advanced notebooks; executed={args.execute}",flush=True)
if __name__=="__main__": main()
