"""Technical export of the single generated south Mage; battle assets are read-only.
No procedural painting, other directions, animation sheet or runtime registration.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import hashlib
import json

R = Path(__file__).resolve().parents[1]
SRC = R / 'art/masters/mage-v01/map-source.png'
OUT = R / 'art/candidates/mage-v01/$Arena_mage_south_v01.png'
DOC = R / 'doc/arte/mage-v01'
BOARD = DOC / 'prancha-mapa-1x1-2x.png'
BG = R / 'doc/evidencias/hammerfell-dungeon39/11-encontro-goblin.png'

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(SRC).convert('RGBA')
    a = im.getchannel('A')
    if a.getextrema()[0] != 0:
        raise ValueError('Master requires real alpha.')
    mask = a.point(lambda v: 255 if v > 16 else 0)
    box = mask.getbbox()
    # This window excludes the rod at image-left and retains hood crown/shoes.
    window = (400, 0, im.width, im.height)
    body = mask.crop(window).getbbox()
    if box is None or body is None:
        raise ValueError('Empty character.')
    top, bottom = body[1], body[3]
    scale = 52 / (bottom - top)
    fig = im.crop(box)
    size = (round(fig.width * scale), round(fig.height * scale))
    fig = fig.resize(size, Image.Resampling.LANCZOS)
    pixels = sorted(x for y in range((top + bottom) // 2, bottom)
                    for x in range(400, im.width) if a.getpixel((x, y)) > 128)
    pivot = pixels[len(pixels) // 2]
    dest = (32 - round((pivot - box[0]) * scale), 76 - round((bottom - box[1]) * scale))
    if dest[0] < 0 or dest[1] < 0 or dest[0] + fig.width > 64 or dest[1] + fig.height > 80:
        raise ValueError('Figure or rod would be clipped.')
    cell = Image.new('RGBA', (64, 80), (0, 0, 0, 0))
    cell.alpha_composite(fig, dest)
    cell.save(OUT)
    full = Image.open(BG).convert('RGBA')
    # Montage only: cover goblin with adjacent floor, leaving the player untouched.
    full.paste(full.crop((440, 238, 484, 276)), (386, 238))
    crop = (336, 258, 640, 370)
    scene = full.crop(crop)
    at = (136, -7)
    bounds = cell.getchannel('A').getbbox()
    assert at[0] + bounds[0] >= 0 and at[1] + bounds[1] >= 0
    assert at[0] + bounds[2] <= scene.width and at[1] + bounds[3] <= scene.height
    scene.alpha_composite(cell, at)
    board = Image.new('RGBA', (1000, 520), '#2b3036')
    draw = ImageDraw.Draw(board)
    font = ImageFont.truetype(str(R / 'fonts/mplus-1m-regular.ttf'), 15)
    def label(at, text, color='#D8CCAF'):
        draw.text(at, text, fill=color, font=font)
    label((16, 8), 'MONTAGEM · Mage ao sul · mapa candidato aguardando avaliação visual', '#A58A55')
    label((16, 29), 'Combate e identidade aprovados em 40e93c6; esta pose não é um evento funcional.')
    board.alpha_composite(scene, (16, 64))
    label((16, 186), '1:1 · jogador existente à esquerda; candidato à direita')
    board.alpha_composite(scene.resize((608, 224), Image.Resampling.NEAREST), (16, 224))
    label((16, 480), 'Mesmo recorte 2× proporcional · sem caminhada ou integração')
    board.alpha_composite(cell.resize((192, 240), Image.Resampling.NEAREST), (720, 64))
    label((720, 320), 'Pose isolada 3×')
    board.save(BOARD)
    record = dict(status='mapa candidato aguardando avaliação visual',
                  master=dict(file=SRC.relative_to(R).as_posix(), size=list(im.size), sha256=sha(SRC), alphaRange=list(a.getextrema())),
                  transform=dict(alphaThreshold=16, sourceBox=list(box), bodyMeasurementWindow=list(window),
                                 bodyTop=top, bodyBottom=bottom, bodyPivotSourceX=pivot, scale=scale,
                                 resizedFigure=list(size), destination=list(dest), method='proportional LANCZOS, body height, no drawing/reflection/recolor'),
                  candidate=dict(file=OUT.relative_to(R).as_posix(), size=[64, 80], bodyHeight=52, support=76, occupiedBox=list(bounds), sha256=sha(OUT)),
                  board=dict(file=BOARD.relative_to(R).as_posix(), sha256=sha(BOARD), source=BG.relative_to(R).as_posix(), sourceSha256=sha(BG),
                             crop=list(crop), candidateOffset=list(at), normalPlacement=[16,64], enlargedPlacement=[16,224], enlargement=2),
                  battleApproval='40e93c609c6adb236abe4e55856239f02fa27c10; unchanged, not regenerated')
    (DOC / 'map-exports.json').write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(record, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
