"""Publish all 165 original atlas PNGs and wire permanent README galleries."""
import hashlib
import json
import shutil
import struct
from pathlib import Path
import argparse

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "synthetic"
DEST = ROOT / "assets" / "synthetic-atlas"
START = "<!-- SYNTHETIC_GALLERY:START -->"
END = "<!-- SYNTHETIC_GALLERY:END -->"

def block(path, body):
    text = path.read_text(encoding="utf-8")
    section = f"{START}\n{body.rstrip()}\n{END}"
    if START in text:
        before, tail = text.split(START, 1)
        _, after = tail.split(END, 1)
        text = before + section + after
    else:
        text = text.rstrip() + "\n\n" + section + "\n"
    path.write_text(text, encoding="utf-8")

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--source", type=Path, required=True)
    args = p.parse_args()
    manifest = json.loads((DATA / "manifest.json").read_text())
    families = sorted({m["family"] for m in manifest})
    expected = {f'{m["family"]}/{m["id"]}.png' for m in manifest}
    expected |= {f"{family}/contact_sheet.png" for family in families}
    found = {p.relative_to(args.source).as_posix():p for p in args.source.rglob("*.png")}
    assert len(expected) == 165
    assert set(found) == expected, (sorted(expected-set(found)), sorted(set(found)-expected))
    records = []
    for rel, src in sorted(found.items()):
        data = src.read_bytes()
        assert data[:8] == b"\x89PNG\r\n\x1a\n" and data[12:16] == b"IHDR", rel
        width, height = struct.unpack(">II", data[16:24])
        assert width > 0 and height > 0 and data[-12:] == b"\x00\x00\x00\x00IEND\xaeB`\x82", rel
        dst = DEST / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)
        assert dst.read_bytes() == data
        records.append({"path":rel,"sha256":hashlib.sha256(data).hexdigest(),"bytes":len(data),"width":width,"height":height})
    (DEST / "manifest.json").write_text(json.dumps(records, indent=2)+"\n")
    gallery = ["# Synthetic regression plots", "", "165 permanently tracked original PNGs from the synthetic-data-plots artifact (workflow run 46388531186). Each scatter plot displays the first numerical predictor and first target, with train/validation/test colors; it is not a fitted-model result.", "", "[Dataset catalog](../../data/synthetic/README.md)", ""]
    index = ["## Permanent visual gallery", "", "[Browse all 165 PNGs](../../assets/synthetic-atlas/README.md). Each family page includes its contact sheet and ten individual plots.", ""]
    for family in families:
        items = [m for m in manifest if m["family"] == family]
        title = (DATA / family / "README.md").read_text().splitlines()[0].lstrip("# ")
        gallery += [f"## {title}", "", f"[CSV files and metadata](../../data/synthetic/{family}/README.md)", "", f"![{title}]({family}/contact_sheet.png)", "", " | ".join(f'[{m["id"]}]({family}/{m["id"]}.png)' for m in items), ""]
        index.append(f'- [{title}]({family}/README.md) · [Contact sheet](../../assets/synthetic-atlas/{family}/contact_sheet.png)')
        lines = ["## Dataset plots", "", f"![{title} contact sheet](../../../assets/synthetic-atlas/{family}/contact_sheet.png)", ""]
        for m in items:
            lines += [f'### {m["id"]} · {m["name"].replace("_"," ")}', "", f'[CSV]({Path(m["path"]).name}) · [Full PNG](../../../assets/synthetic-atlas/{family}/{m["id"]}.png)', "", f'![{m["id"]} data plot](../../../assets/synthetic-atlas/{family}/{m["id"]}.png)', ""]
        block(DATA/family/"README.md","\n".join(lines))
    (DEST/"README.md").write_text("\n".join(gallery)+"\n",encoding="utf-8")
    block(DATA/"README.md","\n".join(index))
    block(ROOT/"README.md","## Synthetic data visual gallery\n\n[All 165 permanent PNG images](assets/synthetic-atlas/README.md) · [CSV catalog](data/synthetic/README.md)\n\n![Linear regression data examples](assets/synthetic-atlas/01_linear/contact_sheet.png)")
    assert len(list(DEST.rglob("*.png"))) == 165
    print("PASS: copied 165 original PNGs, verified byte identity, SHA256 manifest, 15 family README galleries")
if __name__=="__main__":
    main()
