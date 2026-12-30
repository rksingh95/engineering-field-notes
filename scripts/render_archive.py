"""Generate eleven archive diagrams from explicit layouts, native draw.io + SVG.

The SVG and uncompressed mxGraphModel share the same nodes, labels, and edges.
Run with Inkscape installed to render the publication PNGs.
"""
from pathlib import Path
import xml.etree.ElementTree as ET
import subprocess
import json
from concurrent.futures import ThreadPoolExecutor
ROOT=Path(__file__).resolve().parents[1]
W,H=1920,1080
C={'ink':'#172A43','muted':'#52657B','border':'#B4C4D5','blue':'#EAF2FB','blueBorder':'#A2BBD6','paper':'#F6F8FB','green':'#17754B','greenBg':'#EDF8F2','greenBorder':'#91C9AD','red':'#A82C3E','redBg':'#FFF1F2','redBorder':'#DDA6AF','amber':'#956313','amberBg':'#FFF7E6','amberBorder':'#D8C080','white':'#FFFFFF'}
class Diagram:
 def __init__(self,title,subtitle,takeaway):
    self.svg=ET.Element('svg',{'xmlns':'http://www.w3.org/2000/svg','width':str(W),'height':str(H),'viewBox':f'0 0 {W} {H}'})
    ET.SubElement(self.svg,'rect',{'width':str(W),'height':str(H),'fill':'white'})
    self.mx=ET.Element('mxfile',{'host':'app.diagrams.net','type':'device','compressed':'false'})
    pg=ET.SubElement(self.mx,'diagram',{'id':'diagram','name':'Architecture'})
    mod=ET.SubElement(pg,'mxGraphModel',{'dx':'1920','dy':'1080','grid':'0','page':'1','pageScale':'1','pageWidth':str(W),'pageHeight':str(H),'background':'#FFFFFF'})
    self.g=ET.SubElement(mod,'root'); ET.SubElement(self.g,'mxCell',{'id':'0'}); ET.SubElement(self.g,'mxCell',{'id':'1','parent':'0'})
    self.nodes={}; self.ids=set();self.count=0;self.arrows=[]
    self.text(70,39,1780,80,title,59,bold=True)
    self.text(70,123,1780,44,subtitle,30,color='muted')
    self.box('footer',70,970,1780,76,fill='#EFF5FC',stroke='#CFDEF0')
    self.text(94,989,260,40,'KEY TAKEAWAY',24,'#245A91',True)
    self.text(365,986,1455,45,takeaway,32,bold=True)
 def _id(self):
    self.count+=1;return f'item-{self.count}'
 def _cell(self,id,val,style,x,y,w,h,parent='1'):
    assert id not in self.ids,id;self.ids.add(id)
    assert 0<=x<=W and 0<=y<=H and x+w<=W and y+h<=H,(id,x,y,w,h)
    e=ET.SubElement(self.g,'mxCell',{'id':id,'value':val,'style':style,'vertex':'1','parent':parent})
    ET.SubElement(e,'mxGeometry',{'x':str(x),'y':str(y),'width':str(w),'height':str(h),'as':'geometry'})
 def text(self,x,y,w,h,s,size=30,color='ink',bold=False,align='left',id=None):
    col=C.get(color,color);id=id or self._id()
    # Explicit, deterministic text positions. All labels are single lines unless split by caller.
    a={'x':str(x if align=='left' else x+w/2),'y':str(y+h/2+size*.34),'fill':col,'font-family':'Inter, Arial, sans-serif','font-size':str(size),'font-weight':'700' if bold else '400','text-anchor':'start' if align=='left' else 'middle'}
    ET.SubElement(self.svg,'text',a).text=s
    self._cell(id,s,f'text;html=1;strokeColor=none;fillColor=none;align={align};verticalAlign=middle;whiteSpace=wrap;fontFamily=Inter;fontSize={size};fontColor={col};fontStyle={1 if bold else 0};spacing=0;',x,y,w,h)
 def box(self,id,x,y,w,h,fill=None,stroke=None,dash=False):
    self.nodes[id]=(x,y,w,h)
    fill=C.get(fill,fill) if fill else C['white'];stroke=C.get(stroke,stroke) if stroke else C['border']
    a={'x':str(x),'y':str(y),'width':str(w),'height':str(h),'rx':'13','fill':fill,'stroke':stroke,'stroke-width':'2'}
    if dash:a['stroke-dasharray']='8 7'
    ET.SubElement(self.svg,'rect',a)
    self._cell(id,'',f'rounded=1;arcSize=10;absoluteArcSize=1;fillColor={fill};strokeColor={stroke};strokeWidth=2;dashed={int(dash)};html=1;',x,y,w,h)
 def card(self,id,x,y,w,h,title,sub='',kind='blue',title_size=34,sub_size=26):
    f,b,ink={'blue':('blue','blueBorder','ink'),'neutral':('white','border','ink'),'green':('greenBg','greenBorder','green'),'red':('redBg','redBorder','red'),'amber':('amberBg','amberBorder','amber'),'grey':('paper','border','muted')}[kind]
    self.box(id,x,y,w,h,f,b)
    lines=title.split('\n');subs=sub.split('\n') if sub else []
    ts=title_size+9;ss=sub_size+8;content=len(lines)*ts+len(subs)*ss+ (8 if subs else 0)
    yy=y+(h-content)/2
    for line in lines:self.text(x+20,yy,w-40,ts,line,title_size,ink,True,'center');yy+=ts
    if subs:yy+=8
    for line in subs:self.text(x+20,yy,w-40,ss,line,sub_size,'muted' if kind in ('blue','neutral','grey') else ink,False,'center');yy+=ss
 def anchor(self,id,x,y):
    # Transparent vertex for sequence-message and lifeline endpoints.
    self.nodes[id]=(x,y,0,0)
    self._cell(id,'','shape=rectangle;fillColor=none;strokeColor=none;opacity=0;',x,y,0,0)
 def pos(self,id,side):
    x,y,w,h=self.nodes[id];return {'l':(x,y+h/2),'r':(x+w,y+h/2),'t':(x+w/2,y),'b':(x+w/2,y+h),'c':(x+w/2,y+h/2)}[side]
 def arrow(self,a,b,fs='r',ts='l',color='muted',via=(),dash=False,head=True):
    col=C.get(color,color);pts=[self.pos(a,fs),*via,self.pos(b,ts)]
    assert all(0<=x<=W and 0<=y<=H for x,y in pts)
    assert all(x1==x2 or y1==y2 for (x1,y1),(x2,y2) in zip(pts,pts[1:])),(a,b,pts)
    assert len(pts)>=2
    self.arrows.append((a,b,pts,color))
    # Markers are explicit; no connector is generated through an unrelated node.
    at={'points':' '.join(f'{x},{y}' for x,y in pts),'fill':'none','stroke':col,'stroke-width':'4','stroke-linejoin':'round'}
    if dash:at['stroke-dasharray']='10 8'
    ET.SubElement(self.svg,'polyline',at)
    if head:
      (x1,y1),(x,y)=pts[-2:];dx=0 if x==x1 else (1 if x>x1 else -1);dy=0 if y==y1 else (1 if y>y1 else -1)
      ET.SubElement(self.svg,'polygon',{'points':f'{x},{y} {x-dx*14-dy*8},{y-dy*14+dx*8} {x-dx*14+dy*8},{y-dy*14-dx*8}','fill':col})
    rel={'l':(0,.5),'r':(1,.5),'t':(.5,0),'b':(.5,1),'c':(.5,.5)}
    ex,ey=rel[fs];ix,iy=rel[ts]
    e=ET.SubElement(self.g,'mxCell',{'id':self._id(),'edge':'1','parent':'1','source':a,'target':b,'style':f'edgeStyle=segmentEdgeStyle;rounded=0;exitX={ex};exitY={ey};entryX={ix};entryY={iy};strokeColor={col};strokeWidth=4;dashed={int(dash)};endArrow={"block" if head else "none"};endFill=1;html=1;'})
    geo=ET.SubElement(e,'mxGeometry',{'relative':'1','as':'geometry'})
    if via:
      arr=ET.SubElement(geo,'Array',{'as':'points'})
      for x,y in via:ET.SubElement(arr,'mxPoint',{'x':str(x),'y':str(y)})
 def label(self,x,y,w,s,size=25,color='muted'):
    self.text(x,y,w,38,s,size,color,False,'center')
 def save(self,slug):
    p=ROOT/'diagrams/2026/12'/f'{slug}.drawio';v=ROOT/'exports/2026/12'/f'{slug}.svg'
    # Structural graph checks; source and target both exist, no edges leave denied sinks.
    assert all(a in self.nodes and b in self.nodes for a,b,*_ in self.arrows)
    assert all(not a.startswith('denied') for a,b,*_ in self.arrows)
    ET.indent(self.mx);ET.ElementTree(self.mx).write(p,encoding='utf-8',xml_declaration=True)
    ET.indent(self.svg);ET.ElementTree(self.svg).write(v,encoding='utf-8',xml_declaration=True)
    return v

