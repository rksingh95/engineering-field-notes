"""Generate native draw.io and matching SVG from one explicit diagram model.

Run from repository root with Python 3.11+. PNG export uses Inkscape CLI.
"""
from pathlib import Path
import xml.etree.ElementTree as ET
import html
import subprocess

ROOT = Path(__file__).resolve().parents[1]
REL = Path("2026/12/2026-12-31-agent-identity")
W, H = 1920, 1080
COL = {"ink":"#172A43","muted":"#52657B","edge":"#B4C4D5","neutral":"#F5F8FC",
       "blue":"#EAF2FB","blue_edge":"#A2BBD6","green":"#17754B","green_fill":"#EDF8F2",
       "green_edge":"#91C9AD","red":"#A82C3E","red_fill":"#FFF1F2","red_edge":"#DDA6AF"}
C = COL
svg = ET.Element("svg", {"xmlns":"http://www.w3.org/2000/svg","width":str(W),"height":str(H),"viewBox":f"0 0 {W} {H}"})
ET.SubElement(svg,"rect",{"width":str(W),"height":str(H),"fill":"#FFFFFF"})
mx = ET.Element("mxfile", {"host":"app.diagrams.net","type":"device","compressed":"false"})
page = ET.SubElement(mx,"diagram",{"id":"agent-identity","name":"Identity and runtime authorization"})
model=ET.SubElement(page,"mxGraphModel",{"dx":"1920","dy":"1080","grid":"0","page":"1","pageScale":"1","pageWidth":str(W),"pageHeight":str(H),"background":"#FFFFFF"})
g=ET.SubElement(model,"root"); ET.SubElement(g,"mxCell",{"id":"0"}); ET.SubElement(g,"mxCell",{"id":"1","parent":"0"})
ids=set()
def cell(id, value, style, x,y,w,h):
    assert id not in ids, id; ids.add(id)
    e=ET.SubElement(g,"mxCell",{"id":id,"value":value,"style":style,"vertex":"1","parent":"1"})
    ET.SubElement(e,"mxGeometry",{"x":str(x),"y":str(y),"width":str(w),"height":str(h),"as":"geometry"})

def box(id,x,y,w,h,fill,stroke,rx=14,dash=False):
    a={"x":str(x),"y":str(y),"width":str(w),"height":str(h),"rx":str(rx),"fill":fill,"stroke":stroke,"stroke-width":"2"}
    if dash:a["stroke-dasharray"]="9 7"
    ET.SubElement(svg,"rect",a)
    cell(id,"",f"rounded=1;arcSize=9;absoluteArcSize=1;fillColor={fill};strokeColor={stroke};strokeWidth=2;dashed={int(dash)};html=1;",x,y,w,h)

def txt(id,x,y,w,h,s,size,color=C["ink"],bold=False,align="left"):
    # SVG baseline is based on the same centered label geometry as draw.io.
    a={"x":str(x if align=="left" else x+w/2),"y":str(y+h/2+size*.34),"fill":color,
       "font-family":"Inter, Arial, sans-serif","font-size":str(size),"font-weight":"700" if bold else "400",
       "text-anchor":"start" if align=="left" else "middle"}
    ET.SubElement(svg,"text",a).text=s
    cell(id,s,f"text;html=1;strokeColor=none;fillColor=none;align={align};verticalAlign=middle;whiteSpace=wrap;fontFamily=Inter;fontSize={size};fontColor={color};fontStyle={1 if bold else 0};spacing=0;",x,y,w,h)

def arrow(id,source,target,x1,x2,y,color):
    assert source in ids and target in ids
    ET.SubElement(svg,"line",{"x1":str(x1),"x2":str(x2-13),"y1":str(y),"y2":str(y),"stroke":color,"stroke-width":"4","stroke-linecap":"round"})
    ET.SubElement(svg,"polygon",{"points":f"{x2-14},{y-8} {x2},{y} {x2-14},{y+8}","fill":color})
    edge=ET.SubElement(g,"mxCell",{"id":id,"edge":"1","parent":"1","source":source,"target":target,
       "style":f"edgeStyle=orthogonalEdgeStyle;rounded=0;exitX=1;exitY=0.5;entryX=0;entryY=0.5;strokeColor={color};strokeWidth=4;endArrow=block;endFill=1;html=1;"})
    ET.SubElement(edge,"mxGeometry",{"relative":"1","as":"geometry"})

