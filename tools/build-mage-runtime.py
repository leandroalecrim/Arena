"""Pack approved pixels only; register a disposable pilot specimen, not campaign balance."""
import copy
import hashlib
import json
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
def read(name):
    return json.loads((ROOT / name).read_text(encoding='utf-8'))
def write(name, value):
    text = ('[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in value) + '\n]'
            if isinstance(value, list) else json.dumps(value, ensure_ascii=False, indent=2))
    (ROOT / name).write_text(text + '\n', encoding='utf-8')
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def build():
    src = ROOT / 'art/candidates/mage-v01'
    atlas = Image.new('RGBA', (1152, 800))
    motions = {'idle': {'frames': [{'rect': [0, 0, 192, 160], 'duration': 24}], 'loop': True, 'impact': None}}
    records = []
    phases = [('idle', 'idle', 1, None), ('strike', 'staff_attack', 4, 'staff-attack'),
              ('cast', 'cast', 4, 'cast'), ('hurt', 'hurt', 4, 'hurt'), ('defeat', 'fall', 6, 'fall')]
    for row, (key, suffix, count, spec) in enumerate(phases):
        file = src / ('Arena_Combat_mage_' + suffix + '_v01.png')
        image = Image.open(file).convert('RGBA')
        assert image.size == (192 * count, 160)
        atlas.paste(image, (0, row * 160))  # no mask: preserves straight RGBA bytes exactly
        if spec:
            motion = copy.deepcopy(read('doc/arte/mage-v01/' + spec + '-motion.json')['motion'])
            for frame in motion['frames']:
                frame['rect'][1] = row * 160
            if key == 'cast':
                motion['impact'] = 2  # approved open-palm release: frame 2, tick 22
            motions[key] = motion
        records.append({'source': file.relative_to(ROOT).as_posix(), 'sha256': sha(file), 'row': row,
                        'frames': count, 'transform': 'integer translation only; no rescale/mirror/repaint'})
    output = ROOT / 'img/enemies/Arena_Combat_mage_v01.png'
    atlas.save(output)
    walk = src / '$Arena_mage_walk_v01.png'
    walk_out = ROOT / 'img/characters/$Arena_mage_walk_v01.png'
    walk_out.write_bytes(walk.read_bytes())
    profile = {'file': output.stem, 'cell': [192, 160], 'ground': 152, 'version': 'mage-v01-approved',
               'facing': 'left', 'actionMotion': 'strike', 'skillMotions': {'10': 'cast'}, 'motions': motions}
    enemies, troops = read('data/Enemies.json'), read('data/Troops.json')
    for data, index in [(enemies, 19), (troops, 20)]:
        assert len(data) == index or (len(data) > index and data[index]['name'] == 'Mage')
    enemy = copy.deepcopy(enemies[14])
    enemy.update(id=19, name='Mage', params=[40, 24, 10, 5, 4, 3, 8, 5], exp=0, gold=0,
                 note='RAM-only Dungeon 39 specimen. Warrior/Orc physical scaffold; MP24 (four existing Dardo de fogo casts), MAT4 technical choice. Not original stats or campaign balance. Approved left-facing Mage art; no corpse/loot-body mechanics.',
                 actions=[{'conditionParam1': 0, 'conditionParam2': 0, 'conditionType': 0, 'rating': 5, 'skillId': sid} for sid in [1, 10]])
    troop = copy.deepcopy(troops[15])
    troop.update(id=20, name='Mage', members=[{'enemyId': 19, 'x': 240, 'y': 360, 'hidden': False}])
    for data, index, value in [(enemies, 19, enemy), (troops, 20, troop)]:
        if len(data) == index:
            data.append(value)
        else:
            data[index] = value
    write('data/Enemies.json', enemies)
    write('data/Troops.json', troops)
    battle = read('data/ArenaBattle.json')
    battle['enemies']['19'] = {'file': output.stem, 'cell': [192, 160], 'ground': 152, 'speed': 8,
                               'rows': {'wait': 0, 'action': 1, 'hurt': 3, 'defeat': 4}}
    write('data/ArenaBattle.json', battle)
    motion_data = read('data/ArenaBattleMotion.json')
    motion_data['enemies']['19'] = profile
    write('data/ArenaBattleMotion.json', motion_data)
    loot = read('data/ArenaLoot.json')
    loot['enemies']['19'] = copy.deepcopy(read('data/ArenaWarrior.json')['labLoot'])
    loot['enemies']['19']['source'] = 'Disposable Dungeon39 Mage: intentionally empty technical rewards; campaign rewards not configured. Existing automatic origin receipts retained.'
    write('data/ArenaLoot.json', loot)
    pursuit = read('data/ArenaPursuit.json')
    pursuit['species']['19'] = dict(pursuit['species']['14'], name='Mage')
    write('data/ArenaPursuit.json', pursuit)
    # Exact union of authored poses, relative to the ground anchor; native LEFT facing.
    boxes = [atlas.crop((i * 192, row * 160, (i + 1) * 192, (row + 1) * 160)).getchannel('A').getbbox()
             for row, (_, _, count, _) in enumerate(phases) for i in range(count)]
    bounds = {'left': min(b[0] for b in boxes) - 96.0, 'right': max(b[2] for b in boxes) - 96.0,
              'top': min(b[1] for b in boxes) - 152, 'bottom': max(b[3] for b in boxes) - 152}
    ui = read('data/ArenaBattleUI.json')
    ui['contactFormation']['extents']['19'] = bounds
    write('data/ArenaBattleUI.json', ui)
    write('doc/arte/mage-v01/runtime-exports.json', {
        'status': 'approved art integrated for technical RAM pilot; manual gameplay evaluation deferred',
        'approvedFall': 'aa078677dca356eafa11f1e5bf3f6e8f7b23ebc6', 'sources': records,
        'outputs': [{'file': p.relative_to(ROOT).as_posix(), 'sha256': sha(p)} for p in [output, walk_out]],
        'walkSource': {'file': walk.relative_to(ROOT).as_posix(), 'sha256': sha(walk), 'transform': 'byte-identical copy'},
        'cell': [192, 160], 'ground': 152, 'facing': 'left', 'extents': bounds,
        'castImpact': {'frame': 2, 'tick': 22, 'consumer': 'existing native BattleLog impact gate; no extra cost/effect'},
        'rebuild': 'python tools/build-mage-runtime.py; node tools/build-hammerfell-dungeon39.cjs'})

if __name__ == '__main__':
    build()
