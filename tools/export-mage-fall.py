"""Export generated combat fall only; no map body or runtime registration.

One common body density for all six paintings, never scale a prone pose to height.
Pillow/numpy and existing cutout helper only; no painted/procedural replacements.
"""
from pathlib import Path
import hashlib
import json
import math
from PIL import Image,ImageDraw,ImageFont
from battle_components import cutouts

R=Path(__file__).resolve().parents[1];D=R/'doc/arte/mage-v01';M=R/'art/masters/mage-v01/fall'
OUT=R/'art/candidates/mage-v01/Arena_Combat_mage_fall_v01.png'
IDLE=R/'art/candidates/mage-v01/Arena_Combat_mage_idle_v01.png'
BACKGROUND=R/'doc/evidencias/hammerfell-dungeon39/12-combate-goblin.png'
TICKS=[8,10,10,10,12,36]
PHASES=['Perda de apoio','Descida','Apoio da mão','Contato lateral','Acomodação','Imóvel']


def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


def main():
    base=Image.open(M/'source-v02.png').convert('RGBA');fixed=Image.open(M/'source.png').convert('RGBA')
    assert base.getchannel('A').getextrema()[0]==0 and fixed.getchannel('A').getextrema()[0]==0
    b=cutouts(base,6,2);f=cutouts(fixed,6,2);parts=[b[0]]+f[1:]
    # Upright first body's crown-to-sole498px. The same density applies to every
    # kneeling/prone painting: their varying height is real articulated descent.
    density=88/498
    axes=[237,749,237,749,237,749] # source panel world axes; never center each pose
    tips=[[[137,111],[84,532]],[[658,130],[522,532]],[[225,596],[20,980]],
          [[500,970],[919,834]],[[18,1367],[438,1367]],[[516,1367],[944,1367]]]
    records=[];rawplacements=[]
    for i,(fig,_,box) in enumerate(parts):
        im=base if i==0 else fixed
        assert min(box[:2])>0 and box[2]<im.width and box[3]<im.height
        size=[round(fig.width*density),round(fig.height*density)]
        # Align measured floor contact, preserving source horizontal trajectory.
        at=[round(86.5-(axes[i]-box[0])*density),152-size[1]]
        rawplacements.append((fig,size,at))
        records.append(dict(index=i,phase=PHASES[i],source='art/masters/mage-v01/fall/'+('source-v02.png' if i==0 else 'source.png'),
                            sourceIndex=i,sourceBox=box,scale=density,sourceWorldAxis=axes[i],nativeTargetAxis=86.5,
                            resizedFigure=size,nativeDestination=at,
                            floorContactSourceY=box[3],approximateStaffEndpoints=tips[i],
                            approximateStaffAxisFinalPx=round(math.dist(*tips[i])*density,2)))
    # Existing engine profiles support variable width, but only use added space
    # if actual fixed-anchor envelope demands it. No body squeezing/recentering.
    width=None;tried=[]
    for option in [192,224,256,288]:
        tried.append(option)
        pad=(option-192)//2
        if all(at[0]+pad>0 and at[0]+pad+size[0]<option for _,size,at in rawplacements):width=option;break
    assert width is not None,'needs explicit larger-frame decision, not body shrink'
    pad=(width-192)//2;sheet=Image.new('RGBA',(width*6,160));frames=[]
    for i,(fig,size,at) in enumerate(rawplacements):
        at=[at[0]+pad,at[1]]
        assert min(at)>0 and at[0]+size[0]<width and at[1]+size[1]<160
        art=fig.convert('RGBa').resize(size,Image.Resampling.LANCZOS).convert('RGBA')
        cell=Image.new('RGBA',(width,160));cell.alpha_composite(art,at);box=cell.getchannel('A').getbbox()
        assert box[3]==152 and box[0]>0 and box[2]<width
        sheet.alpha_composite(cell,(i*width,0));frames.append(cell)
        records[i].update(destination=at,occupiedBox=list(box),rgbaSha256=hashlib.sha256(cell.tobytes()).hexdigest())
    assert len({im.tobytes() for im in frames})==6
    OUT.parent.mkdir(parents=True,exist_ok=True);sheet.save(OUT)
    motion=dict(frames=[dict(rect=[i*width,0,width,160],duration=t) for i,t in enumerate(TICKS)],loop=False,impact=None)
    dump(D/'fall-motion.json',dict(status='candidata aguardando avaliação visual',file=OUT.relative_to(R).as_posix(),cell=[width,160],ground=152,
         motion=motion,finalPose='last frame held, no return to idle in preview',purpose='combat fall visual artifact only; no defeat/removal/map body/respawn/loot or runtime registration'))
    idle=Image.open(IDLE).convert('RGBA');idlewide=Image.new('RGBA',(width,160));idlewide.alpha_composite(idle,(pad,0))
    allframes=[idlewide]+frames;labels=['Espera aprovada']+PHASES
    original=Image.open(BACKGROUND).convert('RGBA');backdrop=original.crop((304-pad,226,496+pad,386));scene_base=original.crop((100,230,560,400))
    font=ImageFont.truetype(str(R/'fonts/mplus-1m-regular.ttf'),15);small=ImageFont.truetype(str(R/'fonts/mplus-1m-regular.ttf'),12)
    def tile(im):
        out=backdrop.copy();out.alpha_composite(im);return out
    def scene(im):
        out=scene_base.copy();out.alpha_composite(im,(204-pad,-4));return out
    bw=max(1420,7*width+40);board=Image.new('RGBA',(bw,1530),'#293039');draw=ImageDraw.Draw(board)
    draw.text((20,10),'MONTAGEM · Mage masculino · queda em combate CANDIDATA',font=font,fill='#dfcda7')
    draw.text((20,34),'1:1: espera aprovada → perda de apoio → descida → mão no chão → contato → acomodação → imóvel',font=small,fill='white')
    draw.text((20,54),'Densidade comum; cajado mantido na direita. Sem sangue, efeitos, regra de derrota ou corpo de mapa.',font=small,fill='white')
    for i,im in enumerate(allframes):
        x=20+i*width;board.alpha_composite(tile(im),(x,90));draw.text((x+2,260),labels[i],font=small,fill='white')
    board.alpha_composite(scene(frames[5]),(20,350));draw.text((20,324),'1:1 · pose final montada com jogador/fundo existentes',font=small,fill='#dfcda7')
    draw.text((20,550),'Prévia toca uma vez; último quadro por3s.',font=small,fill='white')
    draw.text((20,574),'Não retorna automaticamente à espera.',font=small,fill='white')
    draw.text((20,598),'Seis poses realmente articuladas, sem giro por código.',font=small,fill='white')
    draw.text((20,646),'A pose imóvel pertence somente ao combate.',font=small,fill='#dfcda7')
    for i,im in enumerate(frames):
        x,y=500+(i%2)*(width*2),350+(i//2)*350
        board.alpha_composite(tile(im).resize((width*2,320),Image.Resampling.NEAREST),(x,y));draw.text((x,y-22),PHASES[i]+' · 2×',font=small,fill='white')
    draw.text((20,1460),'Montagem externa; adaptação deliberada. Avaliação visual pendente; testes manuais adiados.',font=small,fill='#dfcda7')
    boardpath=D/'prancha-queda-1x1-2x.png';board.save(boardpath)
    animation=[]
    for im,label in zip(allframes,labels):
        out=Image.new('RGBA',(960,660),'#293039');d=ImageDraw.Draw(out)
        d.text((20,8),'MONTAGEM · queda CANDIDATA · '+label,font=small,fill='#dfcda7')
        s=scene(im);out.alpha_composite(s,(20,55));out.alpha_composite(s.resize((920,340),Image.Resampling.NEAREST),(20,275))
        d.text((20,235),'1:1 / 2× · reproduz uma vez e permanece no final; reabrir para rever · sem execução do jogo',font=small,fill='white');animation.append(out.convert('RGB'))
    strip=Image.new('RGB',(960*7,660))
    for i,im in enumerate(animation):strip.paste(im,(960*i,0))
    palette=strip.quantize(colors=256);indexed=[im.quantize(palette=palette,dither=Image.Dither.NONE) for im in animation]
    gif=D/'fall-preview.gif';gifms=[400,130,170,170,170,200,3000]
    # No NETSCAPE loop extension: play once and keep last image on screen.
    indexed[0].save(gif,save_all=True,append_images=indexed[1:],duration=gifms,disposal=2,optimize=False)
    apng=D/'fall-preview.png';pngms=[400,133,167,167,167,200,3000]
    animation[0].save(apng,save_all=True,append_images=animation[1:],duration=pngms,loop=1,disposal=0,blend=0)
    rec=dict(status='candidata aguardando avaliação visual',method='Generated articulated fall; alpha>16 component cutouts; ONE density88/498; source-panel horizontal world axes and floor-contact registration; premultiplied proportional LANCZOS. No body rotation, warping, per-frame density fit, procedural shaft or new body asset.',
             masters=[dict(file=('art/masters/mage-v01/fall/'+n),sha256=sha(M/n)) for n in ['source-v02.png','source.png']],
             candidate=dict(file=OUT.relative_to(R).as_posix(),sha256=sha(OUT),size=[width*6,160],cell=[width,160],support=152),transforms=records,
             framing=dict(widthCandidates=[192,224,256,288],widthsChecked=tried,chosenWidth=width,symmetricIdlePadding=pad,
                          occupiedXEnvelope=[min(t['occupiedBox'][0] for t in records),max(t['occupiedBox'][2] for t in records)],
                          note='Measured envelope fits selected width without body shrink. Wider cells are supported by existing engine; none are activated here.'),
             approvedIdle=dict(file=IDLE.relative_to(R).as_posix(),sha256=sha(IDLE),pixelsUnchanged=True),
             motion=dict(file='doc/arte/mage-v01/fall-motion.json',sha256=sha(D/'fall-motion.json'),ticks=TICKS,totalTicks=sum(TICKS),impact=None),
             board=dict(file=boardpath.relative_to(R).as_posix(),sha256=sha(boardpath),background=BACKGROUND.relative_to(R).as_posix(),backgroundSha256=sha(BACKGROUND),sceneCrop=[100,230,560,400],candidateSceneOffset=[204-pad,-4]),
             previews=[dict(file=gif.relative_to(R).as_posix(),sha256=sha(gif),durationsMs=gifms,playOnce=True),dict(file=apng.relative_to(R).as_posix(),sha256=sha(apng),durationsMs=pngms,playOnce=True)],
             limits=['candidate visual evaluation pending','grip/rod angle and cloth support residuals require owner evaluation; no claim of invariant physical measurement','fine fingers/beard/wood details merge at88px','final pose is a combat animation frame only, not a map body or loot/reset system','no game or personal save tests'])
    dump(D/'fall-exports.json',rec)
    print(json.dumps(dict(candidate=rec['candidate'],framing=rec['framing'],boxes=[r['occupiedBox'] for r in records],shaftPx=[r['approximateStaffAxisFinalPx'] for r in records]),ensure_ascii=False))


if __name__=='__main__':main()
