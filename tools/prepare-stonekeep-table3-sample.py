"""One TABLE3 art candidate and static review montages; never writes game files.
Original pixels/boards stay in ignored tmp/. Reuses the existing palette reader.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import hashlib, json, os, struct

R = Path(__file__).resolve().parents[1]
C = Path(os.environ.get('ARENA_REFERENCE_ROOT', str(R.parent.parent / 'Arena')))
original = Path(os.environ.get('ARENA_ORIGINAL', 'D:/SteamLibrary/steamapps/common/The Elder Scrolls Arena/ARENA'))
temp = R / 'tmp/stonekeep-table3'
out = R / 'doc/arte/stonekeep-table3-v01'
candidate = R / 'art/candidates/stonekeep-table3-v01'
for p in [temp, out, candidate]:
    p.mkdir(parents=True, exist_ok=True)
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
reader = C / 'tmp/original-review/decode-consult.py'
definitions = reader.read_text(encoding='utf8').split('report=[]')[0]
ns = {'Image': Image, 'pal': (original / 'PAL.COL').read_bytes()[8:]}
assert len(ns['pal']) == 768
exec(definitions[definitions.index('def rle'):], ns)
index_path = C / 'tmp/original-review/index.json'
rec = next(r for r in json.loads(index_path.read_text(encoding='utf8')) if r['name'] == 'TABLE3.IMG')
inf_path = C / 'tmp/stonekeep-review/STKEEP1-decoded.txt'
registry = []
for line in inf_path.read_text(encoding='utf8').split('@FLATS', 1)[1].split('@TEXT', 1)[0].splitlines()[1:]:
    q = line.strip()
    if q and not q.startswith((';', '*', '@')):
        registry.append(q.split()[0].upper().lstrip('-'))
assert registry[47] == 'TABLE3.IMG' and registry[46] == 'TABLE1.IMG'
archive = (original / 'GLOBAL.BSA').read_bytes()
raw = archive[rec['offset']:rec['offset'] + rec['size']]
ox, oy, w, h, flags, count = struct.unpack('<6H', raw[:12])
assert (w, h, flags, count) == (84, 42, 0, 3528)
assert len(raw) - 12 == count == w * h
reference = ns['image'](raw[12:], w, h)
reference.save(temp / 'TABLE3.IMG.png')

table1_path = R / 'img/characters/!Arena_Stonekeep_Table1_V01.png'
table1 = Image.open(table1_path).convert('RGBA')
assert sha(table1_path) == 'e811c812d0adfac498384c3f9f22c96f1916a383d70320318a4a5b7f9cf1b1e7'
atlas_path = R / 'img/tilesets/Arena_Rihad_Interiors_V01_D.png'
atlas = Image.open(atlas_path).convert('RGBA')
round_table = atlas.crop((96, 0, 192, 96))
counter = atlas.crop((192, 0, 336, 48))
guild_path = R / 'img/tilesets/Arena_Winterhold_Guild_V01_D.png'
assert Image.open(guild_path).convert('RGBA').crop((0, 192, 96, 288)).tobytes() == round_table.tobytes()

master_path = R / 'art/masters/stonekeep-table3-v01/table3-source.png'
master = Image.open(master_path).convert('RGBA')
assert master.getextrema()[3][0] == 0 and master.getextrema()[3][1] == 255
bbox = master.getchannel('A').point(lambda a: 255 if a > 8 else 0).getbbox()
crop_box = (bbox[0] - 2, bbox[1] - 2, bbox[2] + 2, bbox[3] + 2)
assert min(crop_box) >= 0 and crop_box[2] <= master.width and crop_box[3] <= master.height
crop = master.crop(crop_box)
size = (112, round(crop.height * 112 / crop.width))
small = crop.convert('RGBa').resize(size, Image.Resampling.LANCZOS).convert('RGBA')
cell = Image.new('RGBA', (144, 96))
offset = ((144 - size[0]) // 2, 94 - size[1])
assert offset[1] >= 2
cell.alpha_composite(small, offset)
cell.save(candidate / 'table3-ew.png')
font = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 17)
sf = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 14)

def comparison(include_original):
    board = Image.new('RGBA', (1500, 650), '#263039')
    d = ImageDraw.Draw(board)
    d.text((18, 12), 'PRANCHA / COMPARAÇÃO — TABLE3: uma candidata, aguardando avaliação', font=font, fill='white')
    entries = [
        ('Original TABLE3: 84×42', reference if include_original else None,
         ['Fonte frontal; tampo alongado;', 'pedestal abaulado e pés radiais.', 'Pixels originais apenas em tmp/.']),
        ('TABLE1 aprovada: 96×96', table1,
         ['Pernas simples; outra família.', 'Imagem e contrato aprovados.', 'Preservada, sem alteração.']),
        ('Pousada/Guilda: 96×96', round_table,
         ['Redonda, aro e caneca.', 'Guilda usa os mesmos pixels.', 'Ativas; avaliação visual adiada.']),
        ('Balcão ativo: 144×48', counter,
         ['Peça de atendimento, com adereço.', 'Sem o pedestal da referência.', 'Reuso inadequado para TABLE3.']),
        ('Candidata TABLE3: 144×96', cell,
         ['Pedestal central, madeira rubra.', 'Uma orientação, sem cadastro.', 'Aguardando avaliação visual.'])]
    for i, (label, im, notes) in enumerate(entries):
        x = 12 + i * 298
        d.text((x, 55), label, font=sf, fill='#eddbb8')
        d.text((x, 193), '1:1 acima / 2× abaixo (nearest)', font=sf, fill='#adbcc6')
        if im is not None:
            board.alpha_composite(im, (x + (288 - im.width) // 2, 85))
            enlarged = im.resize((im.width * 2, im.height * 2), Image.Resampling.NEAREST)
            board.alpha_composite(enlarged, (x + (288 - enlarged.width) // 2, 230))
        else:
            d.text((x, 90), 'Referência original omitida do Git.', font=sf, fill='white')
            d.text((x, 120), 'Comparação com pixels em tmp/.', font=sf, fill='white')
        for n, line in enumerate(notes):
            d.text((x, 490 + n * 26), line, font=sf, fill='white')
    return board.convert('RGB')

comparison(True).save(temp / 'comparacao-original.png')
comparison(False).save(out / 'comparacao.png')
context_path = R / 'doc/evidencias/stonekeep-table1-campanha/mif26-34-sul.png'
floor_rect = (480, 288, 768, 480)  # Native grid-aligned empty floor, no original pixels.
floor = Image.open(context_path).convert('RGBA').crop(floor_rect)
hero_path = R / 'img/characters/$Arena_breton_female_r02.png'
sheet = Image.open(hero_path).convert('RGBA')
cw, ch = sheet.width // 3, sheet.height // 4
hero = sheet.crop((cw, 0, 2 * cw, ch))
context = floor.copy()
context.alpha_composite(cell, (48, 48))
context.alpha_composite(hero, (216 - cw // 2, 144 - ch))
preview = Image.new('RGBA', (960, 810), '#263039')
d = ImageDraw.Draw(preview)
d.text((18, 12), 'PREVIEW / MONTAGEM ISOLADA — não é objeto em execução', font=font, fill='white')
d.text((18, 47), 'Escala 1:1 — piso/personagem ativos', font=sf, fill='#eddbb8')
d.text((330, 47), 'Mesma montagem 2× (nearest)', font=sf, fill='#eddbb8')
preview.alpha_composite(context, (18, 76))
preview.alpha_composite(context.resize((576, 384), Image.Resampling.NEAREST), (330, 76))
grid = Image.new('RGBA', cell.size, '#647078')
grid.alpha_composite(cell)
gd = ImageDraw.Draw(grid)
gd.rectangle((0, 48, 143, 95), outline='#e9bd73', width=1)
for x in [48, 96]:
    gd.line((x, 48, x, 95), fill='#e9bd73')
gd.line((68, 94, 76, 94), fill='#b5e6ee')
d.text((18, 495), 'Base 3×1 proposta, NÃO implementada (2×)', font=sf, fill='#eddbb8')
preview.alpha_composite(grid.resize((288, 192), Image.Resampling.NEAREST), (18, 525))
light = Image.new('RGBA', cell.size, '#ddd8c9')
light.alpha_composite(cell)
d.text((330, 495), 'Alfa sobre fundo claro / 2×', font=sf, fill='#eddbb8')
preview.alpha_composite(light.resize((288, 192), Image.Resampling.NEAREST), (330, 525))
for i, line in enumerate(['Canvas 144×96; largura exportada 112 px; âncora (72,96); apoio y94.',
                          'Laranja: base conservadora proposta; não deriva automaticamente do alfa.',
                          'Sem evento, colisão, interação, loot ou alteração de mapa.']):
    d.text((18, 735 + i * 22), line, font=sf, fill='white')
preview.convert('RGB').save(out / 'preview.png')

inventory = json.loads((R / 'doc/evidencias/stonekeep-revisao-residual/revisao.json').read_text(encoding='utf8'))
family = next(f for f in inventory['families'] if f['resource'] == 'TABLE3.IMG')
layers_path = C / 'tmp/stonekeep-review/39699021-layers.json'
layers = json.loads(layers_path.read_text(encoding='utf8'))
m = json.loads((R / 'data/Map015.json').read_text(encoding='utf8'))
positions = []
for q in family['positions']:
    x, y = q['map015']
    a, b = q['original']
    assert [x, y] == [3 + 3 * (89 - a), 3 + 3 * b]
    assert layers['MAP1'][b][a] == 0x802f and q['flat'] == 47
    positions.append({'original': q['original'], 'map015': [x, y], 'map1': '0x802f',
                      'flor': hex(layers['FLOR'][b][a]),
                      'adjacentRegions5x3': [[m['data'][(5 * m['height'] + yy) * m['width'] + xx]
                                             for xx in range(x - 2, x + 3)] for yy in range(y - 1, y + 2)],
                      'nearbyEvents5x3': [e['id'] for e in m['events'] if e and abs(e['x'] - x) <= 2 and abs(e['y'] - y) <= 1],
                      'status': 'Reference only; no placement, circulation or collision validation'})
assert len(positions) == 5
files = ['art/masters/stonekeep-table3-v01/table3-initial-source.png',
         'art/masters/stonekeep-table3-v01/table3-source.png',
         'art/candidates/stonekeep-table3-v01/table3-ew.png',
         'doc/arte/stonekeep-table3-v01/prompts.json',
         'doc/arte/stonekeep-table3-v01/comparacao.png', 'doc/arte/stonekeep-table3-v01/preview.png']
manifest = {
    'baseDevelop': '3dd1621ad7574705bbaa979f5f827217baa8e761', 'branch': 'feature/m02-stonekeep-table3-amostra',
    'status': 'One candidate pending owner visual approval; no runtime integration',
    'original': {'file': 'TABLE3.IMG', **rec, 'sha256': hashlib.sha256(raw).hexdigest(), 'dimensions': [w, h],
                 'archiveSha256': hashlib.sha256(archive).hexdigest(), 'infCacheSha256': sha(inf_path), 'flat': 47,
                 'headerGraphicOffsetsNotMIF': [ox, oy], 'flags': flags, 'decode': 'Existing PAL.COL indexed-image reader; raw indices after 12-byte header',
                 'reader': 'tmp/original-review/decode-consult.py definitions', 'readerSha256': sha(reader),
                 'indexSha256': sha(index_path), 'paletteSha256': sha(original / 'PAL.COL'),
                 'layersCacheSha256': sha(layers_path), 'mifSha256': sha(original / '39699021.MIF'),
                 'pixels': 'Only ignored tmp/stonekeep-table3; not distributed'},
    'reuse': {'table1': {'path': str(table1_path.relative_to(R)), 'sha256': sha(table1_path),
                         'decision': 'Different simple legs/utility construction; approved finish/camera reference only'},
              'round': {'path': str(atlas_path.relative_to(R)), 'rect': [96, 0, 96, 96], 'sha256': sha(atlas_path),
                        'decision': 'Round rim/cup differ from rectangular pedestal table; visual evaluation deferred'},
              'guild': {'path': str(guild_path.relative_to(R)), 'rect': [0, 192, 96, 96], 'samePixelsAsRound': True, 'sha256': sha(guild_path)},
              'counter': {'path': str(atlas_path.relative_to(R)), 'rect': [192, 0, 144, 48], 'decision': 'Service counter/accessory, no central pedestal; not equivalent'}},
    'export': {'masterSize': list(master.size), 'cropBox': list(crop_box), 'cropCriterion': 'alpha>8 bounding box plus2px; no repainting/warping',
               'proportionalSize': list(size), 'offsetInCanvas': list(offset), 'cell': [144, 96], 'alphaBBox': list(cell.getbbox()),
               'scaling': 'Proportional premultiplied-alpha Lanczos; no recolor or separate-axis scaling',
               'orientation': 'E-W long axis, front S; orthogonal adaptation of original frontal billboard',
               'canvasAnchor': [72, 96], 'visibleSupportY': 94,
               'proposedPhysicalRect': [0, 48, 144, 48], 'collisionImplemented': False,
               'proposedLogicalAnchor': 'Centre tile (x,y); cells(x-1,y),(x,y),(x+1,y), renderOffset0; proposal only',
               'widthReason': '112px vs92px TABLE1 approximately preserves84:69 original width ratio; not proof of world units',
               'consumerLimit': 'Current TABLE1 singleFrame96 contract does not consume144; future explicit extension/prototype required, none implemented'},
    'positionsConsulted': positions,
    'interpretations': ['Wood species/construction of hidden feet not established; radial cross-base is artistic interpretation.',
                        'Number of hidden original supports and precise carving unknown; no canonical functional effect inferred.',
                        'New camera, painted wear and scale are project adaptations, not original observed gameplay.'],
    'context': {'source': str(context_path.relative_to(R)), 'crop': list(floor_rect), 'sha256': sha(context_path),
                'hero': str(hero_path.relative_to(R)), 'heroSha256': sha(hero_path),
                'candidateOffset': [48, 48], 'heroAnchor': [216, 144],
                'method': 'Static montage from existing native game floor, not actual TABLE3 in game'},
    'files': {f: {'sha256': sha(R / f), 'bytes': (R / f).stat().st_size} for f in files}
}
(out / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
print('One144x96 TABLE3 candidate; transparent export and two static boards. Original comparison only in tmp/.')
