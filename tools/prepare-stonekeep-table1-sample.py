"""One TABLE1 candidate export and isolated review boards. No game data writes.
Original pixels and comparison containing them remain in ignored tmp/.
Requires the existing original-review palette reader/index via ARENA_REFERENCE_ROOT.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import os, json, struct, hashlib

R = Path(__file__).resolve().parents[1]
C = Path(os.environ.get('ARENA_REFERENCE_ROOT', str(R.parent.parent / 'Arena')))
original = Path(os.environ.get('ARENA_ORIGINAL', 'D:/SteamLibrary/steamapps/common/The Elder Scrolls Arena/ARENA'))
temp = R / 'tmp/stonekeep-table1'
temp.mkdir(parents=True, exist_ok=True)
out = R / 'doc/arte/stonekeep-table1-v01'
candidate = R / 'art/candidates/stonekeep-table1-v01'
out.mkdir(parents=True, exist_ok=True)
candidate.mkdir(parents=True, exist_ok=True)
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
# Reuse only the existing palette/image function definitions, not its extraction loops.
reader = C / 'tmp/original-review/decode-consult.py'
ns = {'Image': Image, 'pal': (original / 'PAL.COL').read_bytes()[8:]}
assert len(ns['pal']) == 768
reader_defs = reader.read_text(encoding='utf8').split('report=[]')[0]
exec(reader_defs[reader_defs.index('def rle'):], ns)
idx_path = C / 'tmp/original-review/index.json'
idx = json.loads(idx_path.read_text(encoding='utf8'))
rec = next(r for r in idx if r['name'] == 'TABLE1.IMG')
archive = (original / 'GLOBAL.BSA').read_bytes()
raw = archive[rec['offset']:rec['offset'] + rec['size']]
ox, oy, w, h, flags, count = struct.unpack('<6H', raw[:12])
assert (w, h, flags, count) == (69, 35, 0, 2415)
assert len(raw) - 12 == count == w * h
reference = ns['image'](raw[12:], w, h)
reference.save(temp / 'TABLE1.IMG.png')
active_path = R / 'img/tilesets/Arena_Rihad_Interiors_V01_D.png'
atlas = Image.open(active_path).convert('RGBA')
active = atlas.crop((96, 0, 192, 96))
counter = atlas.crop((192, 0, 336, 48))
active.save(temp / 'active-table.png')
counter.save(temp / 'active-counter.png')
guild_path = R / 'img/tilesets/Arena_Winterhold_Guild_V01_D.png'
assert Image.open(guild_path).convert('RGBA').crop((0, 192, 96, 288)).tobytes() == active.tobytes(), 'Guild reuses same art'
master_path = R / 'art/masters/stonekeep-table1-v01/table1-alpha-source.png'
master = Image.open(master_path).convert('RGBA')
assert master.size == (1536, 1024)
# Crop technical alpha fringe only; retain source RGBA. No repainting/warping.
bbox = master.getchannel('A').point(lambda a: 255 if a > 8 else 0).getbbox()
crop_box = (bbox[0]-2, bbox[1]-2, bbox[2]+2, bbox[3]+2)
crop = master.crop(crop_box)
scale = 92 / crop.width
size = (92, round(crop.height * scale))
small = crop.convert('RGBa').resize(size, Image.Resampling.LANCZOS).convert('RGBA')
cell = Image.new('RGBA', (96, 96))
offset = ((96-size[0])//2, 94-size[1])
cell.alpha_composite(small, offset)
cell.save(candidate / 'table1-ew.png')
assert cell.getpixel((0, 0))[3] == 0 and cell.getpixel((95, 95))[3] == 0
font = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 17)
smallfont = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 14)

def board(include_original):
    b = Image.new('RGBA', (1000, 540), '#20272d')
    d = ImageDraw.Draw(b)
    d.text((18, 12), 'PRANCHA / MONTAGEM — TABLE1 — candidata aguardando avaliação', font=font, fill='white')
    labels = ['Original: 69×35; frontal', 'Mesa ativa: 96×96; redonda', 'Amostra: 96×96; eixo L–O']
    items = [reference if include_original else None, active, cell]
    for i, (label, im) in enumerate(zip(labels, items)):
        x = 20 + i*325
        d.text((x, 54), label, font=smallfont, fill='#e7d8bb')
        if im is not None:
            b.alpha_composite(im, (x+110-im.width//2, 90))
            enlarged = im.resize((im.width*3, im.height*3), Image.Resampling.NEAREST)
            b.alpha_composite(enlarged, (x+(300-enlarged.width)//2, 228))
        else:
            d.text((x, 102), 'Pixels originais somente em tmp/.', font=smallfont, fill='white')
            d.text((x, 129), 'Retangular, tábuas e pernas;', font=smallfont, fill='white')
            d.text((x, 153), 'sem aro ou mug; forma simples.', font=smallfont, fill='white')
        d.text((x, 200), 'Acima 1:1 / abaixo 3× (nearest)', font=smallfont, fill='#afbbc3')
    return b.convert('RGB')

board(True).save(temp / 'comparacao-original.png')
board(False).save(out / 'comparacao.png')
# Isolated context montage from an existing game capture. No map recreation or event.
context_source = R / 'doc/evidencias/stonekeep-barris/mif55-32-norte.png'
floor = Image.open(context_source).convert('RGBA').crop((180, 390, 468, 582))
hero_path = R / 'img/characters/$Arena_breton_female_r02.png'
hero_sheet = Image.open(hero_path).convert('RGBA')
cw, ch = hero_sheet.width//3, hero_sheet.height//4
hero = hero_sheet.crop((cw, 0, cw*2, ch))
context = floor.copy()
context.alpha_composite(cell, (96, 48))
context.alpha_composite(hero, (48-cw//2, 144-ch))
preview = Image.new('RGBA', (960, 710), '#20272d')
d = ImageDraw.Draw(preview)
d.text((18, 12), 'MONTAGEM ISOLADA — não é objeto em execução nem ocorrência cadastrada', font=font, fill='white')
d.text((18, 46), 'Escala 1:1; piso/personagem ativos', font=smallfont, fill='#e7d8bb')
preview.alpha_composite(context, (18, 76))
d.text((330, 46), 'Mesma montagem 2× (nearest)', font=smallfont, fill='#e7d8bb')
preview.alpha_composite(context.resize((576, 384), Image.Resampling.NEAREST), (330, 76))
d.text((18, 332), 'Proposta de base: 2×1 tiles; NÃO implementada', font=smallfont, fill='#e7d8bb')
grid = Image.new('RGBA', (96, 96), '#667279')
grid.alpha_composite(cell)
gd = ImageDraw.Draw(grid)
gd.rectangle((0, 48, 95, 95), outline='#e8be72', width=1)
gd.line((48, 48, 48, 95), fill='#e8be72')
gd.line((44, 94, 52, 94), fill='#b5e6ee')
grid = grid.resize((288, 288), Image.Resampling.NEAREST)
preview.alpha_composite(grid, (18, 366))
for i, line in enumerate(['PNG 96×96; apoio visível (48,94).', 'Âncora do canvas no piso: (48,96).',
                           'Retângulo físico proposto: x0..96 / y48..96.', 'Centro entre duas colunas: alinhar pelo canto da grade.',
                           'Não usar como collider automático de um evento central.', 'Adaptação futura de colocação depende de aprovação.',
                           'Sem colisão, interação, loot ou mapa alterado.']):
    d.text((330, 490+i*25), line, font=smallfont, fill='white')
preview.convert('RGB').save(out / 'preview.png')
inventory = json.loads((R / 'doc/evidencias/stonekeep-revisao-residual/revisao.json').read_text(encoding='utf8'))
tables = next(f for f in inventory['families'] if f['resource'] == 'TABLE1.IMG')
assert tables['count'] == 32
files = ['art/masters/stonekeep-table1-v01/table1-source.png',
         'art/masters/stonekeep-table1-v01/table1-alpha-source.png',
         'art/candidates/stonekeep-table1-v01/table1-ew.png',
         'doc/arte/stonekeep-table1-v01/prompts.json',
         'doc/arte/stonekeep-table1-v01/comparacao.png', 'doc/arte/stonekeep-table1-v01/preview.png']
manifest = {
    'baseDevelop': 'bded0fc3dee8caec24670fa83f18cb9479e44c1d',
    'branch': 'feature/m02-stonekeep-table1-amostra', 'status': 'One candidate awaiting visual assessment; no runtime integration',
    'original': {'file': 'TABLE1.IMG', **rec, 'sha256': hashlib.sha256(raw).hexdigest(), 'size': [w, h],
                 'headerOffsets': [ox, oy], 'decode': '12-byte header, flags0, raw palette indices; existing PAL.COL image reader',
                 'paletteSha256': sha(original / 'PAL.COL'), 'reader': 'tmp/original-review/decode-consult.py definitions',
                 'readerSha256': sha(reader), 'indexSha256': sha(idx_path), 'pixels': 'Only ignored tmp/stonekeep-table1',
                 'comparisonLocalOnly': 'tmp/stonekeep-table1/comparacao-original.png'},
    'reuse': {'table': {'path': str(active_path.relative_to(R)), 'rect': [96, 0, 192, 96], 'sha256': sha(active_path),
                       'decision': 'Rejected for TABLE1: round metal-rimmed table differs from simple rectangular plank top with legs.',
                       'state': 'Active interiors; owner visual evaluation deferred'},
              'guild': {'path': str(guild_path.relative_to(R)), 'rect': [0, 192, 96, 288], 'samePixels': True, 'independentAlternative': False},
              'counter': {'rect': [192, 0, 336, 48], 'decision': 'Rejected: service-counter top, bottle/trim, no matching table legs/shape; no artistic replacement from crop.'}},
    'export': {'cropBox': crop_box, 'cropCriterion': 'alpha>8 bounding box plus2px; source alpha pixels otherwise unchanged',
               'size': size, 'cell': [96, 96], 'offset': offset, 'alphaBBox': cell.getbbox(),
               'scaling': 'Proportional premultiplied-alpha Lanczos; no stretching, recolor or procedural drawing',
               'orientation': 'Long axis E-W, elevated orthogonal southern view; camera adaptation, not original placement direction',
               'canvasAnchor': [48, 96], 'visibleSupport': [48, 94],
               'proposedPhysicalRect': [0, 48, 96, 48], 'collisionImplemented': False,
               'placementLimit': 'Even two-tile width needs grid-left origin; native one-tile event centre alone would be offset24px. No placement mechanism designed or changed.'},
    'positionsConsulted': [q['original'] for q in tables['positions']], 'quantity': 32,
    'orientationLimit': 'Source flat is billboard-like; no encoded E-W orientation inferred. Adjacent MIF cells project3tiles apart. All32 footprints/wall cases unvalidated.',
    'TABLE3': 'Separate family,5positions; not sampled or treated as equivalent',
    'context': {'source': str(context_source.relative_to(R)), 'crop': [180, 390, 468, 582], 'sha256': sha(context_source),
                'hero': str(hero_path.relative_to(R)), 'heroSha256': sha(hero_path), 'method': 'Static crop/composite only, not a modified map or runtime screenshot of the candidate'},
    'files': {f: {'sha256': sha(R/f), 'bytes': (R/f).stat().st_size} for f in files}
}
(out / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n', encoding='utf8')
print('Exported ONE96x96 candidate, two versioned review boards; original pixel comparison only in tmp/.')
