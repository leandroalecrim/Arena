"""Explicit cutout/export of generated fall paintings; no drawing or game writes.

Mage fall precedent: one density, fixed axes, widened frame only if needed.
Never normalize prone poses to standing height. No return-to-idle animation.
"""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import json
import math
from PIL import Image,ImageDraw,ImageFont
from battle_components import cutouts
from sprite_candidate_checks import sha

R=Path(__file__).resolve().parents[1]
D=R/'doc/arte/spellsword-queda-v02'
M=R/'art/masters/spellsword-queda-v02/source.png'
OUT=R/'art/candidates/spellsword-queda-v02/Arena_Combat_spellsword_fall_v02.png'
IDLE=R/'doc/arte/spellsword-walk-v01/referencias/approved-battle.png'
BG=R/'doc/evidencias/hammerfell-dungeon39/12-combate-goblin.png'
TICKS=[8,10,10,10,12,36]
NAMES=['Equilíbrio rompe','Pernas cedem','Queda sem apoio','Contato do ombro','Corpo cede','Relaxado no chão']


def dump(p,v):
    p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


def main():
    import hashlib
    raw=Image.open(M).convert('RGBA');assert raw.getchannel('A').getextrema()[0]==0
    reg=json.loads((D/'registration.json').read_text(encoding='utf-8'))
    parts=cutouts(raw,6,2);scale=88/reg['initialBodyHeightSource']
    placements=[];records=[]
    for i,(fig,_,box) in enumerate(parts):
        size=[round(fig.width*scale),round(fig.height*scale)]
        axis=reg['worldAxes'][i];floor=reg['floorContactY'][i]
        dest=[96-round((axis-box[0])*scale),152-round((floor-box[1])*scale)]
        assert 0<dest[1] and dest[1]+size[1]<160
        placements.append((fig,size,dest))
        records.append(dict(index=i,phase=NAMES[i],sourceBox=box,scale=scale,sourceWorldAxis=axis,
            floorContactSourceY=floor,nativeDestination=dest,resizedFigure=size,
            approximateBladeEndpointsSource=reg['bladeEndpoints'][i],
            apparentBladeAxisIndicatorPx=round(math.dist(*reg['bladeEndpoints'][i])*scale,2)))
    widths=[192,224,256,288];width=None;tried=[]
    for option in widths:
        tried.append(option);pad=(option-192)//2
        if all(0<at[0]+pad and at[0]+pad+size[0]<option for _,size,at in placements):width=option;break
    assert width is not None,'Needs explicit framing review; do not shrink body'
    pad=(width-192)//2;sheet=Image.new('RGBA',(width*6,160));frames=[]
    for i,(fig,size,at) in enumerate(placements):
        dest=[at[0]+pad,at[1]]
        art=fig.convert('RGBa').resize(size,Image.Resampling.LANCZOS).convert('RGBA')
        cell=Image.new('RGBA',(width,160));cell.alpha_composite(art,dest)
        box=cell.getchannel('A').getbbox();assert box and box[0]>0 and box[1]>0 and box[2]<width and box[3]<160
        records[i].update(destination=dest,occupiedBox=list(box),occupiedHeight=box[3]-box[1],
            rgbaSha256=hashlib.sha256(cell.tobytes()).hexdigest())
        frames.append(cell);sheet.alpha_composite(cell,(i*width,0))
    OUT.parent.mkdir(parents=True,exist_ok=True);sheet.save(OUT)
    motion=dict(frames=[dict(rect=[i*width,0,width,160],duration=t) for i,t in enumerate(TICKS)],loop=False,impact=None)
    dump(D/'motion.json',dict(status='candidate only; no registration',file=OUT.relative_to(R).as_posix(),cell=[width,160],ground=152,
        motion=motion,finalPose='last frame remains; no return to idle',note='combat fall only; no defeat rule, map corpse, loot or persistence'))
    approved=Image.open(IDLE).convert('RGBA');idle=Image.new('RGBA',(width,160));idle.alpha_composite(approved,(pad,0))
    allframes=[idle]+frames;labels=['Espera aprovada']+NAMES
    original=Image.open(BG).convert('RGBA');floor=original.crop((304-pad,226,496+pad,386))
    def tile(im):
        bg=floor.copy();bg.alpha_composite(im);return bg
    font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',15);small=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',12)
    bw=max(1280,7*width+50);board=Image.new('RGBA',(bw,1320),'#293039');dr=ImageDraw.Draw(board)
    dr.text((16,10),'MONTAGEM · Spellsword · queda V02 CANDIDATA · sem execução funcional',font=font,fill='#dfcda7')
    dr.text((16,36),'Sequência1:1; densidade corporal única; espada mantida na mão direita. Sem retorno à espera.',font=small,fill='white')
    for i,im in enumerate(allframes):
        x=20+i*width;board.alpha_composite(tile(im),(x,70));dr.text((x+2,239),labels[i],font=small,fill='white')
    for i,im in enumerate(frames):
        x=30+(i%2)*(bw//2);y=300+(i//2)*330
        board.alpha_composite(tile(im).resize((width*2,320),Image.Resampling.NEAREST),(x,y));dr.text((x+width*2+8,y+20),NAMES[i],font=small,fill='#dfcda7')
    dr.text((16,1286),'Prévia toca uma vez e segura o final por3s. Anatomia, peso, fluidez e pega aguardam avaliação.',font=small,fill='#dfcda7')
    boardpath=D/'prancha-queda-1x1-2x.png';board.save(boardpath)
    sw=max(700,width*3+80);animation=[]
    for im,label in zip(allframes,labels):
        scene=Image.new('RGBA',(sw,410),'#293039');sd=ImageDraw.Draw(scene)
        sd.text((12,10),'MONTAGEM · queda candidata · '+label,font=font,fill='#dfcda7')
        sd.text((12,35),'Toca uma vez; reabrir para rever. Sem retorno à espera ou execução no jogo.',font=small,fill='white')
        scene.alpha_composite(tile(im),(20,120));scene.alpha_composite(tile(im).resize((width*2,320),Image.Resampling.NEAREST),(width+50,65));animation.append(scene.convert('RGB'))
    strip=Image.new('RGB',(sw*7,410))
    for i,im in enumerate(animation):strip.paste(im,(sw*i,0))
    palette=strip.quantize(colors=256);indexed=[im.quantize(palette=palette,dither=Image.Dither.NONE) for im in animation]
    gif=D/'preview.gif';durations=[400,130,170,170,170,200,3000]
    indexed[0].save(gif,save_all=True,append_images=indexed[1:],duration=durations,disposal=2,optimize=False)
    rec=dict(status='candidate awaiting visual approval',candidate=dict(file=OUT.relative_to(R).as_posix(),sha256=sha(OUT),size=list(sheet.size),cell=[width,160]),
        master=dict(file=M.relative_to(R).as_posix(),sha256=sha(M),size=list(raw.size)),
        approvedIdle=dict(file=IDLE.relative_to(R).as_posix(),sha256=sha(IDLE),exactPixelReuse=True),
        framing=dict(widthsTried=tried,width=width,idlePadding=pad,ground=152,nativePivot=96,scale=scale),transforms=records,
        board=dict(file=boardpath.relative_to(R).as_posix(),sha256=sha(boardpath)),
        preview=dict(file=gif.relative_to(R).as_posix(),sha256=sha(gif),frames=7,durationsMs=durations,playOnce=True),
        backdrop=dict(file=BG.relative_to(R).as_posix(),sha256=sha(BG),crop=[304-pad,226,496+pad,386]),
        limits=['Decreasing occupied height is expected, not shrinking body scale','Technical indicators do not approve anatomy, weight or weapon continuity','No runtime, map corpse or loot rules'])
    oldpath=R/'art/candidates/spellsword-queda-v01/Arena_Combat_spellsword_fall_v01.png'
    old=Image.open(oldpath).convert('RGBA');oldwidth=old.width//6
    cw=max(width,oldwidth);cbw=max(1300,6*cw+80)
    comparison=Image.new('RGBA',(cbw,530),'#293039');cd=ImageDraw.Draw(comparison)
    cd.text((16,10),'MONTAGEM COMPARATIVA · V01 REPROVADA / V02 CANDIDATA · mesmo timing',font=font,fill='#dfcda7')
    for row,(atlas,fw,label) in enumerate([(old,oldwidth,'V01: agachar, palma de apoio, quadril acomodado, tronco sustentado'),(sheet,width,'V02: desequilíbrio/pernas cedem, sem apoio deliberado; leitura visual pendente')]):
        y=65+row*225;cd.text((16,y-22),label,font=small,fill='white')
        for i in range(6):
            cell=atlas.crop((i*fw,0,(i+1)*fw,160));base=floor.resize((cw,160)) if floor.width!=cw else floor.copy()
            base.alpha_composite(cell,((cw-fw)//2,0));comparison.alpha_composite(base,(20+i*cw,y))
            cd.text((22+i*cw,y+165),str(i+1),font=small,fill='white')
    cd.text((16,505),'Comparação de poses, não prova de peso/naturalidade. Nenhum PNG v01 ou aprovado foi alterado.',font=small,fill='#dfcda7')
    comp=D/'comparison-v01-v02.png';comparison.save(comp)
    rec['headTravelIndicators']=[[t['destination'][j]+round((reg['headCentersSource'][i][j]-t['sourceBox'][j])*t['scale']) for j in range(2)] for i,t in enumerate(records)]
    rec['comparison']=dict(file=comp.relative_to(R).as_posix(),sha256=sha(comp),v01=oldpath.relative_to(R).as_posix(),v01Sha256=sha(oldpath),sameTiming=True)
    dump(D/'exports.json',rec);print(json.dumps(dict(candidate=rec['candidate'],framing=rec['framing'],heights=[r['occupiedHeight'] for r in records]),ensure_ascii=False))


if __name__=='__main__':main()
