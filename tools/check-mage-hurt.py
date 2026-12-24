"""Offline hurt candidate checks, no functional lab or game rules."""
from pathlib import Path
import ast
import hashlib
import json
import re
import subprocess
import sys
from PIL import Image

R=Path(__file__).resolve().parents[1]
D=R/'doc/arte/mage-v01'
BASE='a95c3673550be0c00c20300090a16ce9f9a968c9'


def git(*args):
    return subprocess.check_output(['git','-c','safe.directory=*',*args],cwd=R)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    ex=json.loads((D/'hurt-exports.json').read_text(encoding='utf-8'))
    outputs=[ex['candidate']['file'],ex['board']['file'],ex['motion']['file'],
             'doc/arte/mage-v01/hurt-exports.json']+[p['file'] for p in ex['previews']]
    before={p:sha(R/p) for p in outputs}
    subprocess.run([sys.executable,str(R/'tools/export-mage-hurt.py')],cwd=R,check=True,stdout=subprocess.PIPE)
    after={p:sha(R/p) for p in outputs};assert before==after,'unstable exports'
    old=git('ls-tree','-r','--name-only',BASE,'--','art/masters/mage-v01',
            'art/candidates/mage-v01','doc/arte/mage-v01').decode().splitlines()
    protected=[p for p in old if not p.endswith('/FICHA_BASE.md')]
    protected+=[p for p in git('ls-tree','-r','--name-only',BASE,'--','tools').decode().splitlines()
                if re.search(r'(?:^|[-_])mage(?:[-_.]|$)',Path(p).name)]
    assert not git('diff','--name-only',BASE,'--',*protected).strip()
    protected_hashes={}
    for p in protected:
        assert git('hash-object','--path='+p,str(R/p)).decode().strip()==git('rev-parse',BASE+':'+p).decode().strip(),p
        if p.endswith(('.png','.gif')):assert (R/p).read_bytes()==git('show',BASE+':'+p),p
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
    profile=json.loads((D/'hurt-motion.json').read_text(encoding='utf-8'))
    assert profile['motion']['impact'] is None and not profile['motion']['loop']
    for p in ex['previews']:
        im=Image.open(R/p['file']);assert im.n_frames==6,(p['file'],im.n_frames)
        for i,expected in enumerate(p['durationsMs']):
            im.seek(i);assert abs(im.info['duration']-expected)<1
        im.seek(0);first=im.convert('RGB').tobytes();im.seek(5)
        assert first==im.convert('RGB').tobytes(),'idle bookends differ'
    timeline=json.loads((D/'hurt-timeline-check.json').read_text(encoding='utf-8'))
    assert timeline['totalTicks']==30 and timeline['impactTick'] is None
    gen=json.loads((D/'hurt-generation.json').read_text(encoding='utf-8'))
    assert len(gen['calls'])==1 and gen['calls'][0]['copiedUnchanged']
    assert sha(R/gen['calls'][0]['master'])==gen['calls'][0]['sha256']
    for p in D.glob('hurt-*.json'):json.loads(p.read_text(encoding='utf-8-sig'))
    ast.parse((R/'tools/export-mage-hurt.py').read_text(encoding='utf-8'))
    links=[]
    for p in [D/'FICHA_BASE.md',R/'doc/MAGE_HAMMERFELL39_PESQUISA.md']:
        for link in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
            link=link.split('#')[0]
            if link and '://' not in link:links.append((p.parent/link).resolve())
    result=dict(status='candidata aguardando avaliação visual',base=BASE,
                approvals=dict(idle='40e93c6',southMap='0eb7f7e',walk='a8ad2fb',staffAttack='75115c0',cast='a95c367; explicit owner approval in this request'),
                protectedFilesUnchanged=protected_hashes,
                protectionMethod='Git clean filter for checkout CRLF texts; exact bytes for historical PNG/GIF; old records not rewritten',
                runtime=dict(changed=[],untracked=[],trackedFilesCompared=runtime_count),
                twoExportsStable=True,outputHashes=after,
                candidate=dict(size=[768,160],cell=[192,160],distinctFrames=4,support=152,realAlpha=True,noClipping=True,
                               occupiedBoxes=[t['occupiedBox'] for t in ex['transforms']],
                               approximateStaffAxisFinalPx=[t['approximateStaffAxisFinalPx'] for t in ex['transforms']]),
                previewFrames=6,idleBookendsEqual=True,timelineCheck=timeline,
                imageGenerationCalls=1,documentLinksChecked=len(links),
                inspected=['generated master, neutral grip/alpha crop, labelled1x/2x montage',
                           'same male identity, left-facing body/head, brief articulated upper-body recoil and recovery',
                           'right anatomical hand stays closed on plain staff; left hand empty and drawn inward',
                           'feet/support stable; no step, fall or accumulated canvas movement',
                           'staff retained throughout with small angle change; no detached or duplicated shaft',
                           'no blood, flash, number, projectile or elemental effect; candidate not literal original hurt frames'],
                gameTestsRun=False,personalSavesUsed=False,functionalLabCreated=False,
                limits=['fine face/finger/wood details merge at88px; expression, recoil intensity and fluency await owner evaluation',
                        'small source contour/cloth/shoe-support variations remain; no claim of pixel-perfect stationary anatomy',
                        'original-source absence is recorded research, no new EXE read or DOS observation',
                        'no functional Mage, damage, action interruption, invulnerability, defeat, bodies, loot or game test',
                        'manual tests deferred; no develop/main merge, Pages, tag or release'])
    (D/'hurt-verificacao.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    for link in links:assert link.exists(),link
    print(json.dumps(dict(stable=True,protectedFiles=len(protected),runtimeFiles=runtime_count,runtimeChanged=[],
                         frames=4,previewFrames=6,links=len(links))))


if __name__=='__main__':
    main()
