"""Offline contract/preservation checks for the casting candidate, no game lab."""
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
BASE = '75115c069f3ca87c0b896949b7440cf98a0ee2f3'


def git(*args):
    return subprocess.check_output(['git', '-c', 'safe.directory=*', *args], cwd=R)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    ex=json.loads((D/'cast-exports.json').read_text(encoding='utf-8'))
    outputs=[ex['candidate']['file'],ex['board']['file'],ex['motion']['file'],
             'doc/arte/mage-v01/cast-exports.json']+[p['file'] for p in ex['previews']]
    before={p:sha(R/p) for p in outputs}
    subprocess.run([sys.executable,str(R/'tools/export-mage-cast.py')],cwd=R,check=True,stdout=subprocess.PIPE)
    after={p:sha(R/p) for p in outputs}
    assert before==after,'unstable exports'
    old=git('ls-tree','-r','--name-only',BASE,'--','art/masters/mage-v01',
            'art/candidates/mage-v01','doc/arte/mage-v01').decode().splitlines()
    protected=[p for p in old if not p.endswith('/FICHA_BASE.md')]
    protected+=[p for p in git('ls-tree','-r','--name-only',BASE,'--','tools').decode().splitlines()
                if 'mage' in Path(p).name]
    assert not git('diff','--name-only',BASE,'--',*protected).strip()
    protected_hashes={}
    for p in protected:
        actual=git('hash-object','--path='+p,str(R/p)).decode().strip()
        assert actual==git('rev-parse',BASE+':'+p).decode().strip(),p
        if p.endswith(('.png','.gif')):
            assert (R/p).read_bytes()==git('show',BASE+':'+p),p
        protected_hashes[p]=sha(R/p)
    runtime=['data','js','img','audio','fonts','movies','index.html']
    assert not git('diff','--name-only',BASE,'--',*runtime).strip()
    assert not git('ls-files','--others','--exclude-standard','--',*runtime).strip()
    runtime_count=len(git('ls-files','--',*runtime).decode().splitlines())
    sheet=Image.open(R/ex['candidate']['file']).convert('RGBA');assert sheet.size==(768,160)
    cells=[sheet.crop((i*192,0,(i+1)*192,160)) for i in range(4)]
    assert len({im.tobytes() for im in cells})==4
    for i,im in enumerate(cells):
        a=im.getchannel('A');b=a.getbbox()
        assert a.getextrema()[0]==0 and b[3]==152 and min(b[:2])>0 and b[2]<192
        assert list(b)==ex['transforms'][i]['occupiedBox']
        assert not any(im.getpixel((x,y))[3] for x,y in [(0,0),(191,0),(0,159),(191,159)])
    point=ex['visualRelease']['cellPoint'];assert cells[2].getpixel(tuple(point))[3]>128
    profile=json.loads((D/'cast-motion.json').read_text(encoding='utf-8'))
    assert profile['motion']['impact'] is None and profile['visualRelease']['index']==2
    for p in ex['previews']:
        im=Image.open(R/p['file']);assert im.n_frames==6,(p['file'],im.n_frames)
        for i,expected in enumerate(p['durationsMs']):
            im.seek(i);assert abs(im.info['duration']-expected)<1
        im.seek(0);first=im.convert('RGB').tobytes();im.seek(5)
        assert first==im.convert('RGB').tobytes(),'idle bookends differ'
    timeline=json.loads((D/'cast-timeline-check.json').read_text(encoding='utf-8'))
    assert timeline['totalTicks']==44 and timeline['impactTick'] is None
    assert timeline['visualRelease']['tick']==22
    gen=json.loads((D/'cast-generation.json').read_text(encoding='utf-8'))
    assert len(gen['calls'])==1 and gen['calls'][0]['copiedUnchanged']
    assert sha(R/gen['calls'][0]['master'])==gen['calls'][0]['sha256']
    for p in D.glob('cast-*.json'):json.loads(p.read_text(encoding='utf-8-sig'))
    ast.parse((R/'tools/export-mage-cast.py').read_text(encoding='utf-8'))
    links=[]
    for p in [D/'FICHA_BASE.md',R/'doc/MAGE_HAMMERFELL39_PESQUISA.md']:
        for link in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
            link=link.split('#')[0]
            if link and '://' not in link:links.append((p.parent/link).resolve())
    result=dict(status='candidata aguardando avaliação visual',base=BASE,
                approvals=dict(idle='40e93c6',southMap='0eb7f7e',walk='a8ad2fb',staffAttack='75115c0; explicit owner approval in this request'),
                protectedFilesUnchanged=protected_hashes,
                protectionMethod='Git clean filter for checkout CRLF texts; exact bytes for historical PNG/GIF; old records not rewritten',
                runtime=dict(changed=[],untracked=[],trackedFilesCompared=runtime_count),
                twoExportsStable=True,outputHashes=after,
                candidate=dict(size=[768,160],cell=[192,160],distinctFrames=4,support=152,realAlpha=True,noClipping=True,
                               occupiedBoxes=[f['occupiedBox'] for f in ex['transforms']],
                               approximateStaffAxisFinalPx=[f['approximateStaffAxisFinalPx'] for f in ex['transforms']]),
                visualRelease=ex['visualRelease'],releasePointInsideOpaquePalm=True,
                previewFrames=6,idleBookendsEqual=True,timelineCheck=timeline,
                imageGenerationCalls=1,documentLinksChecked=len(links),
                inspected=['generated source, neutral-background palm crop, labelled1x/2x board',
                           'same male identity, left-facing body/head, restrained garment movement',
                           'right anatomical hand remains closed on plain staff; only near left hand gestures',
                           'free forearm passes in front without detached wrist/extra limb',
                           'preparation, focus, open-palm visual release, return; no drawn magic/effects',
                           'staff/body not separately resized per frame; no painting or pose synthesis'],
                gameTestsRun=False,personalSavesUsed=False,functionalLabCreated=False,
                limits=['MAGSPL visual consultation does not prove original use',
                        'fine face/finger/staff detail merges at88px; visual continuity/fluency awaits owner evaluation',
                        'one-pixel source body-height variation and modest pose/fold changes remain',
                        'no functional Mage, spell selection, effects, launch, costs, damage, AI or game test',
                        'manual tests deferred; no develop/main merge, Pages, tag or release'])
    (D/'cast-verificacao.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    for link in links:assert link.exists(),link
    print(json.dumps(dict(stable=True,protectedFiles=len(protected),runtimeFiles=runtime_count,runtimeChanged=[],
                         frames=4,previewFrames=6,releasePoint=point,links=len(links))))


if __name__=='__main__':
    main()
