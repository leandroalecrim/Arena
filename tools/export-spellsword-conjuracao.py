"""Explicit packing of generated paintings only; never writes runtime or sources.

Reuses cutouts and the Mage staff-attack packing/preview convention.
No drawing, pose warping, weapon synthesis, reflection or interpolation.
"""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
import hashlib
import json
import math
from PIL import Image, ImageDraw, ImageFont
from battle_components import cutouts

R = Path(__file__).resolve().parents[1]
D = R / 'doc/arte/spellsword-conjuracao-v01'
SOURCE = R / 'art/masters/spellsword-conjuracao-v01/source.png'
OUT = R / 'art/candidates/spellsword-conjuracao-v01/Arena_Combat_spellsword_cast_v01.png'
IDLE = R / 'doc/arte/spellsword-walk-v01/referencias/approved-battle.png'
BG = R / 'doc/evidencias/hammerfell-dungeon39/12-combate-goblin.png'
NAMES = ['Preparação', 'Concentração', 'Liberação visual', 'Recuperação']
TICKS = [10, 12, 10, 12]


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def dump(p, v):
    p.write_text(json.dumps(v, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def main():
    raw = Image.open(SOURCE).convert('RGBA')
    assert raw.getchannel('A').getextrema() == (0, 255)
    parts = cutouts(raw, 4, 2)
    # Body crowns exclude raised blade; manually inspected in the source atlas.
    crowns = [15, 14, 672, 673]
    supports = [607, 607, 1265, 1266]
    # Common registration per atlas column preserves source stance across gesture.
    pivots = [361, 950, 361, 950]
    blade_axes = [[[199,333],[14,392]],[[786,333],[601,393]],
                  [[199,994],[15,1050]],[[786,994],[601,1050]]]
    scale = 88 / (supports[3] - crowns[3])
    sheet = Image.new('RGBA', (768, 160))
    frames, records = [], []
    for i, (fig, _, box) in enumerate(parts):
        size = [round(fig.width * scale), round(fig.height * scale)]
        art = fig.convert('RGBa').resize(size, Image.Resampling.LANCZOS).convert('RGBA')
        dest = [96 - round((pivots[i]-box[0])*scale), 152-size[1]]
        assert min(dest) > 0 and dest[0]+size[0] < 192 and dest[1]+size[1] < 160, (i, dest, size)
        cell = Image.new('RGBA', (192, 160)); cell.alpha_composite(art, dest)
        box_out = cell.getchannel('A').getbbox()
        assert box_out[3] == 152
        sheet.alpha_composite(cell, (i*192, 0)); frames.append(cell)
        records.append(dict(index=i, phase=NAMES[i], source=SOURCE.relative_to(R).as_posix(),
            sourceBox=box, bodyCrownSource=crowns[i], supportSource=supports[i], pivotSource=pivots[i],
            scale=scale, bodyHeightIndicator=round((supports[i]-crowns[i])*scale,2),
            approximateBladeEndpointsSource=blade_axes[i],
            apparentBladeAxisIndicatorPx=round(math.dist(*blade_axes[i])*scale,2),
            resizedFigure=size, destination=dest, occupiedBox=list(box_out),
            rgbaSha256=hashlib.sha256(cell.tobytes()).hexdigest()))
    OUT.parent.mkdir(parents=True, exist_ok=True); sheet.save(OUT)
    motion=dict(frames=[dict(rect=[i*192,0,192,160],duration=t) for i,t in enumerate(TICKS)],loop=False,impact=None)
    release_source=[148,791]; tr=records[2]
    release_point=[tr['destination'][j]+round((release_source[j]-tr['sourceBox'][j])*scale) for j in range(2)]
    dump(D/'motion.json',dict(status='candidate only, not registered',file=OUT.relative_to(R).as_posix(),cell=[192,160],ground=152,motion=motion,visualRelease=dict(index=2,tick=22,sourcePoint=release_source,cellPoint=release_point,meaning='empty anatomical left palm; proposed visual point only; no functional launch'),
        timing='Mage cast presentation precedent 10/12/10/12; impact null, candidate-only, no original timing or gameplay claim'))
    idle = Image.open(IDLE).convert('RGBA')
    allframes = [idle]+frames+[idle]
    labels = ['Espera aprovada']+NAMES+['Espera aprovada']
    original = Image.open(BG).convert('RGBA')
    backdrop = original.crop((304,226,496,386))
    def tile(im):
        bg=backdrop.copy(); bg.alpha_composite(im); return bg
    font = ImageFont.truetype('C:/Windows/Fonts/arial.ttf',15)
    small = ImageFont.truetype('C:/Windows/Fonts/arial.ttf',12)
    board = Image.new('RGBA',(1220,980),'#293039'); draw=ImageDraw.Draw(board)
    draw.text((18,10),'MONTAGEM · Spellsword · gesto de conjuração · CANDIDATA',font=font,fill='#dfcda7')
    draw.text((18,34),'1:1: espera aprovada → preparação → concentração → gesto → recuperação → espera aprovada',font=small,fill='white')
    draw.text((18,54),'Sem cadastro ou efeitos. Célula192×160; corpo~88px; apoio152; espada na direita anatômica.',font=small,fill='white')
    for i, im in enumerate(allframes):
        board.alpha_composite(tile(im),(30+i*192,86));draw.text((32+i*192,254),labels[i],font=small,fill='white')
    for i, im in enumerate(frames):
        x,y=30+(i%2)*590,310+(i//2)*328
        board.alpha_composite(tile(im).resize((384,320),Image.Resampling.NEAREST),(x,y))
        draw.text((x+392,y+20),NAMES[i]+' 2×',font=small,fill='#dfcda7')
    draw.text((18,956),'Montagem externa; não é combate em execução. Fluidez/anatomia/arma aguardam avaliação visual.',font=small,fill='#dfcda7')
    boardpath=D/'prancha-conjuracao-1x1-2x.png';board.save(boardpath)
    animation=[]
    for im,label in zip(allframes,labels):
        scene=Image.new('RGBA',(650,410),'#293039');sd=ImageDraw.Draw(scene)
        sd.text((12,10),'MONTAGEM · conjuração candidata · sem execução no jogo',font=font,fill='#dfcda7')
        sd.text((12,35),label+' · 1:1 e 2× proporcional',font=small,fill='white')
        scene.alpha_composite(tile(im),(20,125));scene.alpha_composite(tile(im).resize((384,320),Image.Resampling.NEAREST),(245,65))
        animation.append(scene.convert('RGB'))
    strip=Image.new('RGB',(650*6,410))
    for i,im in enumerate(animation):strip.paste(im,(650*i,0))
    palette=strip.quantize(colors=256)
    indexed=[im.quantize(palette=palette,dither=Image.Dither.NONE) for im in animation]
    gif=D/'preview.gif'; durations=[400,170,200,170,200,400]
    indexed[0].save(gif,save_all=True,append_images=indexed[1:],duration=durations,loop=0,disposal=2,optimize=False)
    record=dict(status='candidate awaiting visual approval',method='alpha>16 component isolation; one proportional premultiplied Lanczos density for entire atlas; common column pivot and support; no procedural art',
        candidate=dict(file=OUT.relative_to(R).as_posix(),sha256=sha(OUT),size=[768,160],cell=[192,160]),
        master=dict(file=SOURCE.relative_to(R).as_posix(),sha256=sha(SOURCE),size=list(raw.size)),
        approvedIdle=dict(file=IDLE.relative_to(R).as_posix(),sha256=sha(IDLE),exactReuseBeforeAfter=True),transforms=records,
        board=dict(file=boardpath.relative_to(R).as_posix(),sha256=sha(boardpath)),
        preview=dict(file=gif.relative_to(R).as_posix(),sha256=sha(gif),frames=6,durationsMs=durations),
        backdrop=dict(file=BG.relative_to(R).as_posix(),sha256=sha(BG),crop=[304,226,496,386]),
        limits=['Geometric indicators do not certify anatomy, grip or fluidity','Apparent blade length changes with orientation; endpoints manually estimated, not automatic approval','No spell/effect/launch, runtime, damage, target or timing registration'])
    dump(D/'exports.json',record)
    print(json.dumps(dict(candidate=record['candidate'],bodyHeightIndicators=[f['bodyHeightIndicator'] for f in records],bladeIndicators=[f['apparentBladeAxisIndicatorPx'] for f in records]),ensure_ascii=False))


if __name__ == '__main__':
    main()
