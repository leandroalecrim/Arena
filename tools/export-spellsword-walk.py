"""Pack generated Spellsword walking paintings; never draw, mirror or synthesize poses.

Candidates/previews only. No img/, game data or registration is written.
Run from any directory with Pillow/numpy and the existing battle_components helper.
"""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
import hashlib
import json
import statistics

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from battle_components import cutouts

R = Path(__file__).resolve().parents[1]
DOC = R / 'doc/arte/spellsword-walk-v01'
MASTER = R / 'art/masters/spellsword-walk-v01'
OUT = R / 'art/candidates/spellsword-walk-v01/$Arena_spellsword_walk_v01.png'
APPROVED = DOC / 'referencias/approved-south.png'
BG = R / 'doc/evidencias/hammerfell-dungeon39/11-encontro-goblin.png'
ROWS = [('south', 'Sul', 2), ('west', 'Oeste', 4), ('east', 'Leste', 6), ('north', 'Norte', 8)]
CYCLE = [0, 1, 2, 1]


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def head_pivot(im):
    # Median of solid head pixels in upper quarter: independent of cape/stride width.
    a = np.asarray(im.getchannel('A'))
    ys, xs = np.where(a[:max(1, im.height // 4)] > 128)
    return float(np.median(xs))


def save_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    previews = DOC / 'walk-preview'
    previews.mkdir(parents=True, exist_ok=True)
    approved = Image.open(APPROVED).convert('RGBA')
    approved_bounds = approved.getchannel('A').getbbox()
    south_pivot = approved_bounds[0] + head_pivot(approved.crop(approved_bounds))
    sheet = Image.new('RGBA', (192, 320))
    frames, transforms = [], []
    for row, (name, label, direction) in enumerate(ROWS):
        path = MASTER / (name + '-source.png')
        source = Image.open(path).convert('RGBA')
        alpha_min, alpha_max = source.getchannel('A').getextrema()
        assert alpha_min == 0 and alpha_max >= 250, (name, 'alpha')
        count = 2 if name == 'south' else 3
        parts = cutouts(source, count, count)
        # Sword stays vertically inside body support/crown in the selected masters.
        # One proportional scale per SOURCE MASTER, never a separate per-frame resize.
        if name in ('west', 'east'):
            correction = MASTER / (name + '-opposite-source.png')
            replacement = cutouts(Image.open(correction).convert('RGBA'), 1, 1)[0]
            parts[2] = replacement
        scale = 52 / statistics.median(part[0].height for part in (parts[:2] if name in ('west','east') else parts))
        rowframes, rowrecord = [], []
        for pattern in range(3):
            if name == 'south' and pattern == 1:
                cell = approved.copy()
                record = dict(pattern=pattern, reuse=APPROVED.relative_to(R).as_posix(),
                              sha256=sha(APPROVED), method='exact RGBA pixels, no transform')
            else:
                index = (0 if pattern == 0 else 1) if name == 'south' else pattern
                fig, _, box = parts[index]
                original = fig
                frame_scale = 52 / fig.height if name in ('west','east') and pattern == 2 else scale
                size = (round(fig.width * frame_scale), round(fig.height * frame_scale))
                fig = fig.convert('RGBa').resize(size, Image.Resampling.LANCZOS).convert('RGBA')
                target = south_pivot if name == 'south' else 32
                dest = (round(target - head_pivot(original) * frame_scale), 76 - size[1])
                assert min(dest) >= 0 and dest[0] + size[0] <= 64 and dest[1] + size[1] <= 80, (name, pattern, dest, size)
                cell = Image.new('RGBA', (64, 80))
                cell.alpha_composite(fig, dest)
                record = dict(pattern=pattern, source=(correction if name in ('west','east') and pattern == 2 else path).relative_to(R).as_posix(), sourceIndex=(0 if name in ('west','east') and pattern == 2 else index), sourceBox=box,
                              bodyHeightSource=original.height, headPivotSource=head_pivot(original),
                              proportionalScale=frame_scale, resizedFigure=list(size), destination=list(dest))
            bounds = cell.getchannel('A').getbbox()
            assert bounds and bounds[0] > 0 and bounds[1] > 0 and bounds[2] < 64 and bounds[3] == 76, (name, pattern, bounds)
            record.update(occupiedBox=list(bounds), occupiedHeight=bounds[3] - bounds[1],
                          rgbaSha256=hashlib.sha256(cell.tobytes()).hexdigest())
            sheet.alpha_composite(cell, (pattern * 64, row * 80))
            rowframes.append(cell)
            rowrecord.append(record)
        frames.append(rowframes)
        transforms.append(dict(direction=direction, name=name, source=path.relative_to(R).as_posix(),
                               sourceSha256=sha(path), scalePerRow=scale, frames=rowrecord))
    sheet.save(OUT)
    assert np.array_equal(np.asarray(sheet.crop((64, 0, 128, 80))), np.asarray(approved))
    assert len({r['rgbaSha256'] for row in transforms for r in row['frames']}) == 12

    # Existing project floor ONLY as montage backdrop, never part of the candidate.
    floor = Image.open(BG).convert('RGBA').crop((440, 280, 488, 328))

    def background(size):
        im = Image.new('RGBA', size)
        for y in range(0, size[1], 48):
            for x in range(0, size[0], 48):
                im.alpha_composite(floor, (x, y))
        return im

    font = ImageFont.truetype(str(Path('C:/Windows/Fonts/arial.ttf')), 15)
    small = ImageFont.truetype(str(Path('C:/Windows/Fonts/arial.ttf')), 12)
    board = Image.new('RGBA', (1060, 1120), '#282e35')
    d = ImageDraw.Draw(board)
    d.text((20, 12), 'MONTAGEM · Spellsword masculino · caminhada CANDIDATA', font=font, fill='#dfcfae')
    d.text((20, 34), 'Fora do runtime. Sul central = pose aprovada intacta. 3 quadros/direção; ciclo 0–1–2–1.', font=small, fill='white')
    d.text((20, 56), 'Esquerda 1:1; direita 3× proporcional. Piso existente apenas para leitura; sem integração.', font=small, fill='white')
    native = background((192, 320))
    native.alpha_composite(sheet)
    board.alpha_composite(native, (70, 100))
    board.alpha_composite(native.resize((576, 960), Image.Resampling.NEAREST), (414, 100))
    for row, (_, label, _) in enumerate(ROWS):
        d.text((15, 130 + row * 80), label, font=small, fill='white')
        d.text((350, 210 + row * 240), label, font=small, fill='white')
    d.text((70, 84), '0       1       2', font=small, fill='white')
    d.text((414, 84), '0                    1                    2', font=small, fill='white')
    d.text((20, 458), 'Sul aprovado 1:1 / 3×', font=small, fill='white')
    anchor = background((64, 80)); anchor.alpha_composite(approved)
    board.alpha_composite(anchor, (35, 490))
    board.alpha_composite(anchor.resize((192, 240), Image.Resampling.NEAREST), (125, 490))
    d.text((20, 764), 'Espada: direita anatômica', font=small, fill='#dfcfae')
    d.text((20, 788), 'Sul: esquerda da imagem', font=small, fill='white')
    d.text((20, 812), 'Norte: direita da imagem', font=small, fill='white')
    d.text((20, 836), 'Oeste: braço distante', font=small, fill='white')
    d.text((20, 860), 'Leste: braço próximo', font=small, fill='white')
    d.text((20, 900), 'Sem espelhamento de poses.', font=small, fill='white')
    d.text((20, 1080), 'Avaliação visual e testes manuais adiados. Apoio y=76; corpo ~52 px. Nenhum cadastro funcional.', font=small, fill='#dfcfae')
    boardpath = DOC / 'prancha-caminhada-1x1-3x.png'
    board.save(boardpath)

    preview_records = []
    for row, (name, label, direction) in enumerate(ROWS):
        animation = []
        for pattern in CYCLE:
            scene = Image.new('RGBA', (360, 330), '#282e35')
            sd = ImageDraw.Draw(scene)
            sd.text((10, 8), 'MONTAGEM · ' + label + ' · candidata', font=small, fill='#dfcfae')
            sd.text((10, 28), '1:1 e 3× · 200 ms/quadro · 0–1–2–1', font=small, fill='white')
            tile = background((64, 80)); tile.alpha_composite(frames[row][pattern])
            scene.alpha_composite(tile, (20, 85))
            scene.alpha_composite(tile.resize((192, 240), Image.Resampling.NEAREST), (145, 64))
            animation.append(scene.convert('RGB'))
        # One shared palette, avoiding per-frame quantization flicker.
        palette_strip = Image.new('RGB', (360 * 4, 330))
        for i, im in enumerate(animation):
            palette_strip.paste(im, (360 * i, 0))
        palette = palette_strip.quantize(colors=256)
        indexed = [im.quantize(palette=palette, dither=Image.Dither.NONE) for im in animation]
        gif = previews / (name + '.gif')
        indexed[0].save(gif, save_all=True, append_images=indexed[1:], duration=200, loop=0, disposal=2, optimize=False)
        check = Image.open(gif)
        durations = []
        for i in range(check.n_frames):
            check.seek(i); durations.append(check.info['duration'])
        assert check.n_frames == 4 and durations == [200] * 4
        preview_records.append(dict(direction=direction, file=gif.relative_to(R).as_posix(), sha256=sha(gif),
                                    frameCount=4, cycle=CYCLE, durationsMs=durations, loopMs=800,
                                    timing='native moveSpeed3 equivalent at60fps; artifact only, not game execution'))

    record = dict(status='caminhada candidata aguardando avaliação visual',
                  method='Generated painted poses; component isolation alpha>16, proportional premultiplied-alpha LANCZOS once per source master, head pivot/support alignment. No drawing, pose warping, recolor, reflection or interpolation.',
                  bodyMeasurement='head crown to lowest shoe; sword inside this vertical span in selected sources',
                  candidate=dict(file=OUT.relative_to(R).as_posix(), size=[192, 320], cell=[64, 80], sha256=sha(OUT), alphaRange=list(sheet.getchannel('A').getextrema())),
                  approvedSouth=dict(file=APPROVED.relative_to(R).as_posix(), sha256=sha(APPROVED), pattern1PixelIdentical=True),
                  transforms=transforms, generatedMasters=[dict(file=p.relative_to(R).as_posix(),sha256=sha(p)) for p in sorted(MASTER.glob('*.png'))],
                  board=dict(file=boardpath.relative_to(R).as_posix(), sha256=sha(boardpath), floorSource=BG.relative_to(R).as_posix(), floorSourceSha256=sha(BG), floorCrop=[440, 280, 488, 328]),
                  previews=preview_records)
    save_json(DOC / 'walk-exports.json', record)
    print(json.dumps(dict(sheet=record['candidate'], heights=[[f['occupiedHeight'] for f in row['frames']] for row in transforms], previews=len(preview_records)), ensure_ascii=False))


if __name__ == '__main__':
    main()
