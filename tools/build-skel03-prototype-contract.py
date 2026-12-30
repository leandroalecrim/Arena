"""Compile three SKEL03 RAM cases from existing inventory/cache; no game writes."""
from pathlib import Path
import json, hashlib, subprocess
from PIL import Image
R=Path(__file__).resolve().parents[1]
C=Path(subprocess.check_output(['git','rev-parse','--path-format=absolute','--git-common-dir'],cwd=R,text=True).strip()).parent
read=lambda p:json.loads(p.read_text(encoding='utf8'))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
asset='art/candidates/stonekeep-skel03-v01/skel03-head-west.png'
assert sha(R/asset)=='29daa69c7dd4d638b686796cf127a8efec99c32ab13425efc63e3e2b975c7aa5'
assert Image.open(R/asset).size==(96,96)
m=read(R/'data/Map015.json');layers=read(C/'tmp/stonekeep-review/39699021-layers.json')
family=next(f for f in read(R/'doc/evidencias/stonekeep-revisao-residual/revisao.json')['families']if f['resource']=='SKEL03.IMG')
assert len(family['positions'])==9
for p in family['positions']:
 ox,oy=p['original'];assert p['map015']==[3+3*(89-ox),3+3*oy] and p['flat']==45 and layers['MAP1'][oy][ox]==0x802d
cases=[]
for i,(original,reason) in enumerate([([38,10],'Open floor from original inventory'),([12,28],'North/west walls'),([25,57],'Three-tile corridor;torch846 at195,177;doors north')]):
 p=next(p for p in family['positions']if p['original']==original);x,y=p['map015'];cells=[[x,y],[x+1,y]]
 assert all(m['data'][(5*m['height']+b)*m['width']+a]==4 for a,b in cells)
 assert not any(e and [e['x'],e['y']]in cells for e in m['events'])
 eid=len(m['events'])+i
 cases.append({'id':'skel03.technical.'+'.'.join(map(str,original)),'original':original,'logical':[x,y],'reason':reason,'visualCells':cells,'eventCells':[[x,y]],'eventIds':[eid],'visualEventId':eid,'blockedCells':[],
 'nearbyEvents':[{'id':e['id'],'name':e['name'],'position':[e['x'],e['y']]}for e in m['events']if e and abs(e['x']-x)<5 and abs(e['y']-y)<4]})
c={'schemaVersion':1,'kind':'SKEL03','approvedCommit':'d7c65bb0bf0e357bb9eaaa6edba87337db81525a','imageApprovedByOwner':True,'contractApproved':False,'approvedAsset':asset,'approvedSha256':sha(R/asset),'baseDevelop':'d543449085c291de6ef8005e7c9e4397e0b72050','sourceMapId':15,'sourceEventSlots':len(m['events']),'sourceMapSha256':sha(R/'data/Map015.json'),'sourceLayersCacheSha256':sha(C/'tmp/stonekeep-review/39699021-layers.json'),'image':{'cell':[96,96],'canvasAnchor':[48,96],'visibleSupportY':94,'alphaBBox':[8,60,88,94],'renderOffset':[24,0],'worldAnchor':'(48*(x+1),48*(y+1))','canvasOrigin':'(48*x,48*(y-1))','scale':1},'physical':{'blockedCells':[],'priority':0,'through':True,'interaction':False,'visualOccupancyRelative':[[0,0],[1,0]],'status':'Passable ground prop adaptation under evaluation; not original physics proof'},'notEvaluated':[p for p in family['positions']if p['original']not in [v['original']for v in cases]],'torch':{'original':[25,58],'logical':[195,177],'eventId':846,'frame':[64,96],'alphaBBox':list(Image.open(R/'img/characters/!$Arena_Fang_torch_V02.png').convert('RGBA').crop((0,0,64,96)).getbbox())},'reuse':{'infrastructure':'SKEL01 prototyped1bf103 (TABLE3 infrastructure99f23ab): loopback injection, map RAM, native events and existing ArenaContinuation/DebugHub; tools only','changes':'One below-character through event per prop, full96x96 frame, offset24,0; no physical repair for passable props'},'cases':cases}
p=R/'doc/prototipos/STONEKEEP_SKEL03_PROTO.json';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(c,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print('9 original positions confirmed;3 RAM cases; temporary events',len(m['events']),'-',len(m['events'])+2)
