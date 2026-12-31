"""Read-only fall checks: varied silhouette height is expected, not an error."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import json,hashlib
from PIL import Image
from sprite_candidate_checks import sha,check_hashed_images

R=Path(__file__).resolve().parents[1];D=R/'doc/arte/spellsword-queda-v02'


def main():
    e=json.loads((D/'exports.json').read_text(encoding='utf-8'))
    c=json.loads((R/'tools/delivery-contracts/spellsword-queda-v02.json').read_text(encoding='utf-8'))
    check_hashed_images(R,c['assets'])
    for key in ['candidate','master','approvedIdle','board','preview','backdrop','comparison']:
        item=e[key];assert sha(R/item['file'])==item['sha256'],key
    width,height=e['candidate']['cell'];sheet=Image.open(R/e['candidate']['file']).convert('RGBA')
    assert width in [192,224,256,288] and height==160 and sheet.size==(6*width,height)
    assert sheet.getchannel('A').getextrema()==(0,255) and len(e['transforms'])==6
    reg=json.loads((D/'registration.json').read_text(encoding='utf-8'));frames=[]
    source_size=e['master']['size'];assert list(Image.open(R/e['master']['file']).size)==source_size
    for i,t in enumerate(e['transforms']):
        im=sheet.crop((i*width,0,(i+1)*width,height));b=im.getchannel('A').getbbox()
        assert b and list(b)==t['occupiedBox'] and 0<b[0]<b[2]<width and 0<b[1]<b[3]<height
        assert hashlib.sha256(im.tobytes()).hexdigest()==t['rgbaSha256']
        assert t['scale']==e['framing']['scale']==88/reg['initialBodyHeightSource']
        assert t['sourceWorldAxis']==reg['worldAxes'][i]
        assert t['nativeDestination'][1]+round((t['floorContactSourceY']-t['sourceBox'][1])*t['scale'])==152
        assert t['destination']==[t['nativeDestination'][0]+e['framing']['idlePadding'],t['nativeDestination'][1]]
        assert all(0<=x<source_size[0] and 0<=y<source_size[1] for x,y in t['approximateBladeEndpointsSource'])
        frames.append(im.tobytes())
    assert len(set(frames[:5]))==5 # Final may be a repeated held pose; do not force a new motion.
    descriptor=json.loads((D/'motion.json').read_text(encoding='utf-8'));m=descriptor['motion']
    reference=json.loads((R/'doc/arte/mage-v01/fall-motion.json').read_text(encoding='utf-8'))['motion']
    assert m['loop'] is False and m['impact'] is None and len(m['frames'])==6
    assert [f['duration'] for f in m['frames']]==[f['duration'] for f in reference['frames']]
    for i,f in enumerate(m['frames']):assert f['rect']==[i*width,0,width,height]
    gif=Image.open(R/e['preview']['file']);assert gif.n_frames==7 and 'loop' not in gif.info
    for i,duration in enumerate(e['preview']['durationsMs']):gif.seek(i);assert gif.info['duration']==duration
    assert e['preview']['durationsMs'][-1]==3000 and e['preview']['playOnce']
    gif.seek(0);first=gif.convert('RGB').tobytes();gif.seek(6);assert gif.convert('RGB').tobytes()!=first
    s=json.loads((D/'sources.json').read_text(encoding='utf-8'));available=0
    for item in s['originalFiles']:
        p=Path(item['path'])
        if p.exists():assert sha(p)==item['sha256'];available+=1
    item=s['approvedMaster'];assert sha(Path(item['path']))==item['sha256']
    item=s['staticEvidence'];assert sha(R/item['path'])==item['sha256']
    assert sha(R/e['comparison']['v01'])==e['comparison']['v01Sha256']
    assert e['comparison']['sameTiming']
    assert e['headTravelIndicators']==[[t['destination'][j]+round((reg['headCentersSource'][i][j]-t['sourceBox'][j])*t['scale']) for j in range(2)] for i,t in enumerate(e['transforms'])]
    previous=json.loads((R/'doc/arte/spellsword-queda-v01/motion.json').read_text(encoding='utf-8'))['motion']
    assert [f['duration'] for f in m['frames']]==[f['duration'] for f in previous['frames']]
    boxes=[t['occupiedBox'] for t in e['transforms']]
    print(json.dumps(dict(status='technical-pass_visual-pending',frames=6,cell=[width,height],
        playOnce=True,finalHoldMs=3000,noReturnToIdle=True,originalReferencesVerified=available,
        oneBodyDensity=True,headTravelIndicators=e['headTravelIndicators'],comparisonV01Pinned=True,sameTimingAsV01=True,occupiedHeightIndicators=[t['occupiedHeight'] for t in e['transforms']],
        lastSettlingBoxDelta=[boxes[-1][j]-boxes[-2][j] for j in range(4)],
        apparentBladeIndicators=[t['apparentBladeAxisIndicatorPx'] for t in e['transforms']],
        limits=['Variable height/contact is expected; no standing-body height/support test applied',
        'Geometry does not certify anatomy, weight, grip, body or sword continuity',
        'No runtime, corpse, loot or personal-save tests']),ensure_ascii=False))


if __name__=='__main__':main()
