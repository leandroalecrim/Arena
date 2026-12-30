"""Explicit art-authoring export, not the read-only family checker or runtime.
One generated master -> one candidate and isolated evaluation boards; no bone drawing.
Original pixels stay in ignored tmp. Reuses active floor/hero/approved props.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import json, hashlib, shutil, subprocess

R=Path(__file__).resolve().parents[1]
T=R/'tmp/stonekeep-nbones1'
O=R/'doc/arte/stonekeep-nbones1-v01'
A=R/'art/candidates/stonekeep-nbones1-v01'
M=R/'art/masters/stonekeep-nbones1-v01/nbones1-source.png'
for p in [O,A,M.parent]: p.mkdir(parents=True,exist_ok=True)
sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
js=lambda p,v: p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
service=Path(r'C:\Users\hplea\.codex\generated_images\01a174c8-fc02-7100-bd7c-ad4775302730\exec-98c21880-c01c-4db2-a465-4ad0926c2c9e.png')
if not M.exists(): shutil.copyfile(service,M)
else: assert sha(M)==sha(service), 'Never replace a different master'
master=Image.open(M).convert('RGBA')
b=master.getchannel('A').point(lambda n:255 if n>8 else 0).getbbox()
assert b and b[0]>0 and b[1]>0 and b[2]<master.width and b[3]<master.height
crop=(max(0,b[0]-2),max(0,b[1]-2),min(master.width,b[2]+2),min(master.height,b[3]+2))
piece=master.crop(crop);ratio=min(80/piece.width,40/piece.height)
size=(round(piece.width*ratio),round(piece.height*ratio))
piece=piece.convert('RGBa').resize(size,Image.Resampling.LANCZOS).convert('RGBA')
candidate=Image.new('RGBA',(96,96));at=((96-size[0])//2,94-size[1]);candidate.alpha_composite(piece,at)
cp=A/'nbones1-pile-ew.png';candidate.save(cp);bb=candidate.getbbox()
assert bb and bb[0]>0 and bb[1]>0 and bb[2]<96 and bb[3]<=94
assert candidate.getchannel('A').getextrema()==(0,255)
assert len(list(A.glob('*.png')))==1
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',16)
small=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',13)
floor=R/'doc/evidencias/stonekeep-table1-campanha/mif26-34-sul.png'
floor_rect=(480,288,768,480)
scene=Image.open(floor).convert('RGBA').crop(floor_rect)
hero=R/'img/characters/$Arena_breton_female_r02.png'
him=Image.open(hero).convert('RGBA');cw=him.width//3;ch=him.height//4
hframe=him.crop((cw,0,2*cw,ch));hero_at=(173,142-hframe.getbbox()[3])
scene.alpha_composite(candidate,(48,48));scene.alpha_composite(hframe,hero_at)
preview=Image.new('RGB',(920,510),'#262b30');d=ImageDraw.Draw(preview)
d.text((18,14),'PREVIEW / MONTAGEM - NBONES1 candidata; sem evento funcional',font=font,fill='white')
d.text((18,44),'1:1 - piso e personagem ativos',font=small,fill='#e0d7c5');preview.paste(scene,(18,72),scene)
d.text((332,44),'2x proporcional para inspecao',font=small,fill='#e0d7c5');large=scene.resize((576,384),Image.Resampling.NEAREST);preview.paste(large,(332,72),large)
d.text((18,470),'Imagem, escala e ancora em avaliacao. Colisao/transitabilidade ainda nao definidas.',font=small,fill='#e0d7c5')
preview.save(O/'preview.png')
comparison=Image.new('RGB',(950,330),'#343a40');d=ImageDraw.Draw(comparison)
d.text((18,14),'COMPARACAO 1:1 / 2x - amostra separada, nao integrada',font=font,fill='white')
for x,name,file in [(18,'SKEL01 aprovada','!Arena_Stonekeep_Skel01_V01.png'),(328,'SKEL03 aprovada','!Arena_Stonekeep_Skel03_V01.png'),(638,'NBONES1 candidata',None)]:
 im=candidate if file is None else Image.open(R/'img/characters'/file).convert('RGBA')
 d.text((x,50),name,font=font,fill='white');comparison.paste(im,(x,80),im);big=im.resize((192,192),Image.Resampling.NEAREST);comparison.paste(big,(x+105,80),big)
d.text((18,294),'NBONES1: pilha irregular com areas verdes; nao e corpo articulado SKEL01/SKEL03.',font=small,fill='#e0d7c5');comparison.save(O/'comparacao.png')
original=Image.open(T/'NBONES1.IMG.png').convert('RGBA')
origboard=Image.new('RGB',(900,390),'#343a40');d=ImageDraw.Draw(origboard)
d.text((16,16),'REFERENCIA ORIGINAL / PROPOSTA - montagem de avaliacao, sem runtime',font=font,fill='white')
d.text((16,52),'NBONES1 original 51x24 / 6x nearest',font=small,fill='white');origboard.paste(original.resize((306,144),Image.Resampling.NEAREST),(16,90),original.resize((306,144),Image.Resampling.NEAREST))
d.text((380,52),'Pintura candidata 1:1 e 3x',font=small,fill='white');origboard.paste(candidate,(380,80),candidate);big=candidate.resize((288,288),Image.Resampling.NEAREST);origboard.paste(big,(510,80),big)
origboard.save(T/'comparacao-original.png') # Original pixels never enter versioned art/doc.
sources=json.loads((T/'reference.json').read_text());sources['references']=[{'file':str(R/'img/characters'/f),'sha256':sha(R/'img/characters'/f),'role':'Approved finish only, pose reuse rejected; integrated manual test deferred'}for f in ['!Arena_Stonekeep_Skel01_V01.png','!Arena_Stonekeep_Skel03_V01.png']]
sources['originalReference']={'path':str(T/'NBONES1.IMG.png'),'sha256':sha(T/'NBONES1.IMG.png'),'size':list(original.size),'originalPixelsInGit':False}
sources['interpretation']=['Unarticulated heap, curved central/right pieces, low fragments left/right','Green source pixels interpreted as sparse moss/vegetation; exact botany/species and occluded anatomy not established','Top/side volume and painted bone details artistic, not gameplay observation']
js(O/'sources.json',sources)
js(O/'manifest.json',{'status':'candidate awaiting visual assessment','generation':'one native image_gen call; no variants','serviceOriginal':str(service),'master':{'path':str(M.relative_to(R)),'size':list(master.size),'sha256':sha(M),'meaningfulBBox':b},'candidate':{'path':str(cp.relative_to(R)),'canvas':[96,96],'sha256':sha(cp),'crop':crop,'uniformFit':size,'placement':at,'alphaBBox':bb,'anchorSuggested':[48,96],'visualLowerEdge':94,'physics':'not defined / no implementation','orientation':'horizontal irregular heap; dominant arched cluster center/right'},'transform':'Alpha>8 bbox +2px crop margin; proportional premultiplied-alpha Lanczos resize; no rotation, reflection, recolouring, procedural drawing or original pixel copying','preview':{'type':'static montage, not runtime','floor':str(floor.relative_to(R)),'floorRect':floor_rect,'hero':str(hero.relative_to(R)),'heroFrame':[cw,0,cw,ch],'heroFrameSize':[cw,ch],'candidateAt':[48,48],'heroAt':hero_at},'retention':'One sparse worktree, preserved pending visual assessment; original reference/comparison only tmp/stonekeep-nbones1; no cache duplication or cleanup','hashes':{str(p.relative_to(R)):sha(p)for p in [O/'preview.png',O/'comparacao.png',O/'sources.json',O/'prompts.json']}})
js(O/'validacao.json',{'oneCandidate':True,'canvas':[96,96],'alphaExtrema':list(candidate.getchannel('A').getextrema()),'alphaBBox':bb,'marginsPreserved':True,'sourceIdentity':'Original 51x24 uncompressed flat3; 16 occurrences confirmed by separate tool','masterAndCandidateOnlyOutsideImg':True,'eventsOrPhysicsImplemented':False,'runtimeDiff':subprocess.check_output(['git','diff','--name-only','592f704','--','data','js','img','.github','index.html','doc/mapas'],cwd=R,text=True).splitlines(),'campaignTestsOrRebuilds':0,'manualApproval':'pending'})
print('NBONES1 one candidate',size,'alpha bbox',bb,'hero frame',cw,ch,'master',master.size)
