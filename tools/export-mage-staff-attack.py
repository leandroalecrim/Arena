"""Technical packing of generated staff-attack paintings, outside the runtime.

No painting, pose warping, interpolation, reflection or weapon synthesis.
Approved idle/map/walk files are read-only. Requires Pillow/numpy.
"""
from pathlib import Path
import hashlib
import json
import math
from PIL import Image, ImageDraw, ImageFont
from battle_components import cutouts

R = Path(__file__).resolve().parents[1]
D = R / 'doc/arte/mage-v01'
M = R / 'art/masters/mage-v01/staff-attack'
OUT = R / 'art/candidates/mage-v01/Arena_Combat_mage_staff_attack_v01.png'
IDLE = R / 'art/candidates/mage-v01/Arena_Combat_mage_idle_v01.png'
BACKGROUND = R / 'doc/evidencias/hammerfell-dungeon39/12-combate-goblin.png'
TICKS = [12, 12, 10, 14]
NAMES = ['Preparação', 'Aceleração', 'Contato', 'Retorno']


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def dump(p, value):
    p.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def main():
    source = M / 'source-v02.png'
    contact = M / 'contact-source.png'
    raw = Image.open(source).convert('RGBA')
    corrected = Image.open(contact).convert('RGBA')
    assert raw.getchannel('A').getextrema() == (0, 255)
    assert corrected.getchannel('A').getextrema() == (0, 255)
    parts = cutouts(raw, 4, 2)
    single = cutouts(corrected, 1, 1)[0]
    # Measured BODY crown/support, separately from raised staff, in source-v02.
    # One density for the atlas, based on its upright recovered body (525px).
    body_tops = [24, 30, 593, 580]
    support = [544, 544, 1104, 1105]
    pivots = [362.5, 1029, 805.5, 1050]
    scale = 88 / (support[3] - body_tops[3])
    # Contact was corrected in isolation at a different output resolution.
    # Register its 969px BODY to the original 511px contact body, then apply
    # the same atlas density; never fit scale to the weapon or cell width.
    contact_ratio = (support[2] - body_tops[2]) / single[0].height
    contact_tips = [[95, 386], [931, 390]]
    staff_tips = [[[447, 8], [229, 429]], [[734, 80], [1094, 380]],
                  contact_tips, [[961, 615], [881, 1093]]]
    sheet = Image.new('RGBA', (768, 160))
    frames, transforms = [], []
    for index in range(4):
        fig, _, box = single if index == 2 else parts[index]
        density = scale * contact_ratio if index == 2 else scale
        bottom = box[3]
        pivot = pivots[index]
        size = [round(fig.width * density), round(fig.height * density)]
        art = fig.convert('RGBa').resize(size, Image.Resampling.LANCZOS).convert('RGBA')
        dest = [96 - round((pivot - box[0]) * density), 152 - round((bottom - box[1]) * density)]
        assert min(dest) > 0 and dest[0] + size[0] < 192 and dest[1] + size[1] < 160, (index, dest, size)
        cell = Image.new('RGBA', (192, 160))
        cell.alpha_composite(art, dest)
        bounds = cell.getchannel('A').getbbox()
        assert bounds and bounds[3] == 152 and bounds[0] > 0 and bounds[2] < 192
        sheet.alpha_composite(cell, (index * 192, 0))
        frames.append(cell)
        tips = staff_tips[index]
        axis = math.dist(tips[0], tips[1]) * density
        transforms.append(dict(index=index, phase=NAMES[index], source=(contact if index == 2 else source).relative_to(R).as_posix(),
                               sourceIndex=0 if index == 2 else index, sourceBox=box,
                               bodyCrown=box[1] if index == 2 else body_tops[index], bodySupport=bottom,
                               bodyReferenceHeight=969 if index == 2 else support[index]-body_tops[index],
                               pivotSourceX=pivot, scale=density, originalAtlasScale=scale,
                               contactDensityRegistration=contact_ratio if index == 2 else None,
                               resizedFigure=size, destination=dest, occupiedBox=list(bounds),
                               approximateStaffEndpoints=tips, approximateStaffAxisFinalPx=round(axis, 2),
                               rgbaSha256=hashlib.sha256(cell.tobytes()).hexdigest()))
    assert len({im.tobytes() for im in frames}) == 4
    OUT.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(OUT)
    timeline = dict(frames=[dict(rect=[i*192, 0, 192, 160], duration=t) for i,t in enumerate(TICKS)], loop=False, impact=2)
    dump(D / 'staff-attack-motion.json', dict(status='candidata aguardando avaliação visual; sem cadastro',
         file=OUT.relative_to(R).as_posix(), cell=[192, 160], ground=152,
         motion=timeline, reference='Warrior enemies14 strike durations; candidate-only choice, not original Mage timing'))

    idle = Image.open(IDLE).convert('RGBA')
    allframes = [idle] + frames + [idle]
    labels = ['Espera aprovada'] + NAMES + ['Espera aprovada']
    original = Image.open(BACKGROUND).convert('RGBA')
    backdrop = original.crop((304, 226, 496, 386))
    scene_base = original.crop((100, 230, 560, 400))
    font = ImageFont.truetype(str(R / 'fonts/mplus-1m-regular.ttf'), 15)
    small = ImageFont.truetype(str(R / 'fonts/mplus-1m-regular.ttf'), 12)

    def tile(im):
        bg = backdrop.copy(); bg.alpha_composite(im); return bg

    def scene(im):
        bg = scene_base.copy(); bg.alpha_composite(im, (204, -4)); return bg

    board = Image.new('RGBA', (1280, 1140), '#293039')
    draw = ImageDraw.Draw(board)
    draw.text((20, 10), 'MONTAGEM · Mage masculino · UM ataque com cajado · CANDIDATA', font=font, fill='#dfcda7')
    draw.text((20, 34), '1:1: espera aprovada → preparação → aceleração → contato → retorno → espera aprovada', font=small, fill='white')
    draw.text((20, 54), 'Sem cadastro, dano ou efeitos. Célula 192×160; apoio y=152. Cajado e corpo gerados juntos.', font=small, fill='white')
    for i, im in enumerate(allframes):
        board.alpha_composite(tile(im), (40 + i * 192, 90))
        draw.text((42 + i * 192, 260), labels[i], font=small, fill='white')
    board.alpha_composite(scene(frames[2]), (20, 350))
    draw.text((20, 324), '1:1 · jogador e fundo existentes · contato montado', font=small, fill='#dfcda7')
    draw.text((20, 552), 'Ciclo de ataque: 12/12/10/14 atualizações.', font=small, fill='white')
    draw.text((20, 576), 'Prévia a 60 fps; GIF arredonda a 10 ms.', font=small, fill='white')
    draw.text((20, 600), 'Comparar continuidade com a espera.', font=small, fill='white')
    draw.text((20, 650), 'Inspeção não é aprovação visual.', font=small, fill='#dfcda7')
    for i, im in enumerate(frames):
        x, y = 480 + (i % 2) * 384, 350 + (i // 2) * 350
        board.alpha_composite(tile(im).resize((384, 320), Image.Resampling.NEAREST), (x, y))
        draw.text((x, y - 22), NAMES[i] + ' · 2× proporcional', font=small, fill='white')
    draw.text((20, 1080), 'Montagem externa; não é combate em execução. Testes manuais adiados; avaliação desta animação pendente.', font=small, fill='#dfcda7')
    boardpath = D / 'prancha-ataque-cajado-1x1-2x.png'; board.save(boardpath)

    animation = []
    for im, name in zip(allframes, labels):
        canvas = Image.new('RGBA', (960, 660), '#293039'); d=ImageDraw.Draw(canvas)
        d.text((20, 8), 'MONTAGEM · Mage · ataque com cajado CANDIDATO · ' + name, font=small, fill='#dfcda7')
        s=scene(im); canvas.alpha_composite(s, (20, 55))
        canvas.alpha_composite(s.resize((920, 340), Image.Resampling.NEAREST), (20, 275))
        d.text((20, 235), '1:1 acima / 2× abaixo · sem execução do jogo · espera aprovada intacta', font=small, fill='white')
        animation.append(canvas.convert('RGB'))
    strip=Image.new('RGB',(960*6,660))
    for i, im in enumerate(animation):strip.paste(im,(960*i,0))
    palette=strip.quantize(colors=256)
    indexed=[im.quantize(palette=palette,dither=Image.Dither.NONE) for im in animation]
    gifpath=D/'staff-attack-preview.gif'; durations=[400,200,200,170,230,400]
    indexed[0].save(gifpath,save_all=True,append_images=indexed[1:],duration=durations,loop=0,disposal=2,optimize=False)
    # Lossless APNG retains the source colors and millisecond precision.
    apng=D/'staff-attack-preview.png'
    animation[0].save(apng,save_all=True,append_images=animation[1:],duration=[400,200,200,167,233,400],loop=0,disposal=0,blend=0)
    record=dict(status='candidata aguardando avaliação visual',
                method='Component isolation alpha>16; premultiplied proportional LANCZOS; body-density registration and foot-pivot/support placement. No painting, pose interpolation, mirroring, warping or synthetic staff.',
                candidate=dict(file=OUT.relative_to(R).as_posix(),size=[768,160],cell=[192,160],support=152,sha256=sha(OUT)),
                masters=[dict(file=p.relative_to(R).as_posix(),sha256=sha(p)) for p in [source,contact]],
                transforms=transforms,approvedIdle=dict(file=IDLE.relative_to(R).as_posix(),sha256=sha(IDLE),bookendPixelsUnchanged=True),
                motion=dict(file='doc/arte/mage-v01/staff-attack-motion.json',sha256=sha(D/'staff-attack-motion.json'),ticks=TICKS,totalTicks=48,impactIndex=2,scope='artifact timing only; no action effects or runtime registration'),
                board=dict(file=boardpath.relative_to(R).as_posix(),sha256=sha(boardpath),background=BACKGROUND.relative_to(R).as_posix(),backgroundSha256=sha(BACKGROUND),nativeCellCrop=[304,226,496,386],sceneCrop=[100,230,560,400],candidateSceneOffset=[204,-4]),
                previews=[dict(file=gifpath.relative_to(R).as_posix(),sha256=sha(gifpath),durationsMs=durations),dict(file=apng.relative_to(R).as_posix(),sha256=sha(apng),durationsMs=[400,200,200,167,233,400])],
                limits=['visual evaluation pending','only staff melee; no other motions or functional Mage','staff apparent axis varies modestly by pose; small-scale grip/wood detail requires owner evaluation','no manual game test'])
    dump(D/'staff-attack-exports.json',record)
    print(json.dumps(dict(candidate=record['candidate'],boxes=[f['occupiedBox'] for f in transforms],staffAxisPx=[f['approximateStaffAxisFinalPx'] for f in transforms]),ensure_ascii=False))


if __name__ == '__main__':
    main()
