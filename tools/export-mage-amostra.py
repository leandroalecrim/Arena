"""Technical export of ONE generated Mage idle pose; does not draw/generate a character.

Reads the unchanged painted master and existing project screenshot. Writes candidates
outside img/ and a labelled inspection montage. No map pose, sheet or runtime data.
The body-height measurement window is specific to this master: it excludes the
staff at image-left but retains the hood crown and both body support extrema.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
MASTER = ROOT / 'art/masters/mage-v01/battle-source.png'
OUT = ROOT / 'art/candidates/mage-v01/Arena_Combat_mage_idle_v01.png'
DOC = ROOT / 'doc/arte/mage-v01'
BOARD = DOC / 'prancha-combate-1x1-2x.png'
BACKDROP = ROOT / 'doc/evidencias/hammerfell-dungeon39/12-combate-goblin.png'
CELL = (192, 160)
SUPPORT, BODY_HEIGHT = 152, 88


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    DOC.mkdir(parents=True, exist_ok=True)
    image = Image.open(MASTER).convert('RGBA')
    alpha = image.getchannel('A')
    if alpha.getextrema()[0] != 0:
        raise ValueError('Master must contain real transparent pixels.')
    mask = alpha.point(lambda v: 255 if v > 16 else 0)
    full = mask.getbbox()
    # Measured on this master, not inferred from the staff or an armor template.
    body_window = (400, 0, image.width, image.height)
    body = mask.crop(body_window).getbbox()
    if full is None or body is None:
        raise ValueError('Empty character.')
    body_top = body[1]
    body_bottom = body[3]
    scale = BODY_HEIGHT / (body_bottom - body_top)
    figure = image.crop(full)
    resized = (round(figure.width * scale), round(figure.height * scale))
    figure = figure.resize(resized, Image.Resampling.LANCZOS)
    # Median of the opaque lower body, excluding the thin staff. No reflection,
    # recoloring, anatomical edits or squeezing to fit the cell.
    pivot_pixels = sorted(x for y in range((body_top + body_bottom) // 2, body_bottom)
                          for x in range(body_window[0], image.width) if alpha.getpixel((x, y)) > 128)
    pivot = pivot_pixels[len(pivot_pixels) // 2]
    x = CELL[0] // 2 - round((pivot - full[0]) * scale)
    y = SUPPORT - round((body_bottom - full[1]) * scale)
    if x < 0 or y < 0 or x + figure.width > CELL[0] or y + figure.height > CELL[1]:
        raise ValueError('Character or staff would be clipped.')
    cell = Image.new('RGBA', CELL, (0, 0, 0, 0))
    cell.alpha_composite(figure, (x, y))
    cell.save(OUT)

    # Inspection montage only: the source crop contains the player and background,
    # excluding the original goblin and message window. It is not an in-game Mage.
    crop = (100, 230, 560, 400)
    scene = Image.open(BACKDROP).convert('RGBA').crop(crop)
    at = (204, -4)
    bounds = cell.getchannel('A').getbbox()
    assert at[0] + bounds[0] >= 0 and at[1] + bounds[1] >= 0
    assert at[0] + bounds[2] <= scene.width and at[1] + bounds[3] <= scene.height
    scene.alpha_composite(cell, at)
    board = Image.new('RGBA', (1000, 816), '#2b3036')
    draw = ImageDraw.Draw(board)
    font = ImageFont.truetype(str(ROOT / 'fonts/mplus-1m-regular.ttf'), 15)
    def label(at, text, color='#D8CCAF'):
        draw.text(at, text, fill=color, font=font)
    label((16, 8), 'MONTAGEM · Mage masculino · candidata aguardando avaliação visual', '#A58A55')
    label((16, 29), 'Uma pose estática; não é inimigo funcional em execução.')
    board.alpha_composite(scene, (16, 60))
    label((16, 240), '1:1 · jogador e fundo existentes; candidato sobreposto')
    board.alpha_composite(cell.resize((384, 320), Image.Resampling.NEAREST), (600, 45))
    label((600, 374), 'Candidato 2× proporcional')
    board.alpha_composite(scene.resize((920, 340), Image.Resampling.NEAREST), (16, 420))
    label((16, 780), 'Mesmo recorte 2× proporcional · sem animação, cadastro, efeitos ou integração')
    board.save(BOARD)

    record = dict(status='candidata aguardando avaliação visual',
                  master=dict(file=MASTER.relative_to(ROOT).as_posix(), size=list(image.size),
                              sha256=sha(MASTER), alphaRange=list(alpha.getextrema())),
                  transform=dict(alphaThreshold=16, fullSourceBox=list(full), bodyMeasurementWindow=list(body_window),
                                 bodyTop=body_top, bodyBottom=body_bottom, bodyHeightSource=body_bottom-body_top,
                                 bodyPivotSourceX=pivot, scale=scale, resizedFigure=list(resized), destination=[x, y],
                                 method='Proportional LANCZOS, measured body height; no drawing, reflection or recolor'),
                  candidate=dict(file=OUT.relative_to(ROOT).as_posix(), size=list(CELL), occupiedBox=list(bounds),
                                 bodyHeightTarget=BODY_HEIGHT, support=SUPPORT, sha256=sha(OUT)),
                  board=dict(file=BOARD.relative_to(ROOT).as_posix(), size=list(board.size), sha256=sha(BOARD),
                             source=BACKDROP.relative_to(ROOT).as_posix(), sourceSha256=sha(BACKDROP),
                             sourceCrop=list(crop), candidateOffset=list(at), sourcePlacement=[16, 60],
                             enlargedScenePlacement=[16, 420], enlargement=2, interpolation='NEAREST'),
                  limits=['Single static idle, no runtime registration', 'Staff carried at rest is an adaptation',
                          'Body measured separately from staff', 'Visual and manual evaluation pending'])
    (DOC / 'exports.json').write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(record, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
