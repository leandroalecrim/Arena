"""Offline candidate checks only; no game, saves, original executable or new lab."""
from pathlib import Path
from PIL import Image
import ast
import hashlib
import json
import re
import subprocess
import sys

R = Path(__file__).resolve().parents[1]
D = R / 'doc/arte/mage-v01'
BASE = '0eb7f7e4300033609ee0944932a33d7586fa74f6'
PROTECTED = [
    'art/masters/mage-v01/battle-source.png',
    'art/masters/mage-v01/map-source.png',
    'art/candidates/mage-v01/Arena_Combat_mage_idle_v01.png',
    'art/candidates/mage-v01/$Arena_mage_south_v01.png',
    'doc/arte/mage-v01/prancha-combate-1x1-2x.png',
    'doc/arte/mage-v01/prancha-mapa-1x1-2x.png',
    'doc/arte/mage-v01/generation.json',
    'doc/arte/mage-v01/exports.json',
    'doc/arte/mage-v01/verificacao.json',
    'doc/arte/mage-v01/map-generation.json',
    'doc/arte/mage-v01/map-exports.json',
    'doc/arte/mage-v01/map-verificacao.json',
    'tools/export-mage-amostra.py',
    'tools/export-mage-map-amostra.py',
]


def git(*args):
    return subprocess.check_output(['git', '-c', 'safe.directory=*', *args], cwd=R)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    ex = json.loads((D / 'walk-exports.json').read_text(encoding='utf-8'))
    outputs = [ex['candidate']['file'], ex['board']['file'],
               'doc/arte/mage-v01/walk-exports.json'] + [p['file'] for p in ex['previews']]
    before = {p: sha(R / p) for p in outputs}
    subprocess.run([sys.executable, str(R / 'tools/export-mage-walk-amostra.py')],
                   cwd=R, check=True, stdout=subprocess.PIPE)
    after = {p: sha(R / p) for p in outputs}
    assert before == after, 'unstable export'
    protected_hashes = {}
    assert not git('diff', '--name-only', BASE, '--', *PROTECTED).strip()
    for p in PROTECTED:
        # Git's clean filter accounts for checkout CRLF on text; PNG bytes must match.
        clean_hash = git('hash-object', '--path=' + p, str(R / p)).decode().strip()
        expected = git('rev-parse', BASE + ':' + p).decode().strip()
        assert clean_hash == expected, p
        if p.endswith('.png'):
            assert git('show', BASE + ':' + p) == (R / p).read_bytes(), p
        protected_hashes[p] = sha(R / p)
    runtime = ['data', 'js', 'img', 'audio', 'fonts', 'movies', 'index.html']
    changed = git('diff', '--name-only', BASE, '--', *runtime).decode().splitlines()
    untracked = git('ls-files', '--others', '--exclude-standard', '--', *runtime).decode().splitlines()
    assert not changed and not untracked, (changed, untracked)
    tracked = git('ls-files', '--', *runtime).decode().splitlines()
    sheet = Image.open(R / ex['candidate']['file']).convert('RGBA')
    assert sheet.size == (192, 320)
    frames = [sheet.crop((x * 64, y * 80, x * 64 + 64, y * 80 + 80))
              for y in range(4) for x in range(3)]
    boxes = [im.getchannel('A').getbbox() for im in frames]
    for im, b in zip(frames, boxes):
        assert b[3] == 76 and b[0] > 0 and b[2] < 64 and b[1] > 0
        assert im.getchannel('A').getextrema()[0] == 0
        assert 51 <= b[3] - b[1] <= 52
        assert not any(im.getpixel((x, y))[3] for x, y in [(0, 0), (63, 0), (0, 79), (63, 79)])
    assert frames[1].tobytes() == Image.open(R / PROTECTED[3]).convert('RGBA').tobytes()
    assert len({im.tobytes() for im in frames}) == 12
    assert all(frames[3 + i].transpose(Image.Transpose.FLIP_LEFT_RIGHT).tobytes()
               != frames[6 + i].tobytes() for i in range(3))
    for p in ex['previews']:
        im = Image.open(R / p['file'])
        assert im.n_frames == 4
        for i in range(4):
            im.seek(i)
            assert im.info['duration'] == 200
    links = []
    for p in [R / 'doc/MAGE_HAMMERFELL39_PESQUISA.md', D / 'FICHA_BASE.md']:
        for link in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', p.read_text(encoding='utf-8')):
            link = link.split('#')[0]
            if not link or '://' in link:
                continue
            links.append((p.parent / link).resolve())
    for p in D.glob('walk-*.json'):
        json.loads(p.read_text(encoding='utf-8-sig'))
    ast.parse((R / 'tools/export-mage-walk-amostra.py').read_text(encoding='utf-8'))
    result = dict(
        status='caminhada candidata aguardando avaliação visual', base=BASE,
        battleApprovalCommit='40e93c609c6adb236abe4e55856239f02fa27c10', mapApprovalCommit=BASE,
        imageGenerationCallsThisDelivery=7, approvedStaticFilesUnchanged=protected_hashes,
        protectedComparison='Git clean filters for CRLF text; exact bytes for PNG; old records not rewritten',
        runtime=dict(changed=[], untracked=[], trackedFilesCompared=len(tracked),
                     comparison='git diff base against working tree; no untracked runtime files'),
        sheet=dict(size=[192, 320], cell=[64, 80], rows=[2, 4, 6, 8], nativeCycle=[0, 1, 2, 1],
                   occupiedBoxes=boxes, allSupport76=True, bodyHeightRange=[51, 52],
                   allTwelveDistinct=True, southPattern1PixelIdentical=True, eastNotReflectedWest=True),
        twoExportsStable=True, exportHashes=after, jsonParsed=True, pythonSyntax=True,
        localDocumentLinksChecked=len(links),
        artifactInspection=['generated masters and labelled1:1/3x board inspected',
                            'separate leg/hem poses rather than rigid translations',
                            'right anatomical staff: south image-left, north image-right, west far arm, east near arm',
                            'rear cloak has no frontal face/beard/bands',
                            'thin staff and hands have limited1x contrast on gravel'],
        previewVerification=dict(files=ex['previews'], scope='frame count, sequence assembly and timing; in-place artifact previews only'),
        gameTestsRun=False, personalSavesUsed=False,
        limits=['walking candidate not visually approved',
                'north passing pose51px vs52px contact; common source-row scale, no per-frame resizing',
                'three patterns/long cloak limit leg readability; fine details merge at52px',
                'no runtime registration, moving map/collision/contact/save validation',
                'manual tests deferred; M02 remains open; no Pages/release/merge'])
    (D / 'walk-verificacao.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    # This record is itself linked from the document; check after writing it.
    for link in links:
        assert link.exists(), link
    print(json.dumps(dict(twoExportsStable=True, protectedFiles=len(PROTECTED), runtimeFiles=len(tracked),
                          runtimeChanged=changed, localLinks=len(links), frames=12, previewFiles=4)))


if __name__ == '__main__':
    main()