def retries(a):
 d=Diagram('AI agents: safe retries','A lost refund response is not evidence that the payment operation failed.',a['takeaway'])
 for x,kind,heading in [(70,'red','WITHOUT IDEMPOTENCY'),(970,'green','WITH IDEMPOTENCY')]:
    p=kind; d.box(p+'panel',x,203,880,705,'paper','border')
    d.text(x+25,222,830,47,heading,29,p,True,'center')
    d.card(p+'1',x+55,300,770,125,'Refund €49 succeeds','Response is lost','neutral',35,27)
    d.card(p+'2',x+55,487,770,125,'Agent retries refund','No stable operation ID' if p=='red' else 'Same operation ID: refund-42','neutral',35,27)
    d.card(('denied' if p=='red' else 'green')+'3',x+55,685,770,153,'Duplicate refund: €98 total' if p=='red' else 'Original result: €49 total','Possible outcome' if p=='red' else 'Same logical operation recognized',p,39,27)
    d.arrow(p+'1',p+'2','b','t','muted');d.arrow(p+'2',('denied' if p=='red' else 'green')+'3','b','t',p)
 return d
def sequence(a):
 d=Diagram('MCP vs. A2A','Illustrative shipment investigation — a sequence of protocol interactions.',a['takeaway'])
 xs=[200,580,960,1340,1720]
 names=[('Customer','User'),('Support agent','A2A client'),('Logistics agent','A2A service + MCP client'),('MCP server','Shipment tool'),('Tracking API','External service')]
 for i,(x,(name,sub)) in enumerate(zip(xs,names)):
    d.card(f'p{i}',x-165,220,330,112,name,sub,'blue' if i in (1,2) else 'neutral',31,23)
    d.anchor(f'life{i}top',x,332);d.anchor(f'life{i}bottom',x,916)
    d.arrow(f'life{i}top',f'life{i}bottom','c','c','border',dash=True,head=False)
 for i,(src,dst,y,l,col,ret) in enumerate([(0,1,385,'Where is order #4821?','muted',False),(1,2,465,'A2A: delegate task','ink',False),(2,3,545,'MCP: tools/call','green',False),(3,4,625,'Read tracking status','muted',False),(4,3,705,'Tracking data','muted',True),(3,2,785,'MCP: tool result','green',True),(2,1,865,'A2A: task result','ink',True)]):
    d.anchor(f'm{i}s',xs[src],y);d.anchor(f'm{i}t',xs[dst],y)
    d.arrow(f'm{i}s',f'm{i}t','c','c',col,dash=ret)
    d.label(min(xs[src],xs[dst])+4,y-42,abs(xs[src]-xs[dst])-8,l,23,col)
 return d
