"""Technical export/reference boards for one generated SKEL03; no active writes."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,struct,subprocess,os
R=Path(__file__).resolve().parents[1]
C=Path(subprocess.check_output(['git','rev-parse','--path-format=absolute','--git-common-dir'],cwd=R,text=True).strip()).parent
REF=Path(os.environ.get('ARENA_SKEL_REFERENCE_ROOT',str(R.parent/'m02-stonekeep-skel01-amostra')))
ORIG=Path(os.environ.get('ARENA_ORIGINAL','D:/SteamLibrary/steamapps/common/The Elder Scrolls Arena/ARENA'))
O=R/'doc/arte/stonekeep-skel03-v01';A=R/'art/candidates/stonekeep-skel03-v01';T=R/'tmp/stonekeep-skel03'
for p in [O,A,T]:p.mkdir(parents=True,exist_ok=True)
read=lambda p:json.loads(p.read_text(encoding='utf8'));sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def js(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
reference=REF/'tmp/stonekeep-skel01/SKEL03.IMG.png';assert sha(reference)=='0628bbf8ccaca479702c565b991c82e315959443b13ead75cdd9a010f49055cd'
ref=Image.open(reference).convert('RGBA');assert ref.size==(94,42)
index=C/'tmp/original-review/index.json';rec=next(v for v in read(index)if v['name']=='SKEL03.IMG')
archive=(ORIG/'GLOBAL.BSA').read_bytes();raw=archive[rec['offset']:rec['offset']+rec['size']]
rawsha=hashlib.sha256(raw).hexdigest();assert rawsha=='58f890086d4c6a8b90cd64634d5fbadede956af535b55010946337631c56d874'
assert struct.unpack('<6H',raw[:12])==(128,88,94,42,0,3948)
inf=C/'tmp/stonekeep-review/STKEEP1-decoded.txt';registry=[]
for line in inf.read_text(encoding='utf8').split('@FLATS',1)[1].split('@TEXT',1)[0].splitlines()[1:]:
 q=line.strip()
 if q and not q.startswith((';','*','@')):registry.append(q.split()[0].upper().lstrip('-'))
assert registry[45]=='SKEL03.IMG'
layers_path=C/'tmp/stonekeep-review/39699021-layers.json';layers=read(layers_path)
family=next(f for f in read(R/'doc/evidencias/stonekeep-revisao-residual/revisao.json')['families']if f['resource']=='SKEL03.IMG');assert len(family['positions'])==9
positions=[]
for p in family['positions']:
 x,y=p['original'];assert p['flat']==45 and p['map015']==[3+3*(89-x),3+3*y] and layers['MAP1'][y][x]==0x802d
 positions.append({'original':[x,y],'map015':p['map015'],'flat':45,'map1':'0x802d','flor':hex(layers['FLOR'][y][x]),'status':'inventory confirmation only; no route or placement inspection'})
skel01_path=R/'img/characters/!Arena_Stonekeep_Skel01_V01.png';skel01=Image.open(skel01_path).convert('RGBA');assert sha(skel01_path)=='56b43ae4109246a45fb1867d4b9fb8d7b43bf21e6748d835208a12678c4e75bb'
enemy_path=R/'img/enemies/Arena_Combat_skeleton_v01.png';enemy=Image.open(enemy_path).convert('RGBA').crop((960,384,1152,512));eb=enemy.getbbox();assert eb==(52,95,140,120);enemy=enemy.crop(eb)
bones_path=R/'img/pictures/Arena_M03_Circulation_V01.png';bones=Image.open(bones_path).convert('RGBA').crop((96,0,192,96))
master_path=R/'art/masters/stonekeep-skel03-v01/skel03-source.png';master=Image.open(master_path).convert('RGBA');assert master.getchannel('A').getextrema()==(0,255)
bb=master.getchannel('A').point(lambda a:255 if a>8 else 0).getbbox();crop=(bb[0]-2,bb[1]-2,bb[2]+2,bb[3]+2)
assert min(crop)>0 and crop[2]<master.width and crop[3]<master.height
im=master.crop(crop);scale=min(80/im.width,44/im.height);size=(round(im.width*scale),round(im.height*scale));small=im.convert('RGBa').resize(size,Image.Resampling.LANCZOS).convert('RGBA')
cell=Image.new('RGBA',(96,96));at=((96-size[0])//2,94-size[1]);cell.alpha_composite(small,at);candidate=A/'skel03-head-west.png';cell.save(candidate);bbox=cell.getbbox()
assert bbox[0]>0 and bbox[2]<96 and bbox[1]>=48 and bbox[3]==94
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',16);sf=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',13)
def comparison(original):
 b=Image.new('RGBA',(1400,660),'#263039');d=ImageDraw.Draw(b);d.text((16,12),'SKEL03 / PRANCHA COMPARATIVA — candidata pendente, sem aplicação funcional',font=font,fill='white')
 entries=[('Original SKEL03 /94×42',ref if original else None,['Crânio oeste, eixo corporal oblíquo,','pernas desencontradas menos recolhidas.','Original omitido do Git; leitura em tmp.']),('SKEL01 ativa e aprovada',skel01,['Crânio leste; pernas mais recolhidas.','Espelhar não resolve a pose.','Contrato aprovado não se transmite.']),('Inimigo / derrota final',enemy,['Ativo, câmera lateral de combate;','silhueta baixa e membros sobrepostos.','Aprovação não cobre este adereço.']),('Ossos soltos / M03',bones,['Ativos em amostra técnica;','avaliação visual adiada. Sem corpo','articulado equivalente a SKEL03.']),('Candidata SKEL03 /96×96',cell,['Pintura nova, mesma direção de arte,','pose distinta, crânio a oeste.','Sem equipamento/sangue acrescentado.'])]
 for i,(label,image,notes)in enumerate(entries):
  x=i*280+8;d.text((x,58),label,font=sf,fill='#eddbb8');d.text((x,211),'1:1 acima /2× abaixo (nearest)',font=sf,fill='#bdcad4')
  if image is not None:
   b.alpha_composite(image,(x+(264-image.width)//2,85));large=image.resize((image.width*2,image.height*2),Image.Resampling.NEAREST);b.alpha_composite(large,(x+(264-large.width)//2,248))
  else:d.text((x,110),'Referência original somente em tmp.',font=sf,fill='white')
  for j,t in enumerate(notes):d.text((x,522+j*24),t,font=sf,fill='white')
 return b.convert('RGB')
comparison(True).save(T/'comparacao-original.png');comparison(False).save(O/'comparacao.png')
floor_path=R/'doc/evidencias/stonekeep-table1-campanha/mif26-34-sul.png';floor_rect=(480,288,768,480);floor=Image.open(floor_path).convert('RGBA').crop(floor_rect)
hero_path=R/'img/characters/$Arena_breton_female_r02.png';sheet=Image.open(hero_path).convert('RGBA');cw,ch=sheet.width//3,sheet.height//4;hero=sheet.crop((cw,0,cw*2,ch));hb=hero.getbbox();hero_at=(216-cw//2,142-hb[3])
context=floor.copy();context.alpha_composite(cell,(48,48));context.alpha_composite(hero,hero_at)
b=Image.new('RGBA',(960,710),'#263039');d=ImageDraw.Draw(b);d.text((18,12),'PREVIEW / MONTAGEM ISOLADA — não é adereço ou cadáver funcional em execução',font=font,fill='white')
d.text((24,50),'1:1 / piso e personagem ativos',font=sf,fill='#eddbb8');b.alpha_composite(context,(24,74));d.text((344,50),'Mesma montagem ampliada 2× (nearest)',font=sf,fill='#eddbb8');b.alpha_composite(context.resize((576,384),Image.Resampling.NEAREST),(344,74))
d.text((24,300),'Alfa / 1:1',font=sf,fill='white');d.rectangle((24,330,119,425),fill='#dfdcd1');b.alpha_composite(cell,(24,330))
d.text((160,300),'SKEL01 aprovada /1:1',font=sf,fill='white');b.alpha_composite(skel01,(160,330))
for i,t in enumerate([f'Canvas 96×96 / extensão alfa {bbox[2]-bbox[0]}×{bbox[3]-bbox[1]} / crânio oeste, pés a sudeste','Âncora proposta (48,96), limite inferior y94 / nenhuma colisão implementada','Plano visual proposto 2×1, transitável: requer avaliação própria, sem aprovação herdada.','Imagem/escala/ancoragem/trânsito e nove colocações ainda não aprovados.','Sem alterações de SKEL01, DEADBODY, eventos, recompensas ou sistema de cadáveres.']):d.text((24,520+i*29),t,font=sf,fill='white')
b.convert('RGB').save(O/'preview.png')
sources={'original':{'resource':'SKEL03.IMG','record':rec,'header':[128,88,94,42,0,3948],'rawSha256':rawsha,'headerOffsetsNotMifCoordinates':True,'reusedExtraction':str(reference),'reusedExtractionSha256':sha(reference),'originalPixelsOnlyIgnoredTmp':True},'generationReferences':[{'file':str(REF/'tmp/stonekeep-skel01/SKEL03.IMG-5x.png'),'sha256':sha(REF/'tmp/stonekeep-skel01/SKEL03.IMG-5x.png'),'role':'Original layout, nearest5x reference only'},{'file':str(REF/'art/masters/stonekeep-skel01-v01/skel01-source.png'),'sha256':sha(REF/'art/masters/stonekeep-skel01-v01/skel01-source.png'),'role':'Approved SKEL01 painting finish only; sample6ec0336'}],'archiveSha256':hashlib.sha256(archive).hexdigest(),'paletteSha256':sha(ORIG/'PAL.COL'),'mifSha256':sha(ORIG/'39699021.MIF'),'infCacheSha256':sha(inf),'layersCacheSha256':sha(layers_path),'indexSha256':sha(index),'existingDecoder':str(C/'tmp/original-review/decode-consult.py'),'existingDecoderSha256':sha(C/'tmp/original-review/decode-consult.py'),'positions':positions,'reuse':[{'file':str(skel01_path.relative_to(R)),'sha256':sha(skel01_path),'state':'Image/contract approved and ten occurrences integrated; manual campaign evaluation deferred','decision':'Different folded-leg pose and skull orientation; mirrored reuse rejected; painted finish reference only'},{'file':str(enemy_path.relative_to(R)),'sha256':sha(enemy_path),'frame':[960,384,192,128],'tightCrop':list(eb),'state':'Active combat enemy; no inherited decorative approval','decision':'Battle camera/flat collapsed silhouette, not SKEL03 layout'},{'file':str(bones_path.relative_to(R)),'sha256':sha(bones_path),'rect':[96,0,96,96],'state':'Active technical M03 samples; visual evaluation deferred','decision':'Separate bones, not articulated original pose'}],'limitations':['Tiny original pixels do not establish all occluded joints/finger details','Generated anatomical connection details are artistic interpretation, not original gameplay evidence','Original physics not observed; proposed transitability not inherited from SKEL01']};js(O/'sources.json',sources)
manifest={'baseDevelop':'d543449085c291de6ef8005e7c9e4397e0b72050','status':'One candidate awaiting visual and physical evaluation','generation':'Native image_gen, one call; no new variants','serviceOriginal':'C:/Users/hplea/.codex/generated_images/01a174c8-fc02-7100-bd7c-ad4775302730/exec-b0fc3ccd-ec14-44ae-b11a-e2133648f2a6.png','master':{'file':str(master_path.relative_to(R)),'size':list(master.size),'alphaAbove8BBox':list(bb),'crop':list(crop),'sha256':sha(master_path)},'candidate':{'file':str(candidate.relative_to(R)),'canvas':[96,96],'sizeAfterUniformFit':list(size),'placement':list(at),'alphaBBox':list(bbox),'occupiedSize':[bbox[2]-bbox[0],bbox[3]-bbox[1]],'anchorProposed':[48,96],'lowerVisibleEdgeY':94,'orientation':'Skull west/upper-left, legs extending southeast; diagonal body pose within orthogonal horizontal ground plane','sha256':sha(candidate),'transform':'Alpha>8 bounds +2px margin, premultiplied-alpha Lanczos uniform scale; no mirroring, rotation, recolouring or procedural bone painting'},'physicalProposal':{'approved':False,'implemented':False,'visualRectLocal':[0,48,96,48],'blockedCells':[],'type':'Flat/passable ground prop2x1; explicit proposal, not alpha-derived or inherited approval','mountHypothesis':'West logical tile(x,y), visual offset24,0; no event registered'},'preview':{'type':'Static montage1:1 and2x nearest, not game execution','floorFile':str(floor_path.relative_to(R)),'floorCrop':list(floor_rect),'heroFile':str(hero_path.relative_to(R)),'heroFrame':[cw,0,cw,ch],'heroPlacement':list(hero_at),'candidatePlacement':[48,48]},'retention':{'worktree':'One proposal checkout retained pending evaluation','reusedReferences':str(REF/'tmp/stonekeep-skel01')+';protected dependency, no cache duplicated','localTemporary':'tmp/stonekeep-skel03: original comparison and enemy review crop; ignored, retain for assessment','master':'Service original retained, selected master copied into art/; no cleanup'},'producer':{'file':'tools/prepare-stonekeep-skel03-sample.py','sha256':sha(Path(__file__))},'filesSha256':{str(p.relative_to(R)):sha(p)for p in [master_path,candidate,O/'prompts.json',O/'sources.json',O/'comparacao.png',O/'preview.png']}};js(O/'manifest.json',manifest)
assert not subprocess.check_output(['git','diff','--name-only',manifest['baseDevelop'],'--','data','js','img','audio','.github','index.html','doc/mapas'],cwd=R,text=True).strip()
assert subprocess.check_output(['git','check-ignore','tmp/stonekeep-skel03/comparacao-original.png'],cwd=R,text=True).strip()
assert len(list(A.glob('*.png')))==1
js(O/'validacao.json',{'candidateCount':1,'canvas':[96,96],'alphaExtrema':list(cell.getchannel('A').getextrema()),'alphaBBox':list(bbox),'transparentMargins':True,'masterMeaningfulBoundsNotClipped':True,'nineOriginalReferencesConfirmed':True,'skel01ActiveHashUnchanged':sha(skel01_path),'runtimeDiff':[],'campaignTestsAndRebuilds':0,'approval':'pending','physicalContractImplemented':False})
print('SKEL03 candidate',size,'bbox',bbox,'9references;runtime unchanged')
