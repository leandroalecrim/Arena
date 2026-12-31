"""Read-only technical checks; no export, approval, repair or runtime execution."""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
import json
from PIL import Image
from sprite_candidate_checks import sha, check_hashed_images, check_atlas_frames

R = Path(__file__).resolve().parents[1]
D = R / 'doc/arte/spellsword-conjuracao-v01'



def main():
    c=json.loads((R/'tools/delivery-contracts/spellsword-conjuracao-v01.json').read_text(encoding='utf-8'))
    e=json.loads((D/'exports.json').read_text(encoding='utf-8'))
    check_hashed_images(R, c['assets'])
    for key in ['candidate','master','approvedIdle','board','preview','backdrop']:
        item=e[key]; assert sha(R/item['file'])==item['sha256'],key
    sheet=Image.open(R/e['candidate']['file']).convert('RGBA')
    assert sheet.size==(768,160) and len(e['transforms'])==4
    frames=check_atlas_frames(sheet,e['transforms'],(192,160),152)
    for t in e['transforms']:
        assert all(0<=x<1193 and 0<=y<1319 for x,y in t['approximateBladeEndpointsSource'])
    assert len({t['scale'] for t in e['transforms']})==1
    m=json.loads((D/'motion.json').read_text(encoding='utf-8'))['motion']
    precedent=json.loads((R/'doc/arte/mage-v01/cast-motion.json').read_text(encoding='utf-8'))['motion']
    assert [f['duration'] for f in m['frames']]==[f['duration'] for f in precedent['frames']]
    assert m['loop'] is False and m['impact'] is None
    release=json.loads((D/'motion.json').read_text(encoding='utf-8'))['visualRelease']
    assert release['index']==2 and release['tick']==sum(f['duration'] for f in m['frames'][:2])==22
    assert 0<release['cellPoint'][0]<192 and 0<release['cellPoint'][1]<152
    transform=e['transforms'][2]
    assert release['cellPoint']==[transform['destination'][j]+round((release['sourcePoint'][j]-transform['sourceBox'][j])*transform['scale']) for j in range(2)]
    for i,f in enumerate(m['frames']):assert f['rect']==[i*192,0,192,160] and f['duration']>0
    gif=Image.open(R/e['preview']['file']);assert gif.n_frames==6
    for i,duration in enumerate(e['preview']['durationsMs']):
        gif.seek(i);assert gif.info['duration']==duration
    gif.seek(0);first=gif.convert('RGB').tobytes();gif.seek(5);assert gif.convert('RGB').tobytes()==first
    s=json.loads((D/'sources.json').read_text(encoding='utf-8'));available=0
    for item in s['originalFiles']:
        p=Path(item['path'])
        if p.exists():assert sha(p)==item['sha256'];available+=1
    for key in ['approvedMaster','gestureStudy']:
        item=s[key]; assert sha(Path(item['path']))==item['sha256']
    print(json.dumps(dict(status='technical-pass_visual-pending',frames=4,cell=[192,160],previews=1,
        support=152,singleAtlasScale=True,originalReferencesVerified=available,
        approvedIdlePinned=True,approvedWalkingPinned=True,previousAttackPinned=True,visualReleaseOnly=True,
        bodyHeightIndicators=[t['bodyHeightIndicator'] for t in e['transforms']],
        apparentBladeIndicators=[t['apparentBladeAxisIndicatorPx'] for t in e['transforms']],
        limits=['Manual endpoints/boxes are inspection indicators, not proof of grip/anatomy/length continuity',
        'GIF is montage, no runtime execution or battle/casting synchronization test','Visual approval pending']),ensure_ascii=False))


if __name__=='__main__':
    main()
