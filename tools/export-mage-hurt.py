"""Pack generated generic hurt poses outside runtime. No painting or game rules.

Approved idle/map/walk/attack/cast assets are read-only. Requires Pillow/numpy.
"""
from pathlib import Path
import hashlib
import json
import math
from PIL import Image, ImageDraw, ImageFont
from battle_components import cutouts

R=Path(__file__).resolve().parents[1]
D=R/'doc/arte/mage-v01'
MASTER=R/'art/masters/mage-v01/hurt/source.png'
OUT=R/'art/candidates/mage-v01/Arena_Combat_mage_hurt_v01.png'
IDLE=R/'art/candidates/mage-v01/Arena_Combat_mage_idle_v01.png'
BACKGROUND=R/'doc/evidencias/hammerfell-dungeon39/12-combate-goblin.png'
TICKS=[5,7,8,10]
PHASES=['Impacto inicial','Recuo moderado','Recuperação','Retorno']


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def dump(p,value):
    p.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


def main():
    raw=Image.open(MASTER).convert('RGBA')
    assert raw.getchannel('A').getextrema()==(0,255)
    parts=cutouts(raw,4,2)
    # One common density, measured on the returned upright body. Staff and hand
    # are below crown in this source, not used to squeeze the body into a cell.
    density=88/609
    source_axes=[268,846,268,846]  # fixed shoe-pair axes by source column
    target_axis=86.5  # approved idle shoe-pair midpoint; body/export pivot differs
    tips=[[[190,87],[106,615]],[[795,87],[679,615]],
          [[187,759],[110,1285]],[[773,760],[691,1285]]]
    sheet=Image.new('RGBA',(768,160));frames=[];transforms=[]
    for i,(fig,_,box) in enumerate(parts):
        assert min(box[:2])>0 and box[2]<raw.width and box[3]<raw.height
        size=[round(fig.width*density),round(fig.height*density)]
        art=fig.convert('RGBa').resize(size,Image.Resampling.LANCZOS).convert('RGBA')
        dest=[round(target_axis-(source_axes[i]-box[0])*density),152-size[1]]
        assert min(dest)>0 and dest[0]+size[0]<192 and dest[1]+size[1]<160
        cell=Image.new('RGBA',(192,160));cell.alpha_composite(art,dest)
        bounds=cell.getchannel('A').getbbox();assert bounds[3]==152 and bounds[0]>0 and bounds[2]<192
        sheet.alpha_composite(cell,(i*192,0));frames.append(cell)
        transforms.append(dict(index=i,phase=PHASES[i],sourceBox=box,bodySourceHeight=fig.height,
                               scale=density,sourceShoeAxis=source_axes[i],targetShoeAxis=target_axis,
                               resizedFigure=size,destination=dest,occupiedBox=list(bounds),
                               approximateStaffEndpoints=tips[i],approximateStaffAxisFinalPx=round(math.dist(*tips[i])*density,2),
                               rgbaSha256=hashlib.sha256(cell.tobytes()).hexdigest()))
    assert len({im.tobytes() for im in frames})==4
    OUT.parent.mkdir(parents=True,exist_ok=True);sheet.save(OUT)
    motion=dict(frames=[dict(rect=[i*192,0,192,160],duration=t) for i,t in enumerate(TICKS)],loop=False,impact=None)
    dump(D/'hurt-motion.json',dict(status='candidata aguardando avaliação visual',file=OUT.relative_to(R).as_posix(),
          cell=[192,160],ground=152,motion=motion,
          note='partial visual hurt artifact only; not a battler profile or damage/interrupt/invulnerability rule; original examined families lack dedicated hurt frames'))
    idle=Image.open(IDLE).convert('RGBA');allframes=[idle]+frames+[idle]
    labels=['Espera aprovada']+PHASES+['Espera aprovada']
    original=Image.open(BACKGROUND).convert('RGBA');backdrop=original.crop((304,226,496,386));scene_base=original.crop((100,230,560,400))
    font=ImageFont.truetype(str(R/'fonts/mplus-1m-regular.ttf'),15);small=ImageFont.truetype(str(R/'fonts/mplus-1m-regular.ttf'),12)
    def tile(im):
        bg=backdrop.copy();bg.alpha_composite(im);return bg
    def scene(im):
        bg=scene_base.copy();bg.alpha_composite(im,(204,-4));return bg
    board=Image.new('RGBA',(1280,1140),'#293039');draw=ImageDraw.Draw(board)
    draw.text((20,10),'MONTAGEM · Mage masculino · reação ao dano CANDIDATA',font=font,fill='#dfcda7')
    draw.text((20,34),'1:1: espera aprovada → impacto inicial → recuo → recuperação → retorno → espera aprovada',font=small,fill='white')
    draw.text((20,54),'Impacto genérico vindo da esquerda; cajado na direita anatômica. Sem sangue, clarão, dano ou cadastro.',font=small,fill='white')
    for i,im in enumerate(allframes):
        board.alpha_composite(tile(im),(40+i*192,90));draw.text((42+i*192,260),labels[i],font=small,fill='white')
    board.alpha_composite(scene(frames[1]),(20,350));draw.text((20,324),'1:1 · jogador/fundo existentes; recuo montado',font=small,fill='#dfcda7')
    draw.text((20,550),'Reação: 5/7/8/10 atualizações; total30.',font=small,fill='white')
    draw.text((20,574),'Cerca de500ms a60fps, fora do runtime.',font=small,fill='white')
    draw.text((20,598),'Apoio y=152; sem deslocamento acumulado.',font=small,fill='white')
    draw.text((20,646),'Adaptação deliberada; não é quadro original.',font=small,fill='#dfcda7')
    for i,im in enumerate(frames):
        x,y=480+(i%2)*384,350+(i//2)*350
        board.alpha_composite(tile(im).resize((384,320),Image.Resampling.NEAREST),(x,y));draw.text((x,y-22),PHASES[i]+' · 2×',font=small,fill='white')
    draw.text((20,1080),'Montagem externa, não combate em execução. Avaliação visual pendente; testes manuais adiados.',font=small,fill='#dfcda7')
    boardpath=D/'prancha-dano-1x1-2x.png';board.save(boardpath)
    animation=[]
    for im,label in zip(allframes,labels):
        canvas=Image.new('RGBA',(960,660),'#293039');d=ImageDraw.Draw(canvas)
        d.text((20,8),'MONTAGEM · reação ao dano CANDIDATA · '+label,font=small,fill='#dfcda7')
        s=scene(im);canvas.alpha_composite(s,(20,55));canvas.alpha_composite(s.resize((920,340),Image.Resampling.NEAREST),(20,275))
        d.text((20,235),'1:1 acima / 2× abaixo · sem dano, sangue, efeitos ou execução do jogo',font=small,fill='white');animation.append(canvas.convert('RGB'))
    strip=Image.new('RGB',(960*6,660))
    for i,im in enumerate(animation):strip.paste(im,(960*i,0))
    palette=strip.quantize(colors=256);indexed=[im.quantize(palette=palette,dither=Image.Dither.NONE) for im in animation]
    gif=D/'hurt-preview.gif';gifms=[400,80,120,130,170,400]
    indexed[0].save(gif,save_all=True,append_images=indexed[1:],duration=gifms,loop=0,disposal=2,optimize=False)
    apng=D/'hurt-preview.png';pngms=[400,83,117,133,167,400]
    animation[0].save(apng,save_all=True,append_images=animation[1:],duration=pngms,loop=0,disposal=0,blend=0)
    record=dict(status='candidata aguardando avaliação visual',
                method='Generated articulated poses; component isolation alpha>16, one common premultiplied proportional LANCZOS density, fixed shoe-pair axes/support. No painting, mirroring, pose warping/interpolation or effects.',
                master=dict(file=MASTER.relative_to(R).as_posix(),size=list(raw.size),sha256=sha(MASTER)),
                candidate=dict(file=OUT.relative_to(R).as_posix(),sha256=sha(OUT),size=[768,160],cell=[192,160],support=152),transforms=transforms,
                approvedIdle=dict(file=IDLE.relative_to(R).as_posix(),sha256=sha(IDLE),bookendPixelsUnchanged=True),
                motion=dict(file='doc/arte/mage-v01/hurt-motion.json',sha256=sha(D/'hurt-motion.json'),ticks=TICKS,totalTicks=30,impact=None),
                board=dict(file=boardpath.relative_to(R).as_posix(),sha256=sha(boardpath),background=BACKGROUND.relative_to(R).as_posix(),backgroundSha256=sha(BACKGROUND),nativeCellCrop=[304,226,496,386],sceneCrop=[100,230,560,400],candidateSceneOffset=[204,-4]),
                previews=[dict(file=gif.relative_to(R).as_posix(),sha256=sha(gif),durationsMs=gifms),dict(file=apng.relative_to(R).as_posix(),sha256=sha(apng),durationsMs=pngms)],
                limits=['generic hurt is project adaptation, not literal original recreation','visual evaluation pending; fine face/finger/staff details merge at88px','source height/stance/cloth varies slightly between poses; no per-frame density fitting','no game rules, action interruption, invulnerability or personal-save/game tests'])
    dump(D/'hurt-exports.json',record)
    print(json.dumps(dict(candidate=record['candidate'],boxes=[t['occupiedBox'] for t in transforms],staffAxisPx=[t['approximateStaffAxisFinalPx'] for t in transforms]),ensure_ascii=False))


if __name__=='__main__':
    main()
