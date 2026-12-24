"""Pack generated casting gesture only; all approved Mage art is read-only.

Technical cutouts/resizing/previews, no painting, effects, mirroring, interpolation,
game registration, spell choice or launch. Requires Pillow/numpy.
"""
from pathlib import Path
import hashlib
import json
import math
from PIL import Image, ImageDraw, ImageFont
from battle_components import cutouts

R = Path(__file__).resolve().parents[1]
D = R / 'doc/arte/mage-v01'
MASTER = R / 'art/masters/mage-v01/cast/source.png'
OUT = R / 'art/candidates/mage-v01/Arena_Combat_mage_cast_v01.png'
IDLE = R / 'art/candidates/mage-v01/Arena_Combat_mage_idle_v01.png'
BACKGROUND = R / 'doc/evidencias/hammerfell-dungeon39/12-combate-goblin.png'
TICKS = [10, 12, 10, 12]
PHASES = ['Preparação', 'Concentração', 'Liberação visual', 'Retorno']


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def dump(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def main():
    raw = Image.open(MASTER).convert('RGBA')
    assert raw.getchannel('A').getextrema() == (0, 255)
    parts = cutouts(raw, 4, 2)
    # One common density for the whole generated master. Staff/palm remain below
    # hood crown: body height measured separately is identical to these Y bounds.
    density = 88 / 539
    # Shoe-pair axes; independent of the near hand and cloak swing. Fixed by column,
    # not recalculated to chase each gesturing hand or visible silhouette.
    source_pivots = [368, 957, 368, 957]
    target_pivot = 86.5  # Approved idle shoes approx75 and98; lower-body pivot is96.
    staff_tips = [[[308,75],[241,538]],[[897,74],[829,538]],
                  [[300,653],[234,1122]],[[893,653],[828,1122]]]
    sheet = Image.new('RGBA', (768, 160)); frames = []; transforms = []
    for i, (fig, _, box) in enumerate(parts):
        assert min(box[:2]) > 0 and box[2] < raw.width and box[3] < raw.height
        size = [round(fig.width*density),round(fig.height*density)]
        art = fig.convert('RGBa').resize(size,Image.Resampling.LANCZOS).convert('RGBA')
        dest = [round(target_pivot-(source_pivots[i]-box[0])*density),152-size[1]]
        assert min(dest)>0 and dest[0]+size[0]<192 and dest[1]+size[1]<160
        cell=Image.new('RGBA',(192,160));cell.alpha_composite(art,dest)
        bounds=cell.getchannel('A').getbbox()
        assert bounds[3]==152 and bounds[0]>0 and bounds[2]<192
        sheet.alpha_composite(cell,(i*192,0));frames.append(cell)
        transforms.append(dict(index=i,phase=PHASES[i],sourceBox=box,bodySourceHeight=fig.height,
                               scale=density,sourceShoeAxis=source_pivots[i],targetShoeAxis=target_pivot,
                               resizedFigure=size,destination=dest,occupiedBox=list(bounds),
                               approximateStaffEndpoints=staff_tips[i],
                               approximateStaffAxisFinalPx=round(math.dist(*staff_tips[i])*density,2),
                               rgbaSha256=hashlib.sha256(cell.tobytes()).hexdigest()))
    assert len({im.tobytes() for im in frames})==4
    OUT.parent.mkdir(parents=True,exist_ok=True);sheet.save(OUT)
    release_source=[262,704];tr=transforms[2]
    release_point=[tr['destination'][j]+round((release_source[j]-tr['sourceBox'][j])*density) for j in range(2)]
    motion=dict(frames=[dict(rect=[i*192,0,192,160],duration=t) for i,t in enumerate(TICKS)],loop=False,impact=None)
    release=dict(index=2,tick=22,cellPoint=release_point,sourcePoint=release_source,
                 meaning='proposed open LEFT-palm visual release only; no spell, projectile, elemental effect or launch')
    dump(D/'cast-motion.json',dict(status='candidata aguardando avaliação visual',file=OUT.relative_to(R).as_posix(),
          cell=[192,160],ground=152,motion=motion,visualRelease=release,
          note='partial candidate artifact, not a battler profile; impact null deliberately; presentation timings are artistic adaptation'))

    idle=Image.open(IDLE).convert('RGBA');allframes=[idle]+frames+[idle]
    labels=['Espera aprovada']+PHASES+['Espera aprovada']
    original=Image.open(BACKGROUND).convert('RGBA');backdrop=original.crop((304,226,496,386));scene_base=original.crop((100,230,560,400))
    font=ImageFont.truetype(str(R/'fonts/mplus-1m-regular.ttf'),15);small=ImageFont.truetype(str(R/'fonts/mplus-1m-regular.ttf'),12)
    def tile(im):
        out=backdrop.copy();out.alpha_composite(im);return out
    def scene(im):
        out=scene_base.copy();out.alpha_composite(im,(204,-4));return out
    board=Image.new('RGBA',(1280,1140),'#293039');draw=ImageDraw.Draw(board)
    draw.text((20,10),'MONTAGEM · Mage masculino · gesto de conjuração CANDIDATO',font=font,fill='#dfcda7')
    draw.text((20,34),'1:1: espera aprovada → preparação → concentração → liberação visual → retorno → espera',font=small,fill='white')
    draw.text((20,54),'Direita segura o cajado; esquerda gesticula. Sem magia desenhada, lançamento, dano ou cadastro.',font=small,fill='white')
    for i,im in enumerate(allframes):
        board.alpha_composite(tile(im),(40+i*192,90));draw.text((42+i*192,260),labels[i],font=small,fill='white')
    board.alpha_composite(scene(frames[2]),(20,350));draw.text((20,324),'1:1 · jogador e fundo existentes; gesto montado',font=small,fill='#dfcda7')
    draw.text((20,550),'Ponto visual proposto: quadro2, atualização22.',font=small,fill='white')
    draw.text((20,574),'Palma esquerda: célula '+str(release_point)+'.',font=small,fill='white')
    draw.text((20,598),'44 atualizações; referência temporal a60fps.',font=small,fill='white')
    draw.text((20,622),'Não é evento de lançamento ou efeito.',font=small,fill='white')
    draw.text((20,670),'MAGSPL: uso original não confirmado.',font=small,fill='#dfcda7')
    for i,im in enumerate(frames):
        x,y=480+(i%2)*384,350+(i//2)*350
        board.alpha_composite(tile(im).resize((384,320),Image.Resampling.NEAREST),(x,y));draw.text((x,y-22),PHASES[i]+' · 2×',font=small,fill='white')
    draw.text((20,1080),'Montagem externa; gesto deliberadamente adaptado. Avaliação visual pendente; testes manuais adiados.',font=small,fill='#dfcda7')
    boardpath=D/'prancha-conjuracao-1x1-2x.png';board.save(boardpath)
    animation=[]
    for im,label in zip(allframes,labels):
        canvas=Image.new('RGBA',(960,660),'#293039');d=ImageDraw.Draw(canvas)
        d.text((20,8),'MONTAGEM · conjuração CANDIDATA · '+label,font=small,fill='#dfcda7')
        s=scene(im);canvas.alpha_composite(s,(20,55));canvas.alpha_composite(s.resize((920,340),Image.Resampling.NEAREST),(20,275))
        d.text((20,235),'1:1 acima / 2× abaixo · sem magia, efeito, lançamento ou execução do jogo',font=small,fill='white');animation.append(canvas.convert('RGB'))
    strip=Image.new('RGB',(960*6,660))
    for i,im in enumerate(animation):strip.paste(im,(960*i,0))
    palette=strip.quantize(colors=256);indexed=[im.quantize(palette=palette,dither=Image.Dither.NONE) for im in animation]
    gif=D/'cast-preview.gif';gifms=[400,170,200,170,200,400]
    indexed[0].save(gif,save_all=True,append_images=indexed[1:],duration=gifms,loop=0,disposal=2,optimize=False)
    apng=D/'cast-preview.png';pngms=[400,167,200,167,200,400]
    animation[0].save(apng,save_all=True,append_images=animation[1:],duration=pngms,loop=0,disposal=0,blend=0)
    record=dict(status='candidata aguardando avaliação visual',
                method='Generated articulated poses; component isolation alpha>16, one shared proportional premultiplied LANCZOS density, shoe-axis/support placement. No drawing, warping, mirroring, pose interpolation or effects.',
                master=dict(file=MASTER.relative_to(R).as_posix(),sha256=sha(MASTER),size=list(raw.size)),
                candidate=dict(file=OUT.relative_to(R).as_posix(),sha256=sha(OUT),size=[768,160],cell=[192,160],support=152),
                transforms=transforms,visualRelease=release,
                approvedIdle=dict(file=IDLE.relative_to(R).as_posix(),sha256=sha(IDLE),bookendPixelsUnchanged=True),
                motion=dict(file='doc/arte/mage-v01/cast-motion.json',sha256=sha(D/'cast-motion.json'),ticks=TICKS,totalTicks=44,impact=None),
                board=dict(file=boardpath.relative_to(R).as_posix(),sha256=sha(boardpath),background=BACKGROUND.relative_to(R).as_posix(),backgroundSha256=sha(BACKGROUND),nativeCellCrop=[304,226,496,386],sceneCrop=[100,230,560,400],candidateSceneOffset=[204,-4]),
                previews=[dict(file=gif.relative_to(R).as_posix(),sha256=sha(gif),durationsMs=gifms),dict(file=apng.relative_to(R).as_posix(),sha256=sha(apng),durationsMs=pngms)],
                limits=['candidate visual evaluation pending','fine finger/face/wood detail merges at88px','no game, functional cast, effects, spell selection or personal save tests'])
    dump(D/'cast-exports.json',record)
    print(json.dumps(dict(candidate=record['candidate'],boxes=[x['occupiedBox'] for x in transforms],staffAxisPx=[x['approximateStaffAxisFinalPx'] for x in transforms],release=release),ensure_ascii=False))


if __name__=='__main__':
    main()
