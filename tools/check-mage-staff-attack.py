"""Offline checks of this attack candidate; no functional lab or game writes."""
from pathlib import Path
import ast
import hashlib
import json
import re
import subprocess
import sys
from PIL import Image

R = Path(__file__).resolve().parents[1]
D = R / 'doc/arte/mage-v01'
BASE = 'a8ad2fb497c1f01eb08e776db93b9128866e9cf5'


def git(*args):
    return subprocess.check_output(['git', '-c', 'safe.directory=*', *args], cwd=R)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    ex = json.loads((D / 'staff-attack-exports.json').read_text(encoding='utf-8'))
    outputs = [ex['candidate']['file'], ex['board']['file'], ex['motion']['file'],
               'doc/arte/mage-v01/staff-attack-exports.json'] + [p['file'] for p in ex['previews']]
    before = {p: sha(R / p) for p in outputs}
    subprocess.run([sys.executable, str(R / 'tools/export-mage-staff-attack.py')],
                   cwd=R, check=True, stdout=subprocess.PIPE)
    after = {p: sha(R / p) for p in outputs}
    assert before == after, 'unstable exports'
    old = git('ls-tree', '-r', '--name-only', BASE, '--', 'art/masters/mage-v01',
              'art/candidates/mage-v01', 'doc/arte/mage-v01').decode().splitlines()
    protected = [p for p in old if not p.endswith('/FICHA_BASE.md')]
    protected += ['tools/export-mage-amostra.py', 'tools/export-mage-map-amostra.py',
                  'tools/export-mage-walk-amostra.py', 'tools/check-mage-walk-amostra.py',
                  'tools/check-mage-hammerfell39-sources.py']
    assert not git('diff', '--name-only', BASE, '--', *protected).strip()
    protected_hashes = {}
    for p in protected:
        actual = git('hash-object', '--path=' + p, str(R / p)).decode().strip()
        assert actual == git('rev-parse', BASE + ':' + p).decode().strip(), p
        if p.endswith(('.png', '.gif')):
            assert (R / p).read_bytes() == git('show', BASE + ':' + p), p
        protected_hashes[p] = sha(R / p)
    runtime = ['data', 'js', 'img', 'audio', 'fonts', 'movies', 'index.html']
    assert not git('diff', '--name-only', BASE, '--', *runtime).strip()
    assert not git('ls-files', '--others', '--exclude-standard', '--', *runtime).strip()
    runtime_count = len(git('ls-files', '--', *runtime).decode().splitlines())
    sheet = Image.open(R / ex['candidate']['file']).convert('RGBA')
    assert sheet.size == (768, 160)
    cells = [sheet.crop((i * 192, 0, (i + 1) * 192, 160)) for i in range(4)]
    assert len({im.tobytes() for im in cells}) == 4
    for i, im in enumerate(cells):
        a = im.getchannel('A'); box = a.getbbox()
        assert a.getextrema()[0] == 0 and box[3] == 152
        assert min(box[:2]) > 0 and box[2] < 192
        assert list(box) == ex['transforms'][i]['occupiedBox']
        assert not any(im.getpixel((x, y))[3] for x, y in [(0, 0), (191, 0), (0, 159), (191, 159)])
    for p in ex['previews']:
        im = Image.open(R / p['file'])
        assert im.n_frames == 6, (p['file'], im.n_frames)
        for i, expected in enumerate(p['durationsMs']):
            im.seek(i)
            assert abs(im.info['duration'] - expected) < 1, (p['file'], i, im.info)
        im.seek(0); first = im.convert('RGB').tobytes()
        im.seek(5); assert im.convert('RGB').tobytes() == first, 'idle bookends differ'
    timeline = json.loads((D / 'staff-attack-timeline-check.json').read_text(encoding='utf-8'))
    assert timeline['durationTicks'] == 48 and timeline['impactTick'] == 24
    calls = json.loads((D / 'staff-attack-calls.json').read_text(encoding='utf-8'))
    assert len(calls['calls']) == 4 and all(c['copiedUnchanged'] for c in calls['calls'])
    for c in calls['calls']:
        assert sha(R / c['archive']) == c['sha256']
    for p in D.glob('staff-attack-*.json'):
        json.loads(p.read_text(encoding='utf-8-sig'))
    ast.parse((R / 'tools/export-mage-staff-attack.py').read_text(encoding='utf-8'))
    links = []
    for p in [D / 'FICHA_BASE.md', R / 'doc/MAGE_HAMMERFELL39_PESQUISA.md']:
        for link in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', p.read_text(encoding='utf-8')):
            link = link.split('#')[0]
            if link and '://' not in link:
                links.append((p.parent / link).resolve())
    result = dict(status='candidata aguardando avaliação visual', base=BASE,
                  approvals=dict(idle='40e93c6', southMap='0eb7f7e', walk='a8ad2fb; explicit owner approval'),
                  protectedFilesUnchanged=protected_hashes,
                  protectionMethod='Git clean filter for CRLF texts; exact bytes for historical PNG/GIF; previous records not rewritten',
                  runtime=dict(changed=[], untracked=[], trackedFilesCompared=runtime_count),
                  twoExportsStable=True, outputHashes=after,
                  candidate=dict(size=[768, 160], cell=[192, 160], distinctFrames=4,
                                 support=152, realAlpha=True, noClipping=True),
                  previewFrames=6, idleBookendsEqual=True, timelineCheck=timeline,
                  originalCheck='staff-attack-original-check.json', imageGenerationCalls=4,
                  documentLinksChecked=len(links),
                  inspected=['selected generated masters and labelled1x/2x montage',
                             'left-facing head/body; same identity and robe/cloak/bands',
                             'right anatomical hand retains staff, left helps then releases',
                             'articulated arms/shoulders, two hands only, no detached shaft',
                             'body density registered separately from weapon; y152 support'],
                  residual=dict(approximateStaffAxisFinalPx=[f['approximateStaffAxisFinalPx'] for f in ex['transforms']],
                                note='residual painted variation not hidden by weapon/body rescale; requires owner visual evaluation'),
                  gameTestsRun=False, personalSavesUsed=False, functionalLabCreated=False,
                  limits=['no functional Mage, effects, actions, saves or game validation',
                          'small-scale grip/shaft details and cloth/stance continuity await visual evaluation',
                          'manual tests deferred; no develop/main merge, Pages, tag or release'])
    output = D / 'staff-attack-verificacao.json'
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    for link in links:
        assert link.exists(), link
    print(json.dumps(dict(stable=True, protectedFiles=len(protected), runtimeFiles=runtime_count,
                          runtimeChanged=[], frames=4, previewFrames=6, links=len(links))))


if __name__ == '__main__':
    main()