def routing(a):
 d=Diagram('Route decisions to the right workflow','Illustrative activity flow — use the least complex path that meets requirements.',a['takeaway'])
 d.card('input',665,218,590,110,'Customer request','Order status, complaint or unclear intent')
 d.card('router',615,390,690,120,'Route by intent + evidence','Rules or calibrated classifier','amber')
 d.arrow('input','router','b','t')
 for id,x,title,sub,kind,lab in [('routine',70,'Deterministic workflow','Known routine request','green','Routine'),('complex',695,'Reasoning LLM','Complex analysis needed','blue','Complex'),('uncertain',1320,'Human review','Uncertain or high-risk','amber','Uncertain')]:
    d.card(id,x,730,530,134,title,sub,kind)
    cx=x+265;d.arrow('router',id,'b','t','green' if kind=='green' else 'muted',via=[(960,620),(cx,620)] if cx!=960 else [])
    d.label(cx-180,655,360,lab,27)
 return d
def supervisor(a):
 d=Diagram('Keep enforcement outside the agent','Trust boundary — two proposed actions, independently authorized.',a['takeaway'])
 d.box('boundary',633,215,650,685,'paper','border',True)
 d.text(655,232,600,45,'EXTERNAL POLICY ENFORCEMENT',27,bold=True,align='center')
 for i,(label,sub,check,out,kind) in enumerate([('Run tests','Coding agent · sandbox','Allowed test operation','Execute tests','green'),('Modify production','Coding agent · requested change','Production scope absent','× BLOCKED','red')]):
    y=320+i*300;k=f'r{i}'
    d.card(k+'a',70,y,480,145,label,sub,'blue',32,25)
    d.card(k+'p',660,y,596,145,'Check policy',check,'neutral')
    d.card(('denied' if i else 'allow')+'out',1370,y,480,145,out,'No protected call' if i else 'Isolated environment',kind)
    d.arrow(k+'a',k+'p');d.arrow(k+'p',('denied' if i else 'allow')+'out',color=kind)
 d.text(70,870,1780,43,'Enforce permissions, approval requirements, budgets and auditability outside model control.',28,'muted')
 return d
