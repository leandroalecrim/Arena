"""Five TABLE3 placements for the existing RAM-lab pattern. No game-data writes."""
from pathlib import Path
from PIL import Image
import json, hashlib, os
R=Path(__file__).resolve().parents[1]
C=Path(os.environ.get('ARENA_REFERENCE_ROOT',str(R.parent.parent/'Arena')))
read=lambda p:json.loads(p.read_text(encoding='utf8'))
asset='art/candidates/stonekeep-table3-v01/table3-ew.png'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(R/asset)=='0e585fab732f80e7c857c193c40bfa95532f6570e8b8ab13310cd6c5545e4974'
assert Image.open(R/asset).size==(144,96)
m=read(R/'data/Map015.json');assert len(m['events'])==924
family=next(f for f in read(R/'doc/evidencias/stonekeep-revisao-residual/revisao.json')['families'] if f['resource']=='TABLE3.IMG')
layers=read(C/'tmp/stonekeep-review/39699021-layers.json')
flags=read(R/'data/Tilesets.json')[m['tilesetId']]['flags']
def passable(x,y):
 for bit in [1,2,4,8]:
  for z in [3,2,1,0]:
   f=flags[m['data'][(z*m['height']+y)*m['width']+x]]
   if f&16:continue
   if f&bit:return False
   break
 return True
cases=[]
for i,p in enumerate(family['positions']):
 ox,oy=p['original'];x,y=p['map015'];assert [x,y]==[3+3*(89-ox),3+3*oy]
 assert layers['MAP1'][oy][ox]==0x802f and p['flat']==47
 cells=[[x-1,y],[x,y],[x+1,y]]
 for a,b in cells:
  assert m['data'][(5*m['height']+b)*m['width']+a]==4 and passable(a,b)
  assert not any(e and [e['x'],e['y']]==[a,b]for e in m['events'])
 ids=list(range(924+i*3,927+i*3))
 cases.append({'id':f'table3.technical.{ox}.{oy}','label':f'TABLE3 MIF({ox},{oy})','original':[ox,oy],'logical':[x,y],
  'eventIds':ids,'visualEventId':ids[1],'blockedCells':cells,
  'perimeter':[[a,b]for b in range(y-1,y+2)for a in range(x-2,x+3)if b in [y-1,y+1]or a in [x-2,x+2]],
  'regions5x3':[[m['data'][(5*m['height']+b)*m['width']+a]for a in range(x-2,x+3)]for b in range(y-1,y+2)],
  'nearbyEvents': [{'id':e['id'],'position':[e['x'],e['y']],'note':e['note']}for e in m['events']if e and abs(e['x']-x)<=4 and abs(e['y']-y)<=3]})
assert len(cases)==5
c={'schemaVersion':1,'kind':'TABLE3','approvedCommit':'8a808481998227d85b3487c8d21c13049c77cfe3','approvedAsset':asset,
 'approvedSha256':sha(R/asset),'baseDevelop':'459ab1674a27c5eed96c5fc18fa26956954955f4','sourceMapId':15,'sourceEventSlots':924,
 'sourceMapSha256':sha(R/'data/Map015.json'),'sourceLayersCacheSha256':sha(C/'tmp/stonekeep-review/39699021-layers.json'),
 'sourceResource':'STKEEP1 flat47 / TABLE3.IMG / MAP1 0x802f; cached layers reused, no new extraction',
 'projection':'MV=(3+3*(89-MIFx),3+3*MIFy); original X reflected',
 'image':{'cell':[144,96],'canvasAnchor':[72,96],'visibleSupportY':94,'alphaBBox':[16,44,128,94],
 'carrier':'Centre tile(x,y), middle event ID','renderOffset':[0,0],'worldCanvasOrigin':'(48*(x-1),48*(y-1))',
 'worldAnchor':'(48*(x+0.5),48*(y+1))','frame':'Original approved single PNG, native scale1; prototype-only frame selection, no pixel export/sheet'},
 'physical':{'cellsRelative':[[-1,0],[0,0],[1,0]],'rectLocal':[0,48,144,48],'priority':1,'through':False,'interaction':False,
 'status':'3x1 proposed, not owner approved; explicit tabletop-volume grid model, not alpha-derived'},
 'reuse':{'sourcePrototype':'fb5a632e0d96892a545e41b201ef18ea3b4565a9','components':'Loopback HTML injection, RAM map clone, native event colliders, existing ArenaDebugHub/ArenaContinuation and safe hydration/repair pattern; generalized tools-only adapter',
 'TABLE1':'Active96x96 consumer and all32placements unchanged; no prototype2x1 contract copied'},
 'retention':{'worktree':'One evaluation checkout, keep pending contract assessment','output':'doc/evidencias/stonekeep-table3-prototipo, selected native captures/results retained',
 'temporary':'Browser contexts/server live only during test; disposed in finally. No per-case checkout, duplicated extraction or persistent profile'},'cases':cases}
p=R/'doc/prototipos/STONEKEEP_TABLE3_PROTO.json';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(c,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print('Five source-confirmed RAM cases; source map/asset preserved; temporary IDs924–938.')
