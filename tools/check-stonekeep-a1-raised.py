"""Read-only, bounded diagnosis of the four pending A1 raised cells.

Reuses the existing layer/INF/height consultations; does not decode or extract
original assets. Default: JSON to stdout. --write records only the diagnosis.
No game, generator, collision, state or personal save is modified.
"""
from pathlib import Path
from collections import deque
import argparse
import hashlib
import json
import struct

ROOT = Path(__file__).resolve().parents[1]
BASE = '97ea6376b7da0cef2a24caa43f3ddff8cf6e9cc3'
TARGET = ROOT / 'doc/evidencias/stonekeep-a1-elevados/diagnostico.json'
read = lambda p: json.loads(p.read_text(encoding='utf-8'))
sha = lambda b: hashlib.sha256(b).hexdigest()
world = lambda p: (3 + 3 * (89 - p[0]), 3 + 3 * p[1])


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--consultation-root', type=Path, default=Path(r'D:/RPG Maker MV/Projects/Arena'))
    ap.add_argument('--write', action='store_true')
    args = ap.parse_args()
    consult = args.consultation_root.resolve()
    original = Path(r'D:/SteamLibrary/steamapps/common/The Elder Scrolls Arena/ARENA')
    mif = (original / '39699021.MIF').read_bytes()
    prior = read(ROOT / 'doc/evidencias/stonekeep-acessos-finais-v01/fonte-verificada.json')
    assert sha(mif) == prior['source']['sha256']
    assert struct.unpack_from('<HH', mif, 27) == (90, 90)
    layers = read(consult / 'tmp/stonekeep-review/39699021-layers.json')
    for name, expected in prior['layers'].items():
        raw = struct.pack('<8100H', *(v for row in layers[name] for v in row))
        assert len(raw) == expected['decodedBytes'] and sha(raw) == expected['sha256']

    heights = read(consult / 'tmp/stonekeep-review/height-tables-consultation.json')
    exe = (original / 'ACD.EXE').read_bytes()
    unpacked = (consult / 'tmp/warrior/exe-unpacked.bin').read_bytes()
    assert sha(exe) == heights['exeSHA256'] and sha(unpacked) == heights['unpackedSHA256']
    arrays = struct.unpack_from('<56h', unpacked, int(heights['boxArraysOffset'], 16))
    assert arrays == struct.unpack_from('<56h', unpacked, 0x48604)
    assert list(arrays[:8]) == heights['heightsInterior']
    assert list(arrays[24:40]) == heights['thicknessesInterior']

    inf = (consult / 'tmp/stonekeep-review/STKEEP1.INF').read_bytes()
    archive = (original / 'GLOBAL.BSA').read_bytes()
    entry = next(p for p in read(consult / 'tmp/original-review/index.json') if p['name'].upper() == 'STKEEP1.INF')
    assert inf == archive[entry['offset']:entry['offset'] + entry['size']]
    inf_text = (consult / 'tmp/stonekeep-review/STKEEP1-decoded.txt').read_text(encoding='utf-8')
    assert '*CEILING 150' in inf_text and '*CEILING 150 ' not in inf_text
    assert '*BOXCAP 0\nflcas_a1.img' in inf_text
    assert '*BOXSIDE 8\n*BOXCAP 10\n*DOOR 2\ncasf.set' in inf_text
    format_file = consult / 'tmp/original-review/MapGeneration.cpp'
    prior_a1 = read(ROOT / 'doc/evidencias/m02-stonekeep-a1-oeste/fontes.json')
    expected_format = next(p['sha256'] for p in prior_a1['consulted'] if p['file'] == 'tmp/original-review/MapGeneration.cpp')
    assert sha(format_file.read_bytes()) == expected_format

    source = read(ROOT / 'doc/mapas/STONEKEEP_A1_OESTE_M02.json')
    assert {tuple(p['sourceOriginal']) for p in source['underStructureCandidates']} == {(x, 8) for x in range(83, 87)}
    for p in source['underStructureCandidates']:
        x, y = p['sourceOriginal']
        assert p['view'] == [89 - x, y]
        assert p['mapRaw'] == layers['MAP1'][y][x] and p['floorRaw'] == layers['FLOR'][y][x]
    mp = read(ROOT / 'data/Map015.json')
    cfg = read(ROOT / 'data/ArenaStonekeepWhole.json')
    flags = read(ROOT / 'data/Tilesets.json')[mp['tilesetId']]['flags']
    w, h = mp['width'], mp['height']
    at = lambda p, z: mp['data'][(z * h + p[1]) * w + p[0]]
    region = lambda p: at(p, 5)

    def passable(p, bit):
        # Native tile-stack flags only; event occupancy/quest state not simulated.
        for z in (3, 2, 1, 0):
            flag = flags[at(p, z)]
            if flag & 0x10:
                continue
            if flag & bit == 0:
                return True
            if flag & bit == bit:
                return False
        return False

    roi = (81, 4, 87, 9)
    xmin, ymax = world((roi[2], roi[3]))
    xmax, ymin = world((roi[0], roi[1]))
    inside = lambda p: xmin - 1 <= p[0] <= xmax + 1 and ymin - 1 <= p[1] <= ymax + 1
    directions = [(0, -1, 8, 1), (1, 0, 4, 2), (0, 1, 1, 8), (-1, 0, 2, 4)]
    anchor = world((83, 4))  # Existing "ilha dos ghouls" point, not a new access.
    assert anchor == (21, 15) and region(anchor) == 4
    queue, parent = deque([anchor]), {anchor: None}
    while queue:
        p = queue.popleft()
        for dx, dy, bit, reverse in directions:
            q = (p[0] + dx, p[1] + dy)
            if inside(q) and q not in parent and region(q) in (4, 5) and passable(p, bit) and passable(q, reverse):
                parent[q] = p
                queue.append(q)

    def route(end):
        assert end in parent
        result = []
        while end is not None:
            result.append(list(end))
            end = parent[end]
        return list(reversed(result))

    def check_detour(chain):
        assert all(layers['MAP1'][y][x] == 0 for x, y in chain)
        for a, b in zip(chain, chain[1:]):
            assert abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1
            p, end = world(a), world(b)
            dx = (end[0] > p[0]) - (end[0] < p[0])
            dy = (end[1] > p[1]) - (end[1] < p[1])
            _, _, bit, reverse = next(d for d in directions if d[:2] == (dx, dy))
            while p != end:
                q = (p[0] + dx, p[1] + dy)
                assert region(p) in (4, 5) and region(q) in (4, 5)
                assert passable(p, bit) and passable(q, reverse)
                p = q
        return [list(p) for p in chain]

    def cell(p):
        x, y = p
        return {'original': list(p), 'view': [89 - x, y], 'map015Center': list(world(p)),
                'map1': f'0x{layers["MAP1"][y][x]:04x}', 'flor': f'0x{layers["FLOR"][y][x]:04x}',
                'region': region(world(p))}

    targets = {(x, 8) for x in range(83, 87)}
    blocks, borders = [], []
    for p in sorted(targets):
        r = cell(p)
        raw = layers['MAP1'][p[1]][p[0]]
        assert raw in (0x1008, 0x1908) and layers['FLOR'][p[1]][p[0]] == 0x0d00
        hi, ti = (raw >> 8) & 7, (raw >> 11) & 15
        bottom, thick = arrays[hi], arrays[24 + ti]
        cx, cy = world(p)
        footprint = [(x, y) for y in range(cy - 1, cy + 2) for x in range(cx - 1, cx + 2)]
        assert all(region(q) == 1 and not any(passable(q, bit) for bit in (1, 2, 4, 8)) for q in footprint)
        r.update(heightIndex=hi, thicknessIndex=ti, baseUnits=bottom, thicknessUnits=thick, topUnits=bottom + thick,
                 footprint=[cx - 1, cy - 1, cx + 1, cy + 1], blockedTiles=9,
                 classification='indeterminado',
                 representation='confirmed partial-height box projected conservatively as blocked 2D footprint; functional loss not demonstrated',
                 swimmingClearance='unknown: offsets do not establish swimmer position/body clearance in a wet chasm')
        blocks.append(r)
        for dx, dy, direction in [(0, -1, 'norte'), (0, 1, 'sul'), (-1, 0, 'leste MV'), (1, 0, 'oeste MV')]:
            q = (p[0] + dx, p[1] + dy)
            if q in targets:
                continue
            b = cell(q)
            assert b['map1'] == '0x0000' and b['flor'] in ('0x0600', '0x0d00')
            assert b['region'] == (5 if b['flor'] == '0x0d00' else 4)
            path = route(world(q))
            b.update(block=list(p), direction=direction, classification='correto na projeção do piso/água aberto',
                     reachableFromExistingAnchor=True, roundTripStatic=True, tileSteps=len(path) - 1)
            borders.append(b)
    assert len(borders) == 10 and sum(p['blockedTiles'] for p in blocks) == 36
    assert not [p for p in cfg['doors'] if 81 <= p['sourceOriginal'][0] <= 87 and 4 <= p['sourceOriginal'][1] <= 9]
    assert len(cfg['encounters']['entries']) == 180 and len(cfg['doors']) == 70 and len(cfg['treasures']) == 22
    recovery = read(ROOT / 'data/ArenaRecovery.json')
    assert len([p for p in recovery['restPoints'] if p['mapId'] == 15]) == 6
    detours = [check_detour([(83, 7), (82, 7), (82, 8), (82, 9), (83, 9)]),
               check_detour([(86, 7), (87, 7), (87, 8), (87, 9), (86, 9)])]
    report = {
        'baseDevelop': BASE, 'scope': 'Only four A1 raised cells MIF83..86,8 and their ten cardinal borders; local graph MIF81..87,4..9',
        'sources': {'mif': {'file': '39699021.MIF', 'sha256': sha(mif)},
                    'cachedLayersMatchPriorReadback': prior['layers'], 'priorReadback': 'doc/evidencias/stonekeep-acessos-finais-v01/fonte-verificada.json',
                    'heightTables': {'cache': 'tmp/stonekeep-review/height-tables-consultation.json',
                                     'cacheSha256': sha((consult / 'tmp/stonekeep-review/height-tables-consultation.json').read_bytes()),
                                     'exeSHA256': heights['exeSHA256'], 'unpackedSHA256': heights['unpackedSHA256'],
                                     'boxArraysOffset': heights['boxArraysOffset'], 'mirrorOffset': '0x48604'},
                    'heightArraysMirrorMatched': True,
                    'inf': {'file': 'STKEEP1.INF', 'sha256': sha(inf), 'decodedCacheSha256': sha(inf_text.encode()),
                            'cap0': 'FLCAS_A1.IMG', 'side8': 'CASF.SET (declaration #4)', 'ceiling': 150, 'boxScaleField': None},
                    'formatInterpretation': {'project': 'OpenTESArena', 'commit': '4f11a858f401ea23b2211e2d0485cadb58b32296', 'fileSha256': expected_format,
                                             'limit': 'auxiliary format/shape interpretation, not original movement observation'},
                    'reuse': 'Existing MIF/INF/EXE consultations only; no fresh extraction, decoding or original asset composition'},
        'coordinates': {'original': 'zero-based MIF X/Y; view u=89-X, v=Y', 'map015': 'center=(3+3*u,3+3*Y); footprint center+-1',
                        'scale': 'one source cell=3x3 tiles; one MV tile=48px', 'compass': 'MIF X+1 becomes MV west; Y+1 remains south'},
        'blocks': blocks, 'borders': borders,
        'access': {'existingAnchor': {'original': [83, 4], 'map015': list(anchor), 'priorEvidence': 'doc/evidencias/m02-stonekeep-a1-oeste/resultado.json'},
                   'localRoiOriginal': list(roi), 'doorsInLocalRoi': 0, 'directCrossingCurrentlyBlocked': True,
                   'localApproachPaths': [{'original': list(p), 'map015': route(world(p))} for p in [(83, 7), (83, 9), (82, 8), (87, 8)]],
                   'detoursSourceCells': detours,
                   'limit': 'Static two-sided native tile flags and active water region, no events/physics/resources or new browser/DOS walk simulated. Existing main-to-anchor evidence reused.'},
        'certainty': {'files': 'four non-regular raised records on continuous FLOR13; verified height array values and ten open borders',
                      'interpretation': 'bases0/12, thickness19/25, tops19/37 according to the existing format interpretation; not a blanket full-height wall',
                      'observed': 'No new DOS or browser observation; old adapted access/ghoul evidence does not prove crossing these boxes',
                      'adaptation': 'No functional correction justified yet; keep conservative collision. Do not flatten tops or apply the dry base75 underpass rule.'},
        'classificationSummary': {'pendingBlocksIndeterminate': 4, 'provenMissingFunctionalPassages': 0, 'openBordersMatchingProjection': 10,
                                  'notClaimed': 'No proof that the boxes are impassable, dispensable or traversable in the original'},
        'nextBoundedEvidence': {'types': ['0x1008', '0x1908'], 'routeExamples': [[[83, 7], [83, 8], [83, 9]], [[84, 7], [84, 8], [84, 9]]],
                                'need': 'Observe both directions, actual water/swimmer height and whether travel is below, above or blocked; use only an isolated existing original checkpoint if available',
                                'conditionalCorrection': 'Only a proved connection of one source cell (3x3 footprint), retaining cover/lateral collisions; geometry on-hold in this diagnosis'},
        'preserved': {'encounters': 180, 'doors': 70, 'treasures': 22, 'restPoints': 6, 'runtimeChanged': False,
                      'manualTests': 'pending', 'M02-BAL': 'pending', 'pages': 'mq02-test-42bd59e unchanged', 'personalSavesAccessed': False}
    }
    text = json.dumps(report, ensure_ascii=False, indent=2) + '\n'
    if args.write:
        TARGET.parent.mkdir(parents=True, exist_ok=True)
        TARGET.write_text(text, encoding='utf-8', newline='\n')
        print('PASS:4 blocks,10 borders,2 detours,height arrays matched; no runtime change; report=' + str(TARGET))
    else:
        print(text, end='')


if __name__ == '__main__':
    main()