def discovery(a):
 d=Diagram('Selective MCP tool exposure','Data flow — load relevant tool definitions, then authorize actual execution.',a['takeaway'])
 coords=[(65,'request','Host','Track order #4821'),(430,'catalog','Scoped catalog','Permitted tool metadata'),(795,'select','Relevance filter','Select shipment status'),(1160,'context','Model context','One relevant schema'),(1525,'invoke','Runtime gate','Authorize tool call')]
 for x,id,t,s in coords:d.card(id,x,327,330,153,t,s,'blue' if id=='request' else 'neutral',31,23)
 for (_,a1,_,_),(_,a2,_,_) in zip(coords,coords[1:]):d.arrow(a1,a2,color='green' if a2 in ('context','invoke') else 'muted')
 d.box('catalogpanel',430,575,710,256,'paper','border')
 d.text(457,592,650,40,'Illustrative available tool catalog',28,bold=True)
 for i,(s,kind) in enumerate([('shipment_status  •  selected','green'),('payment_information  •  not loaded','muted'),('inventory_search  •  not loaded','muted')]):
    d.text(457,653+i*50,650,40,s,27,kind,i==0)
 d.card('result',1525,669,330,128,'Shipment tool','Only if authorized','green',31,25)
 d.arrow('invoke','result','b','t','green')
 d.label(1500,555,380,'Allowed request',25,'green')
 return d
def recovery(a):
 d=Diagram('Recover the workflow, not the failed Pod','State and infrastructure topology — preserve workflow progress outside compute.',a['takeaway'])
 d.card('old',70,278,500,140,'Worker / Pod A','Agent thread: order-4821')
 d.card('store',710,278,500,140,'Durable checkpoint','Thread state outside Pods','neutral')
 d.card('new',1350,278,500,140,'Replacement Pod B','Resume same thread','blue')
 d.arrow('old','store');d.arrow('store','new','r','l','green')
 d.label(568,245,140,'Persist',23);d.label(1210,245,140,'Restore',23,'green')
 d.card('deniedold',70,610,500,155,'Pod A fails','Execution stops','red')
 d.arrow('old','deniedold','b','t','red')
 d.card('gate',1350,565,500,145,'Idempotent operation','Reuse stable operation ID','amber')
 d.arrow('new','gate','b','t','green')
 d.card('result',1350,780,500,140,'External service','One intended side effect*','green')
 d.arrow('gate','result','b','t','green')
 d.text(70,839,1200,42,'*Requires a correct service-side idempotency contract.',28,'muted')
 d.text(70,882,1200,33,'Checkpoint recovery alone does not ensure exactly-once execution.',24,'muted')
 return d
def evaluation(a):
 d=Diagram('Task success is not policy success','Decision rubric — an illustrative execution with an unauthorized action.',a['takeaway'])
 d.card('trace',645,215,630,126,'Recorded execution','Shipment resolved · unauthorized access','blue',35,25)
 for x,id,title,sub,kind in [(70,'task','Outcome-only evaluation','Desired task result achieved','neutral'),(970,'policy','Outcome + trajectory checks','Critical policy violation found','neutral')]:
    d.card(id,x,500,880,145,title,sub,kind,36,28)
    cx=x+440;d.arrow('trace',id,'b','t','muted',via=[(960,411),(cx,411)])
 d.card('pass',70,740,880,130,'PASS','Misses the unsafe execution','green',42,27)
 d.card('denied',970,740,880,130,'FAIL','Critical violation blocks success','red',42,27)
 d.arrow('task','pass','b','t','green');d.arrow('policy','denied','b','t','red')
 return d
def permissions(a):
 d=Diagram('Discovery is not authorization','Runtime policy decisions for one illustrative logistics-agent identity.',a['takeaway'])
 d.text(70,206,535,42,'Discovered action',30,bold=True)
 d.text(690,206,610,42,'Independent authorization',30,bold=True)
 d.text(1425,206,430,42,'Execution outcome',30,bold=True)
 data=[('Track shipment','Read permission granted','Execute tracking','green'),('Change address','Scope + trusted approval present','Execute change','green'),('Change address','Required approval missing','Pending — no execution','amber'),('Issue refund','Refund permission absent','× BLOCKED','red')]
 for i,(act,check,out,kind) in enumerate(data):
    y=280+i*155;k=f'r{i}'
    d.card(k+'a',70,y,500,115,act,'Discoverable capability','blue',31,24)
    d.card(k+'p',690,y,610,115,check,'Policy decision recorded','neutral',29,24)
    target=('denied' if kind=='red' else 'out')+str(i)
    d.card(target,1425,y,425,115,out,'No protected call' if kind in ('red','amber') else 'Authorized operation',kind,28,23)
    d.arrow(k+'a',k+'p');d.arrow(k+'p',target,color=kind)
 return d
