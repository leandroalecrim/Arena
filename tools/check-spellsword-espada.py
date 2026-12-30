"""Read-only technical checks; no export, approval, repair or runtime execution."""
from pathlib import Path
import hashlib
import json
from PIL import Image

R = Path(__file__).resolve().parents[1]
D = R / 'doc/arte/spellsword-espada-v01'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    c=json.loads((R/'tools/delivery-contracts/spellsword-espada-v01.json').read_text(encoding='utf-8'))
    e=json.loads((D/'exports.json').read_text(encoding='utf-8'))
    for item in c['assets']:
        p=R/item['path']; assert sha(p)==item['sha256'],p
        assert list(Image.open(p).size)==item['size'],p
    for key in ['candidate','master','approvedIdle','board','preview','backdrop']:
        item=e[key]; assert sha(R/item['file'])==item['sha256'],key
    sheet=Image.open(R/e['candidate']['file']).convert('RGBA')
    assert sheet.size==(768,160) and sheet.getchannel('A').getextrema()==(0,255)
    frames=[]
    for i,t in enumerate(e['transforms']):
        im=sheet.crop((i*192,0,i*192+192,160));b=im.getchannel('A').getbbox()
        assert list(b)==t['occupiedBox'] and b[0]>0 and b[1]>0 and b[2]<192 and b[3]==152
        assert hashlib.sha256(im.tobytes()).hexdigest()==t['rgbaSha256']
        assert t['destination'][1]+t['resizedFigure'][1]==152
        assert all(0<=x<1197 and 0<=y<1314 for x,y in t['approximateBladeEndpointsSource'])
        frames.append(im.tobytes())
    assert len(set(frames))==4
    assert len({t['scale'] for t in e['transforms']})==1
    m=json.loads((D/'motion.json').read_text(encoding='utf-8'))['motion']
    base=json.loads((R/'data/ArenaBattleMotion.json').read_text(encoding='utf-8'))['enemies']['14']['motions']['strike']
    assert [f['duration'] for f in m['frames']]==[f['duration'] for f in base['frames']]
    assert m['loop'] is False and m['impact']==base['impact']==2
    for i,f in enumerate(m['frames']):assert f['rect']==[i*192,0,192,160] and f['duration']>0
    gif=Image.open(R/e['preview']['file']);assert gif.n_frames==6
    for i,duration in enumerate(e['preview']['durationsMs']):
        gif.seek(i);assert gif.info['duration']==duration
    gif.seek(0);first=gif.convert('RGB').tobytes();gif.seek(5);assert gif.convert('RGB').tobytes()==first
    s=json.loads((D/'sources.json').read_text(encoding='utf-8'));available=0
    for item in s['originalFiles']:
        p=Path(item['path'])
        if p.exists():assert sha(p)==item['sha256'];available+=1
    print(json.dumps(dict(status='technical-pass_visual-pending',frames=4,cell=[192,160],previews=1,
        support=152,singleAtlasScale=True,originalReferencesVerified=available,
        approvedIdlePinned=True,approvedWalkingPinned=True,
        bodyHeightIndicators=[t['bodyHeightIndicator'] for t in e['transforms']],
        apparentBladeIndicators=[t['apparentBladeAxisIndicatorPx'] for t in e['transforms']],
        limits=['Manual endpoints/boxes are inspection indicators, not proof of grip/anatomy/length continuity',
        'GIF is montage, no runtime execution or battle synchronization test','Visual approval pending']),ensure_ascii=False))


if __name__=='__main__':
    main()