txt("title",70,38,1720,80,"Autonomy is not authority.",62,bold=True)
txt("subtitle",70,123,1780,44,"Independent identities and runtime authorization for autonomous AI agents.",32,C["muted"])
# Explicit column names and a single trust boundary around the policy checks.
txt("reqhead",70,195,500,40,"Requesting workload",29,bold=True)
txt("gatehead",655,195,700,40,"Runtime authorization boundary",29,bold=True)
txt("outhead",1430,195,420,40,"Execution outcome",29,bold=True)
box("boundary",632,243,690,595,"#F8FAFC",C["edge"],12,True)
rows=[
 ("coding","Coding agent","Identity: coding  ·  own token","Create pull request","Token valid · PR permission granted","ALLOWED","Create pull request","Git repository",True),
 ("review","Review agent","Identity: review  ·  own token","Review pull request","Token valid · review permission granted","ALLOWED","Review pull request","Git repository",True),
 ("deploy","Deployment agent","Identity: deploy  ·  own token","Deploy release","Valid token · scope + independent approval","ALLOWED","Deploy approved release","Production",True),
 ("denied","Coding agent","Identity: coding  ·  own token","Deploy release","Token valid · deploy permission absent","× DENIED","Request terminated","No production call",False),
]
for i,(key,agent,identity,action,check,status,out,detail,allowed) in enumerate(rows):
    y=263+i*141; cy=y+56
    col=C["green"] if allowed else C["red"]
    # All arrows travel straight along their own row; denied row is a sink.
    box(key+"-request",70,y,480,112,C["blue"],C["blue_edge"])
    txt(key+"-agent",94,y+13,434,40,agent,32,bold=True)
    txt(key+"-identity",94,y+61,434,34,identity,25,C["muted"])
    box(key+"-policy",655,y,644,112,"#FFFFFF",C["edge"])
    txt(key+"-action",679,y+12,596,39,action,31,bold=True)
    txt(key+"-check",679,y+59,596,33,check,25,C["muted"])
    box(key+"-outcome",1430,y,420,112,C["green_fill"] if allowed else C["red_fill"],C["green_edge"] if allowed else C["red_edge"])
    txt(key+"-status",1452,y+7,374,27,status,21,col,True)
    txt(key+"-out",1452,y+34,374,36,out,29,col,True)
    txt(key+"-detail",1452,y+72,374,29,detail,24,col)
    arrow(key+"-to-gateway",key+"-request",key+"-policy",550,655,cy,C["muted"])
    arrow(key+"-result",key+"-policy",key+"-outcome",1299,1430,cy,col)
txt("audit",70,862,1780,42,"Short-lived credentials. Deny by default. Audit each decision and execution outcome.",29,C["muted"])
txt("approval",70,908,1780,31,"Illustrative policy: no independent release approval means no production deployment.",24,C["muted"])
box("footer",70,970,1780,76,"#EFF5FC","#CFDEF0")
txt("takeaway-label",94,985,260,46,"KEY TAKEAWAY",24,"#245A91",True)
txt("takeaway",365,985,1450,46,"Give every agent its own identity, scoped permissions and audit trail.",34,bold=True)
# Ensure graph topology, termination and approval gates are explicit.
edges=[e for e in g.findall("mxCell") if e.get("edge")=="1"]
expected={(r[0]+"-request",r[0]+"-policy") for r in rows}|{(r[0]+"-policy",r[0]+"-outcome") for r in rows}
assert {(e.get("source"),e.get("target")) for e in edges}==expected
assert not any(e.get("source")=="denied-outcome" for e in edges)
assert "independent approval" in next(e.get("value") for e in g if e.get("id")=="deploy-check")
drawio=ROOT/"diagrams"/REL.with_suffix(".drawio")
vector=ROOT/"exports"/REL.with_suffix(".svg")
png=ROOT/"exports"/REL.with_suffix(".png")
for p in (drawio,vector,png):p.parent.mkdir(parents=True,exist_ok=True)
ET.indent(mx); ET.ElementTree(mx).write(drawio,encoding="utf-8",xml_declaration=True)
ET.indent(svg); ET.ElementTree(svg).write(vector,encoding="utf-8",xml_declaration=True)
subprocess.run(["inkscape",str(vector),"--export-type=png",f"--export-filename={png}"],check=True)
print(drawio, vector, png, sep="\n")
