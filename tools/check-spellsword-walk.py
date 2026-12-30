"""Read-only checks of a painted walking candidate; no visual approval or export."""
from pathlib import Path
import hashlib
import json
import sys
from PIL import Image

R = Path(__file__).resolve().parents[1]
D = R / 'doc/arte/spellsword-walk-v01'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    record = json.loads((D / 'walk-exports.json').read_text(encoding='utf-8'))
    contract = json.loads((R / 'tools/delivery-contracts/spellsword-walk-v01.json').read_text(encoding='utf-8'))
    for item in contract['assets']:
        p = R / item['path']
        assert sha(p) == item['sha256'], str(p)
        assert list(Image.open(p).size) == item['size'], str(p)
    candidate = record['candidate']
    p = R / candidate['file']
    assert sha(p) == candidate['sha256']
    sheet = Image.open(p).convert('RGBA')
    assert sheet.size == (192, 320)
    assert sheet.getchannel('A').getextrema() == (0, 255)
    rows = []
    frames = []
    for row, source in enumerate(record['transforms']):
        assert sha(R / source['source']) == source['sourceSha256']
        boxes = []
        for col, frame in enumerate(source['frames']):
            im = sheet.crop((col*64, row*80, col*64+64, row*80+80))
            box = im.getchannel('A').getbbox()
            assert list(box) == frame['occupiedBox']
            assert 0 < box[0] < box[2] < 64 and 0 < box[1] < box[3] == 76
            assert hashlib.sha256(im.tobytes()).hexdigest() == frame['rgbaSha256']
            if 'source' in frame:
                master = R / frame['source']
                assert master.is_file()
                assert frame['destination'][1] + frame['resizedFigure'][1] == 76
                assert frame['proportionalScale'] > 0
            frames.append(im)
            boxes.append(dict(box=list(box), height=box[3]-box[1], width=box[2]-box[0]))
        rows.append(dict(direction=source['name'], occupancyIndicators=boxes))
    assert len({im.tobytes() for im in frames}) == 12
    approved = Image.open(D / 'referencias/approved-south.png').convert('RGBA')
    assert frames[1].tobytes() == approved.tobytes()
    assert all(frames[3+i].transpose(Image.Transpose.FLIP_LEFT_RIGHT).tobytes() != frames[6+i].tobytes() for i in range(3))
    for preview in record['previews']:
        p = R / preview['file']
        assert sha(p) == preview['sha256']
        gif = Image.open(p)
        assert gif.n_frames == 4
        for i in range(4):
            gif.seek(i)
            assert gif.info['duration'] == 200
    assert sha(R / record['board']['file']) == record['board']['sha256']
    assert sha(R / record['board']['floorSource']) == record['board']['floorSourceSha256']
    for item in record['generatedMasters']:
        assert sha(R / item['file']) == item['sha256']
    original = json.loads((D / 'sources.json').read_text(encoding='utf-8'))
    checked = 0
    for item in original['originalConsultation']:
        p = Path(item['file'])
        if p.exists():
            assert sha(p) == item['sha256']
            checked += 1
    print(json.dumps(dict(status='technical-pass_visual-pending', cells=12, previews=4,
        exactApprovedSouth=True, approvedFilesPinned=True, originalReferencesAvailable=checked,
        indicators=rows, limitations=['No runtime movement test; GIFs are montages',
        'Bounding boxes and non-mirroring do not prove anatomy, handedness or fluidity',
        'No visual approval, combat integration or campaign test']), ensure_ascii=False))


if __name__ == '__main__':
    main()
