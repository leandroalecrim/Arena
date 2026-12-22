"""Exporta a amostra v02 do Spellsword a partir de mestres pintados.

Entradas (geradas fora deste script, conforme doc/arte/spellsword-v02/prompts.json):
  art/masters/spellsword-v02/battle-source.png  uma pose de espera, voltada à esquerda, alfa real
  art/masters/spellsword-v02/map-source.png     uma pose parada, voltada ao sul, alfa real
Saídas: art/candidates/spellsword-v02/ (fora de img/) e pranchas descartáveis em doc/arte/spellsword-v02/.
A v01 reprovada não é lida nem sobrescrita.
Uso: python tools/export-spellsword-v02.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import hashlib, json, sys

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'art/masters/spellsword-v02'
OUT = ROOT / 'art/candidates/spellsword-v02'
DOC = ROOT / 'doc/arte/spellsword-v02'
EVID = ROOT / 'doc/evidencias/hammerfell-dungeon39'
CONTRACTS = {
    'battle': dict(src='battle-source.png', out='Arena_Combat_spellsword_idle_v02.png', cell=(192, 160), ground=152, height=88, cx=96),
    'map': dict(src='map-source.png', out='$Arena_spellsword_south_v02.png', cell=(64, 80), ground=76, height=52, cx=32),
}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def export(c):
    im = Image.open(SRC / c['src']).convert('RGBA')
    a = im.getchannel('A')
    if a.getextrema()[0] == 255:
        sys.exit(f"{c['src']}: sem transparência real")
    box = a.point(lambda v: 255 if v > 16 else 0).getbbox()
    if box is None:
        sys.exit(f"{c['src']}: figura vazia")
    fig = im.crop(box)
    scale = c['height'] / fig.height
    fig = fig.resize((max(1, round(fig.width * scale)), c['height']), Image.LANCZOS)
    cell = Image.new('RGBA', c['cell'], (0, 0, 0, 0))
    # centro horizontal pelo corpo (mediana das colunas opacas da metade inferior), não pela arma
    fa = fig.getchannel('A')
    cols = [x for x in range(fig.width) for y in range(fig.height // 2, fig.height) if fa.getpixel((x, y)) > 128]
    body = sorted(cols)[len(cols) // 2] if cols else fig.width // 2
    x = c['cx'] - body
    y = c['ground'] - fig.height
    if x < 0 or x + fig.width > c['cell'][0] or y < 0:
        sys.exit(f"{c['src']}: figura não cabe na célula {c['cell']}")
    cell.alpha_composite(fig, (x, y))
    cell.save(OUT / c['out'])
    return cell, dict(source=(SRC / c['src']).relative_to(ROOT).as_posix(), sourceSha256=sha(SRC / c['src']), sourceBox=list(box),
                      scale=round(scale, 5), file=(OUT / c['out']).relative_to(ROOT).as_posix(), size=list(c['cell']),
                      ground=c['ground'], alphaBox=list(cell.getchannel('A').getbbox()), sha256=sha(OUT / c['out']))


def label(d, xy, text, fill='#D8CCAF'):
    d.text(xy, text, fill=fill, font=ImageFont.truetype(str(ROOT / 'fonts/mplus-1m-regular.ttf'), 15))


def boards(battle, mapimg):
    tag = 'MONTAGEM DESCARTÁVEL · não é inimigo funcional · v02 candidata, aguardando avaliação visual'
    # combate 1:1: fundo existente sem o goblin (recorte à esquerda dele), jogador e referências de acabamento
    s = Image.new('RGBA', (900, 330), '#2b3036'); d = ImageDraw.Draw(s); label(d, (12, 8), tag, '#A58A55')
    bg = Image.open(EVID / '12-combate-goblin.png').convert('RGBA').crop((100, 230, 560, 400))
    bg.alpha_composite(battle, (300 - 96, 148 - 152)); s.alpha_composite(bg, (12, 36))
    label(d, (12, 212), '1:1 sobre o fundo de combate existente: jogador (captura) e v02')
    ply = Image.open(ROOT / 'img/sv_actors/Arena_Combat_nord_male_r03.png').crop((0, 0, 96, 98))
    war = Image.open(ROOT / 'img/enemies/Arena_Combat_warrior_v01.png').crop((0, 0, 192, 160))
    orc = Image.open(ROOT / 'img/enemies/Arena_Combat_orc_v01.png').crop((0, 0, 192, 128))
    base = 36; floor = base + 152
    s.alpha_composite(ply, (490, floor - 98)); s.alpha_composite(battle, (535, base))
    s.alpha_composite(war, (600, base)); ob = orc.getchannel('A').getbbox(); s.alpha_composite(orc, (700, floor - ob[3]))
    label(d, (490, 236), '1:1 jogador | v02 | Warrior (adiado) | Orc v01')
    s.save(DOC / 'prancha-combate-1x1.png')
    # mapa 1:1 sobre o piso existente, ao lado do jogador (goblins fora do recorte)
    m = Image.open(EVID / '11-encontro-goblin.png').convert('RGBA')
    # Montage only: cover the goblin above the player with adjacent floor. Keep the
    # whole player and candidate visible; the original narrow crop clipped hair.
    m.paste(m.crop((440, 238, 484, 276)), (386, 238))
    m = m.crop((336, 258, 640, 370))
    m.alpha_composite(mapimg, (504 - 336 - 32, 327 - 258 - 76))
    s2 = Image.new('RGBA', (900, 440), '#2b3036'); d2 = ImageDraw.Draw(s2); label(d2, (12, 8), tag, '#A58A55')
    s2.alpha_composite(m, (12, 36)); s2.alpha_composite(m.resize((m.width * 2, m.height * 2), Image.NEAREST), (12, 176))
    label(d2, (12, 414), 'acima 1:1 (jogador à esquerda, de costas) · abaixo 2× proporcional', '#8B8D86')
    s2.save(DOC / 'prancha-mapa-1x1.png')
    # identidade: as duas poses lado a lado em 3×
    s3 = Image.new('RGBA', (820, 520), '#2b3036'); d3 = ImageDraw.Draw(s3); label(d3, (12, 8), tag, '#A58A55')
    s3.alpha_composite(battle.resize((576, 480), Image.NEAREST), (0, 34))
    s3.alpha_composite(mapimg.resize((192, 240), Image.NEAREST), (600, 160))
    label(d3, (600, 410), 'mapa 3×'); label(d3, (180, 496), 'combate 3×')
    s3.save(DOC / 'prancha-identidade.png')


def main():
    for p in (OUT, DOC):
        p.mkdir(parents=True, exist_ok=True)
    battle, rb = export(CONTRACTS['battle'])
    mapimg, rm = export(CONTRACTS['map'])
    boards(battle, mapimg)
    rec = dict(status='v02 candidata, aguardando avaliação visual', battle=rb, map=rm,
               boards={b: sha(DOC / b) for b in ('prancha-combate-1x1.png', 'prancha-mapa-1x1.png', 'prancha-identidade.png')})
    (DOC / 'exports.json').write_text(json.dumps(rec, indent=2, ensure_ascii=False) + '\n', encoding='utf8')
    print(json.dumps(rec, indent=1, ensure_ascii=False))


if __name__ == '__main__':
    main()
