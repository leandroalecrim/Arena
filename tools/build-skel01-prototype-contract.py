"""Compile four SKEL01 RAM cases from existing inventory/cache; no game writes."""
from pathlib import Path
import json, hashlib, subprocess
from PIL import Image
R=Path(__file__).resolve().parents[1]
C=Path(subprocess.check_output(['git','rev-parse','--path-format=absolute','--git-common-dir'],cwd=R,text=True).strip()).parent
read=lambda p:json.loads(p.read_text(encoding='utf8'))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
asset='art/candidates/stonekeep-skel01-v01/skel01-head-east.png'
assert sha(R/asset)=='56b43ae4109246a45fb1867d4b9fb8d7b43bf21e6748d835208a12678c4e75bb'
assert Image.open(R/asset).size==(96,96)
m=read(R/'data/Map015.json');layers=read(C/'tmp/stonekeep-review/39699021-layers.json')
family=next(f for f in read(R/'doc/evidencias/stonekeep-revisao-residual/revisao.json')['families']if f['resource']=='SKEL01.IMG')
assert len(family['positions'])==10
for p in family['positions']:
 ox,oy=p['original'];assert p['map015']==[3+3*(89-ox),3+3*oy] and p['flat']==44 and layers['MAP1'][oy][ox]==0x802c
cases=[]
for i,(original,reason) in enumerate([([39,18],'Open floor control from actual inventory'),([6,22],'East wall/limited corridor'),([12,6],'Treasure838 and baggage857 nearby'),([21,30],'Approach to door MIF20,31')]):
 p=next(p for p in family['positions']if p['original']==original);x,y=p['map015'];cells=[[x,y],[x+1,y]]
 assert all(m['data'][(5*m['height']+b)*m['width']+a]==4 for a,b in cells)
 assert not any(e and [e['x'],e['y']]in cells for e in m['events'])
 eid=len(m['events'])+i
 cases.append({'id':'skel01.technical.'+'.'.join(map(str,original)),'original':original,'logical':[x,y],'reason':reason,'visualCells':cells,'eventCells':[[x,y]],'eventIds':[eid],'visualEventId':eid,'blockedCells':[],
 'nearbyEvents':[{'id':e['id'],'name':e['name'],'position':[e['x'],e['y']]}for e in m['events']if e and abs(e['x']-x)<5 and abs(e['y']-y)<4]})
c={'schemaVersion':1,'kind':'SKEL01','approvedCommit':'6ec03361059e49d76de9ebedacd00bd1cd46be6c','imageApprovedByOwner':True,'contractApproved':False,'approvedAsset':asset,'approvedSha256':sha(R/asset),'baseDevelop':'33c879cb15ff7067d4a27d202137baa0ae936efb','sourceMapId':15,'sourceEventSlots':len(m['events']),'sourceMapSha256':sha(R/'data/Map015.json'),'sourceLayersCacheSha256':sha(C/'tmp/stonekeep-review/39699021-layers.json'),'image':{'cell':[96,96],'canvasAnchor':[48,96],'visibleSupportY':94,'renderOffset':[24,0],'worldAnchor':'(48*(x+1),48*(y+1))','canvasOrigin':'(48*x,48*(y-1))','scale':1},'physical':{'blockedCells':[],'priority':0,'through':True,'interaction':False,'visualOccupancyRelative':[[0,0],[1,0]],'status':'Passable ground prop adaptation under evaluation; not original physics proof'},'reuse':{'infrastructure':'TABLE3 prototype99f23ab: loopback injection, map RAM, native events and existing ArenaContinuation/DebugHub; tools only','changes':'One below-character through event per prop, full96x96 frame, offset24,0; no physical repair for passable props'},'cases':cases}
p=R/'doc/prototipos/STONEKEEP_SKEL01_PROTO.json';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(c,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print('10 original positions confirmed;4 RAM cases; temporary events',len(m['events']),'-',len(m['events'])+3)