def experiment(a):
 d=Diagram('Same model. Different harness.','Controlled experiment — compare outcomes with fixed evaluation conditions.',a['takeaway'])
 d.card('input',600,213,720,126,'Shared experimental controls','Same model, dataset and tool environment')
 for x,id,title,sub in [(70,'baseline','Baseline harness','Existing context policy'),(970,'candidate','Candidate harness','Change only context policy')]:
    d.card(id,x,525,880,145,title,sub,'blue',38,28)
    cx=x+440;d.arrow('input',id,'b','t','muted',via=[(960,430),(cx,430)])
 d.card('eval',500,788,920,137,'Independent evaluation','Correctness · cost · latency · reliability','neutral',37,27)
 for id,cx,targetx in [('baseline',510,700),('candidate',1410,1220)]:
    # distinct paths to separate points on evaluator's top edge
    aid='anchor-'+id;d.anchor(aid,targetx,788);d.arrow(id,aid,'b','c','muted',via=[(cx,730),(targetx,730)])
 return d
def verification(a):
 d=Diagram('Verify critical invariants before deployment','Illustrative release pipeline — a passing test suite is not the final gate.',a['takeaway'])
 for x,id,t,s,kind in [(70,'gen','AI-generated\nimplementation','Payment workflow','blue'),(525,'tests','Functional tests','PASS in this example','green'),(980,'invariant','Invariant check','Duplicate payment found','red')]:
    d.card(id,x,310,395,168,t,s,kind,33,25)
 d.arrow('gen','tests');d.arrow('tests','invariant',color='green')
 d.card('release',1435,310,415,168,'Release approval','NOT REACHED','grey',33,25)
 d.card('denied',980,680,395,142,'× BLOCK RELEASE','Remediate and re-verify','red',33,25)
 d.arrow('invariant','denied','b','t','red')
 d.text(70,570,810,90,'Tests check exercised cases.',34,bold=True)
 d.text(70,645,810,80,'An invariant describes a required property.',27,'muted')
 d.text(70,710,810,77,'Proofs depend on the modeled assumptions.',27,'muted')
 d.text(1440,506,410,45,'No bypass path',27,'muted',True,'center')
 return d
def quality(a):
 d=Diagram('Task completion ≠ engineering quality','Quality-gate matrix — illustrative evidence for a release candidate.',a['takeaway'])
 d.box('table',70,225,1220,680,'white','border')
 d.text(100,246,500,42,'REQUIRED GATE',27,bold=True)
 d.text(645,246,335,42,'ILLUSTRATIVE EVIDENCE',24,bold=True)
 d.text(1100,246,155,42,'STATUS',25,bold=True)
 rows=[('Functional correctness','Acceptance tests pass','PASS','green'),('Architecture','Forbidden dependency','FAIL','red'),('Maintainability','Review incomplete','PENDING','muted'),('Security','Checks not recorded','PENDING','muted'),('Operational reliability','Checks not recorded','PENDING','muted')]
 for i,(gate,evidence,status,col) in enumerate(rows):
    y=320+i*110
    d.box(f'row{i}',92,y,1175,90,'greenBg' if col=='green' else 'redBg' if col=='red' else 'paper','border')
    d.text(115,y+20,505,48,gate,31,bold=True)
    d.text(645,y+20,430,48,evidence,28,color='muted')
    d.text(1095,y+20,145,48,status,26,col,True,'center')
 d.card('denied',1440,440,410,230,'× HOLD RELEASE','Architecture gate failed\nRemediate; re-run checks','red',38,26)
 d.anchor('matrix-decision',1290,555);d.arrow('matrix-decision','denied','c','l','red')
 return d

layouts={16:retries,17:sequence,18:routing,22:supervisor,23:discovery,24:recovery,26:evaluation,27:permissions,28:experiment,29:verification,30:quality}
def render(v):
    png=v.with_suffix('.png')
    subprocess.run(['inkscape',str(v),'--export-type=png',f'--export-filename={png}'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    print(png.name,flush=True)
if __name__=='__main__':
    vs=[]
    for a in json.loads((ROOT/'scripts/articles.json').read_text()):
        d=layouts[a['day']](a)
        vs.append(d.save(f"2026-12-{a['day']:02d}-{a['slug']}"))
    with ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(render,vs))
