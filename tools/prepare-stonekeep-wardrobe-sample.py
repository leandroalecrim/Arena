"""One reference-led WARDROBE candidate. Technical crop/export and static boards only.
Original derivatives stay in ignored tmp; no game files, maps or collisions written.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import hashlib, json, os, struct, subprocess
R=Path(__file__).resolve().parents[1]
common=Path(subprocess.check_output(['git','rev-parse','--path-format=absolute','--git-common-dir'],cwd=R,text=True).strip())
C=Path(os.environ.get('ARENA_REFERENCE_ROOT',str(common.parent)))
original=Path(os.environ.get('ARENA_ORIGINAL','D:/SteamLibrary/steamapps/common/The Elder Scrolls Arena/ARENA'))
base='33c879cb15ff7067d4a27d202137baa0ae936efb'
tmp=R/'tmp/stonekeep-wardrobe';out=R/'doc/arte/stonekeep-wardrobe-v01';cand=R/'art/candidates/stonekeep-wardrobe-v01'
for p in [tmp,out,cand]:p.mkdir(parents=True,exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
read=lambda p:json.loads(p.read_text(encoding='utf8'))
def savejson(path,v):path.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
reader=C/'tmp/original-review/decode-consult.py';definitions=reader.read_text(encoding='utf8').split('report=[]')[0]
ns={'Image':Image,'pal':(original/'PAL.COL').read_bytes()[8:]};assert len(ns['pal'])==768
exec(definitions[definitions.index('def rle'):],ns)
index=C/'tmp/original-review/index.json';rec=next(r for r in read(index)if r['name']=='WARDROBE.IMG')
archive=(original/'GLOBAL.BSA').read_bytes();raw=archive[rec['offset']:rec['offset']+rec['size']]
header=struct.unpack('<6H',raw[:12]);assert header==(35,4,86,92,0,7912) and len(raw)==7924
assert hashlib.sha256(raw).hexdigest()=='570d425f3ad328ed04ba4c6604ca0069fef0532a15154c4e3c27760f2f6a9c56'
reference=ns['image'](raw[12:],86,92);reference.save(tmp/'WARDROBE.IMG.png')
reference.resize((430,460),Image.Resampling.NEAREST).save(tmp/'WARDROBE-reference-5x.png')
inf=C/'tmp/stonekeep-review/STKEEP1-decoded.txt';registry=[]
for line in inf.read_text(encoding='utf8').split('@FLATS',1)[1].split('@TEXT',1)[0].splitlines()[1:]:
 q=line.strip()
 if q and not q.startswith((';','*','@')):registry.append(q.split()[0].upper().lstrip('-'))
assert registry[48]=='WARDROBE.IMG'
layers_path=C/'tmp/stonekeep-review/39699021-layers.json';layers=read(layers_path);m=read(R/'data/Map015.json')
family=next(f for f in read(R/'doc/evidencias/stonekeep-revisao-residual/revisao.json')['families']if f['resource']=='WARDROBE.IMG')
assert len(family['positions'])==14
positions=[]
for p in family['positions']:
 ox,oy=p['original'];x,y=p['map015'];assert [x,y]==[3+3*(89-ox),3+3*oy] and p['flat']==48 and layers['MAP1'][oy][ox]==0x8030
 positions.append({'original':[ox,oy],'map015':[x,y],'map1':hex(layers['MAP1'][oy][ox]),'flor':hex(layers['FLOR'][oy][ox]),'supportRegionsWestCentreEast':[m['data'][(5*m['height']+y)*m['width']+x+dx]for dx in [-1,0,1]],'status':'Inventoried only; no placement/collision/route assessment'})
# Same scale and materials only: no table pixels enter the new prop.
style=['img/characters/!Arena_Stonekeep_Table1_V01.png','img/characters/!Arena_Stonekeep_Table3_V01.png']
assert sha(R/style[0])=='e811c812d0adfac498384c3f9f22c96f1916a383d70320318a4a5b7f9cf1b1e7'
assert sha(R/style[1])=='0e585fab732f80e7c857c193c40bfa95532f6570e8b8ab13310cd6c5545e4974'
guild_path=R/'img/tilesets/Arena_Winterhold_Guild_V01_D.png';guild=Image.open(guild_path).convert('RGBA')
shelf=guild.crop((0,0,96,144));rihad_path=R/'img/tilesets/Arena_Rihad_Interiors_V01_D.png';rihad=Image.open(rihad_path).convert('RGBA');throne=rihad.crop((0,144,96,288))
master_path=R/'art/masters/stonekeep-wardrobe-v01/wardrobe-source.png';master=Image.open(master_path).convert('RGBA');alpha=master.getchannel('A')
assert alpha.getextrema()==(0,255)
bbox=alpha.point(lambda a:255 if a>8 else 0).getbbox();cropbox=(bbox[0]-2,bbox[1]-2,bbox[2]+2,bbox[3]+2)
assert cropbox[0]>0 and cropbox[1]>0 and cropbox[2]<master.width and cropbox[3]<master.height
crop=master.crop(cropbox);scale=min(112/crop.width,124/crop.height);size=(round(crop.width*scale),round(crop.height*scale))
small=crop.convert('RGBa').resize(size,Image.Resampling.LANCZOS).convert('RGBA')
cell=Image.new('RGBA',(144,144));offset=((144-size[0])//2,142-size[1]);cell.alpha_composite(small,offset)
candidate=cand/'wardrobe-south.png';cell.save(candidate);occupied=cell.getchannel('A').getbbox();assert occupied[3]==142 and min(occupied[:2])>0 and occupied[2]<144
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',17);sf=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',14)
def comparison(include_original):
 b=Image.new('RGBA',(1200,690),'#263039');d=ImageDraw.Draw(b)
 d.text((18,12),'PRANCHA / WARDROBE — uma candidata; imagem e base aguardando avaliação',font=font,fill='white')
 items=[('Original WARDROBE:86×92',reference if include_original else None,['Duas folhas fechadas, cornija,','painéis ornamentados e base.','Original somente em tmp/.']),('Estante da Guilda:96×144',shelf,['Ativa em amostra técnica;','avaliação visual adiada.','Aberta/com livros: não equivale.']),('Trono de Rihad:96×144',throne,['Ativo; avaliação visual adiada.','Assento/espaldar/tecido:','não é armário de duas portas.']),('Candidata sul:144×144',cell,['Nova pintura; sem cadastro.','Entalhes/apoios interpretados.','Não é imagem aprovada.'])]
 for i,(label,im,notes)in enumerate(items):
  x=i*300+8;d.text((x,54),label,font=sf,fill='#eddab8');d.text((x,224),'1:1 acima / 2× abaixo (nearest)',font=sf,fill='#adbfce')
  if im is not None:
   b.alpha_composite(im,(x+(284-im.width)//2,76));large=im.resize((im.width*2,im.height*2),Image.Resampling.NEAREST);b.alpha_composite(large,(x+(284-large.width)//2,255))
  else:
   d.text((x,94),'Pixels originais omitidos do Git.',font=sf,fill='white');d.text((x,122),'Comparação completa em tmp/.',font=sf,fill='white')
  for n,t in enumerate(notes):d.text((x,584+n*24),t,font=sf,fill='white')
 return b.convert('RGB')
comparison(True).save(tmp/'comparacao-original.png');comparison(False).save(out/'comparacao.png')
context_path=R/'doc/evidencias/stonekeep-table1-campanha/mif26-34-sul.png';floor_rect=(480,288,768,480)
floor=Image.open(context_path).convert('RGBA').crop(floor_rect)
hero_path=R/'img/characters/$Arena_breton_female_r02.png';sheet=Image.open(hero_path).convert('RGBA');cw,ch=sheet.width//3,sheet.height//4;hero=sheet.crop((cw,0,2*cw,ch));hb=hero.getbbox()
context=floor.copy();context.alpha_composite(cell,(48,0));hero_at=(216-cw//2,142-hb[3]);context.alpha_composite(hero,hero_at)
b=Image.new('RGBA',(960,730),'#263039');d=ImageDraw.Draw(b)
d.text((18,12),'PREVIEW / MONTAGEM ISOLADA — não é armário funcional em execução',font=font,fill='white')
d.text((24,50),'Escala 1:1 / piso e personagem ativos',font=sf,fill='#eddbb8');b.alpha_composite(context,(24,74))
d.text((344,50),'Mesma montagem ampliada 2× (nearest)',font=sf,fill='#eddbb8');b.alpha_composite(context.resize((576,384),Image.Resampling.NEAREST),(344,74))
d.text((24,292),'Alfa / fundo claro',font=sf,fill='white');d.text((24,310),'Escala 1:1',font=sf,fill='white');d.rectangle((24,330,167,473),fill='#dedbd0');b.alpha_composite(cell,(24,330))
d.text((190,292),'Base proposta',font=sf,fill='white');d.text((190,310),'Não implementada',font=sf,fill='white');d.rectangle((190,330,333,473),fill='#3c454e')
for x in range(190,335,48):d.line((x,330,x,473),fill='#7c8b99')
for y in range(330,475,48):d.line((190,y,333,y),fill='#7c8b99')
d.rectangle((190,426,333,473),outline='#59d6d2',width=2);d.ellipse((259,469,265,475),fill='#ffcf6b')
for i,t in enumerate(['Frente sul / canvas 144×144 / âncora (72,144) / apoio visível y142',f'Extensão visual {occupied[2]-occupied[0]}×{occupied[3]-occupied[1]}; escala proporcional, sem deformação.', 'Base 3×1 sugerida: célula central e vizinhas oeste/leste; não calculada do alfa.', 'Sem evento, colisão, interação ou teste de circulação. Protótipo dependerá de avaliação.', 'Topo discreto e altura relativa precisam de avaliação; outras vistas não produzidas.']):d.text((24,520+i*30),t,font=sf,fill='white')
b.convert('RGB').save(out/'preview.png')
sources={'original':{'archive':'GLOBAL.BSA','archiveSha256':hashlib.sha256(archive).hexdigest(),'record':rec,'resourceSha256':hashlib.sha256(raw).hexdigest(),'header':list(header),'headerOffsetsAreNotMapCoordinates':True,'flat':48,'palette':'PAL.COL','paletteSha256':sha(original/'PAL.COL'),'reader':str(reader),'readerSha256':sha(reader),'indexSha256':sha(index),'infCacheSha256':sha(inf),'layersCacheSha256':sha(layers_path),'mifSha256':sha(original/'39699021.MIF'),'derivedPixels':'tmp/stonekeep-wardrobe only, ignored; not distributable artwork','derivedReferenceSha256':sha(tmp/'WARDROBE.IMG.png'),'generationReference5xSha256':sha(tmp/'WARDROBE-reference-5x.png')},'projection':'Map015=(3+3*(89-X),3+3Y), original X reflected','positions':positions,'styleReferences':[{'file':f,'sha256':sha(R/f),'status':'Image and physical contract approved; campaign integrated; manual integrated evaluation pending'}for f in style],'reuseCandidates':[{'file':str(guild_path.relative_to(R)),'rect':[0,0,96,144],'sha256':sha(guild_path),'status':'Active technical sample, visual evaluation deferred','decision':'Open bookcase, not closed wardrobe'},{'file':str(rihad_path.relative_to(R)),'rect':[0,144,96,144],'sha256':sha(rihad_path),'status':'Active, visual evaluation deferred','decision':'Throne with seat/upholstery, not closed wardrobe'}],'scope':'Static identity/scale/support review only, no route or collision investigation'}
savejson(out/'sources.json',sources)
manifest={'status':'Uma candidata aguardando avaliação visual e de base física','baseDevelop':base,'generation':'image_gen native, exactly one call, no procedural prop painting','producer':{'file':'tools/prepare-stonekeep-wardrobe-sample.py','sha256':sha(Path(__file__))},'master':{'file':str(master_path.relative_to(R)),'sha256':sha(master_path),'size':list(master.size),'alphaExtrema':list(alpha.getextrema()),'alphaAbove8BBox':list(bbox),'crop':list(cropbox),'borderMaxAlpha':[max(alpha.crop(q).get_flattened_data())for q in [(0,0,master.width,1),(0,master.height-1,master.width,master.height),(0,0,1,master.height),(master.width-1,0,master.width,master.height)]]},'export':{'file':str(candidate.relative_to(R)),'size':[144,144],'fittedSize':list(size),'offset':list(offset),'alphaBBox':list(occupied),'occupiedSize':[occupied[2]-occupied[0],occupied[3]-occupied[1]],'anchor':[72,144],'visibleSupportY':142,'front':'south','process':'crop alpha>8 bbox plus2pixels; peripheral generated alpha<=8 dust excluded by crop; retain interior alpha; uniform proportional scale; premultiplied-alpha Lanczos; transparent canvas; no recolour/rotation/paint','sha256':sha(candidate)},'physicalProposal':{'approved':False,'implemented':False,'cellsRelative':[[-1,0],[0,0],[1,0]],'rectLocal':[0,96,144,48],'logicalAnchor':'central tile(x,y), visual offset0 if tested later','basis':'Explicit conservative reservation of freestanding cabinet volume; not an alpha-derived or inherited TABLE3 collision mask','requires':'Future isolated prototype, support/depth/overlap/circulation assessment after visual decision'},'preview':{'kind':'static montage, no functional object','floorSource':str(context_path.relative_to(R)),'floorRect':list(floor_rect),'heroFile':str(hero_path.relative_to(R)),'heroFrame':[cw,0,cw,ch],'heroBBox':list(hb),'heroPlacement':list(hero_at),'candidatePlacement':[48,0],'supportY':142,'zoom':'1:1 native,2x nearest only for review'},'files':{str(p.relative_to(R)):sha(p)for p in [master_path,candidate,out/'comparacao.png',out/'preview.png',out/'prompts.json',out/'sources.json']},'retention':{'worktree':'Keep proposal worktree pending evaluation; one checkout for all14references','temporary':'tmp/stonekeep-wardrobe: original reference and comparison/inspection only, ignored; retained pending evaluation, no automatic deletion','originalCaches':'Canonical existing caches read-only, not duplicated','generatedServiceCopy':'Default generated_images source preserved; project master copied into art/'}}
savejson(out/'manifest.json',manifest)
protected=subprocess.check_output(['git','diff','--name-only',base,'--','data','js','img','audio','.github','index.html','doc/mapas'],cwd=R,text=True).strip();assert not protected,protected
assert subprocess.check_output(['git','check-ignore','tmp/stonekeep-wardrobe/WARDROBE.IMG.png'],cwd=R,text=True).strip()
assert len(list(cand.glob('*.png')))==1
checks={'status':'technical checks passed; owner visual/physical assessment pending','candidateCount':1,'calls':read(out/'prompts.json')['calls'],'alphaExtrema':list(cell.getchannel('A').getextrema()),'alphaBBox':list(occupied),'canvas':[144,144],'transparentMargins':True,'supportY':142,'masterMeaningfulEdgesNotClipped':True,'peripheralAlphaDust':'Border max alpha<=1, meaningful alpha>8 safely inset; crop documented','runtimeChangedFiles':[],'TABLE1TABLE3PixelsPreserved':True,'originalPixelsOnlyIgnoredTmp':True,'reconstructionOrCampaignTestsExecuted':False,'limits':['No original gameplay observation','No functional/physics approval','No assessment of14placements','One front-facing south view; narrow visible top and height must be assessed','Carving, exact wood and support count are interpretation']}
savejson(out/'validacao.json',checks)
print('One WARDROBE candidate',size,'canvas144x144','bbox',occupied,'support142;14source references; no runtime writes')
