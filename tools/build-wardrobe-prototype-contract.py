"""WARDROBE RAM contract, five selected cases; reads existing reference cache only."""
from pathlib import Path
import json,hashlib,subprocess,os
from PIL import Image
R=Path(__file__).resolve().parents[1]
common=Path(subprocess.check_output(['git','rev-parse','--path-format=absolute','--git-common-dir'],cwd=R,text=True).strip())
C=Path(os.environ.get('ARENA_REFERENCE_ROOT',str(common.parent)))
read=lambda p:json.loads(p.read_text(encoding='utf8'));sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
m=read(R/'data/Map015.json');assert len(m['events'])==939
asset='art/candidates/stonekeep-wardrobe-v01/wardrobe-south.png';assert sha(R/asset)=='1fbcb760d85ca0a9f8640eedc1769ed34f53c1492e267fb0e786d68c0a8c8954' and Image.open(R/asset).size==(144,144)
sources=read(R/'doc/arte/stonekeep-wardrobe-v01/sources.json');layers_path=C/'tmp/stonekeep-review/39699021-layers.json';layers=read(layers_path)
for s in sources['positions']:
 ox,oy=s['original'];assert s['map015']==[3+3*(89-ox),3+3*oy] and layers['MAP1'][oy][ox]==0x8030
assert len(sources['positions'])==14
specs=[(None,[155,197],'Livre / técnico','Open floor control; no original wardrobe claimed',[155,196]),([58,16],[96,51],'MIF(58,16)','North/west wall corner, one free side for contour',[96,52]),([49,11],[123,36],'MIF(49,11)','Three-wide niche near second wardrobe MIF(51,11), existing wall between them',[123,37]),([51,11],[117,36],'MIF(51,11)','Neighbour control, 6tiles between centres and existing separating wall',[117,37]),([48,23],[126,72],'MIF(48,23)','Three-wide dead end south of treasure823; possible visual cover of approach',[126,71])]
flags=read(R/'data/Tilesets.json')[m['tilesetId']]['flags'];w=m['width'];h=m['height'];reg=lambda x,y:m['data'][(5*h+y)*w+x]
def floor(x,y):
 if reg(x,y)!=4:return False
 for bit in [1,2,4,8]:
  for z in [3,2,1,0]:
   f=flags[m['data'][(z*h+y)*w+x]]
   if f&16:continue
   if f&bit:return False
   break
 return True
cases=[]
for i,(original,logical,label,reason,arrival)in enumerate(specs):
 x,y=logical
 if original:assert next(s['map015']for s in sources['positions']if s['original']==original)==logical
 cells=[[x-1,y],[x,y],[x+1,y]]
 for a,b in cells:assert floor(a,b) and not any(e and [e['x'],e['y']]==[a,b]for e in m['events'])
 assert floor(*arrival)
 ids=list(range(939+i*3,942+i*3))
 cases.append({'id':'wardrobe.technical.'+str(i),'original':original,'logical':logical,'label':label,'selectionReason':reason,'arrival':arrival,'eventIds':ids,'visualEventId':ids[1],'blockedCells':cells,'perimeter':[[a,b]for b in range(y-1,y+2)for a in range(x-2,x+3)if b in [y-1,y+1]or a in [x-2,x+2]],'targetPOIs':[823]if original==[48,23]else [],'nearbyEvents':[{'id':e['id'],'position':[e['x'],e['y']],'note':e['note']}for e in m['events']if e and abs(e['x']-x)<=4 and abs(e['y']-y)<=4]})
c={'schemaVersion':1,'kind':'WARDROBE','baseDevelop':'33c879cb15ff7067d4a27d202137baa0ae936efb','approvedCommit':'a2314e605bb7aec222f7bc8bee1e6dc13bfde8c2','approvedAsset':asset,'approvedSha256':sha(R/asset),'sourceMapId':15,'sourceEventSlots':939,'sourceMapSha256':sha(R/'data/Map015.json'),'sourceLayersCacheSha256':sha(layers_path),'sourceResource':'WARDROBE.IMG / STKEEP1 flat48 / MAP1 0x8030;14existing inventory entries; no new extraction','originalsConsulted':sources['positions'],'image':{'cell':[144,144],'canvasAnchor':[72,144],'visibleSupportY':142,'alphaBBox':[19,18,124,142],'renderOffset':[0,0],'front':'south','worldCanvasOrigin':'(48*(x-1),48*(y-2))','frame':'Approved original PNG, unmodified native scale1'},'physical':{'cellsRelative':[[-1,0],[0,0],[1,0]],'rectLocal':[0,96,144,48],'priority':1,'through':False,'interaction':False,'status':'proposed only; independent cabinet-volume model, not alpha-derived or blanket TABLE3 inheritance'},'cases':cases,'reuse':{'source':'99f23ab100551def1f2425f07f930190f6756f8f','server':'same loopback injection and existing ArenaDebugHub/ArenaContinuation session','adapterChanges':'contract-selected arrival/labels, frame144x144, safe repair destination connected to arrival; tools-only','activeObjects':'TABLE1, TABLE3 and all55 props unchanged'},'retention':{'worktree':'Keep single proposal checkout pending contract evaluation','output':'doc/evidencias/stonekeep-wardrobe-prototipo selected captures/results','temporary':'tmp/stonekeep-wardrobe-prototipo checkpoints until completion/diagnosis; no duplicate original caches; browser/context/server disposed in finally'}}
c['reviewV02']={'baseline':'974e971460a26002596ca008780e49142fc51677','physicalMaskChanged':False,'unsupportedAlternatives':'No narrower mask or extra depth has a physical justification; not instantiated just to improve connectivity counts'}
c['occlusion']={'enabled':True,'spriteOpacity':128,'normalOpacity':255,'alphaThreshold':32,'minimumEntryPixels':16,'entryFrames':3,'exit':'immediate if no pixel intersection or actor is no longer behind','state':'WeakMap per Sprite_Character, never Game_Event/save','scope':'Only virtual WARDROBE props during this technical RAM session'}
p=R/'doc/prototipos/STONEKEEP_WARDROBE_PROTO.json';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(c,ensure_ascii=False,indent=2)+'\n',encoding='utf8');print('Five RAM cases,4original+1open control;15cells; IDs939–953; no source map changes')
