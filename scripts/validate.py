"""Structural checks for daily editions. Run: python scripts/validate.py."""
from pathlib import Path
from urllib.parse import unquote
import re
import struct
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
errors=[]
for p in sorted(ROOT.rglob("*.md")):
    if "templates" in p.parts: continue
    for target in re.findall(r'!?\[[^\]]+\]\(([^)]+)\)',p.read_text()):
        if "://" in target or target.startswith("#"): continue
        path=(p.parent/unquote(target.split("#")[0])).resolve()
        if not path.exists(): errors.append(f"{p.relative_to(ROOT)}: missing {target}")
for p in sorted((ROOT/"diagrams").rglob("*.drawio")):
    tree=ET.parse(p)
    for model in tree.findall(".//mxGraphModel"):
        cells=model.findall("./root/mxCell")
        ids=[c.get("id") for c in cells]
        if len(ids)!=len(set(ids)): errors.append(f"{p}: duplicate cell IDs")
        for c in cells:
            if c.get("edge") == "1":
                for attr in ("source","target"):
                    if c.get(attr) not in ids: errors.append(f"{p}: orphan edge {c.get('id')} {attr}")
    rel=p.relative_to(ROOT/"diagrams").with_suffix("")
    for ext in (".svg",".png"):
        out=ROOT/"exports"/rel.with_suffix(ext)
        if not out.exists(): errors.append(f"{p}: missing export {out}")
        elif ext==".svg": ET.parse(out)
        else:
            with out.open("rb") as f: head=f.read(24)
            if head[:8]!=b"\x89PNG\r\n\x1a\n" or struct.unpack(">II",head[16:24])!=(1920,1080):
                errors.append(f"{out}: expected 1920×1080 PNG")
if errors: raise SystemExit("\n".join(errors))
print("PASS: Markdown relative links, draw.io XML and edge endpoints, matching SVG/PNG exports.")
