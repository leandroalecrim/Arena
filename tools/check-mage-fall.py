"""Offline fall candidate checks; no functional lab, map body or game rules."""
from pathlib import Path
import ast
import hashlib
import json
import re
import subprocess
import sys
import numpy as np
from PIL import Image

R=Path(__file__).resolve().parents[1];D=R/'doc/arte/mage-v01'
BASE='ff04d69ebddfd2d8143fb4383388cfb84c8c8ce2'


def git(*args):return subprocess.check_output(['git','-c','safe.directory=*',*args],cwd=R)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    ex=json.loads((D/'fall-exports.json').read_text(encoding='utf-8'))
    outputs=[ex['candidate']['file'],ex['board']['file'],ex['motion']['file'],
             'doc/arte/mage-v01/fall-exports.json']+[p['file'] for p in ex['previews']]
    before={p:sha(R/p) for p in outputs}
    subprocess.run([sys.executable,str(R/'tools/export-mage-fall.py')],cwd=R,check=True,stdout=subprocess.PIPE)
    after={p:sha(R/p) for p in outputs};assert before==after,'unstable exports'
    old=git('ls-tree','-r','--name-only',BASE,'--','art/masters/mage-v01','art/candidates/mage-v01','doc/arte/mage-v01').decode().splitlines()
    protected=[p for p in old if not p.endswith('/FICHA_BASE.md')]
    protected+=[p for p in git('ls-tree','-r','--name-only',BASE,'--','tools').decode().splitlines()
                if re.search(r'(?:^|[-_])mage(?:[-_.]|$)',Path(p).name)]
    assert not git('diff','--name-only',BASE,'--',*protected).strip()
    hashes={}
    for p in protected:
        assert git('hash-object','--path='+p,str(R/p)).decode().strip()==git('rev-parse',BASE+':'+p).decode().strip(),p
        if p.endswith(('.png','.gif')):assert (R/p).read_bytes()==git('show',BASE+':'+p),p
        hashes[p]=sha(R/p)
    runtime=['data','js','img','audio','fonts','movies','index.html']
    assert not git('diff','--name-only',BASE,'--',*runtime).strip()
    assert not git('ls-files','--others','--exclude-standard','--',*runtime).strip()
    runtime_count=len(git('ls-files','--',*runtime).decode().splitlines())
    width,height=ex['candidate']['cell'];sheet=Image.open(R/ex['candidate']['file']).convert('RGBA')
    assert sheet.size==(width*6,height) and height==160
    cells=[sheet.crop((i*width,0,(i+1)*width,height)) for i in range(6)]
    assert len({im.tobytes() for im in cells})==6
    for i,im in enumerate(cells):
        a=im.getchannel('A');b=a.getbbox()
        assert a.getextrema()[0]==0 and b[3]==152 and min(b[:2])>0 and b[2]<width
        assert list(b)==ex['transforms'][i]['occupiedBox']
        assert not any(im.getpixel((x,y))[3] for x,y in [(0,0),(width-1,0),(0,height-1),(width-1,height-1)])
    data=np.asarray(sheet)
    cyan=(data[:,:,0]<50)&(data[:,:,1]>200)&(data[:,:,2]>200)&(data[:,:,3]>128)
    assert not cyan.any(),'technical cyan guide entered candidate'
    scales={t['scale'] for t in ex['transforms']};assert scales=={88/498}
    assert ex['framing']['chosenWidth']==192 and ex['framing']['occupiedXEnvelope']==[42,134]
    # Descent of silhouette includes the raised pole in intermediate frame2;
    # the constant body density rather than occupied height is the contract.
    assert cells[-1].getbbox()[1]>cells[0].getbbox()[1]
    for p in ex['previews']:
        im=Image.open(R/p['file']);assert im.n_frames==7,(p['file'],im.n_frames)
        if p['file'].endswith('.gif'):assert 'loop' not in im.info
        else:assert im.info['loop']==1
        for i,expected in enumerate(p['durationsMs']):
            im.seek(i);assert abs(im.info['duration']-expected)<1
        assert im.info['duration']==3000
    motion=json.loads((D/'fall-motion.json').read_text(encoding='utf-8'))['motion']
    assert not motion['loop'] and motion['impact'] is None
    timeline=json.loads((D/'fall-timeline-check.json').read_text(encoding='utf-8'))
    assert timeline['totalTicks']==86 and timeline['impactTick'] is None and timeline['lastFrameClamped']
    assert timeline['samples'][-1]['tick']==1000 and timeline['samples'][-1]['index']==5
    calls=json.loads((D/'fall-calls.json').read_text(encoding='utf-8'))
    assert len(calls['calls'])==3
    for c in calls['calls']:assert c['copiedUnchanged'] and sha(R/c['archive'])==c['sha256']
    assert sha(R/calls['technicalGuide']['archivedCopy'])==calls['technicalGuide']['sha256']
    for p in D.glob('fall-*.json'):json.loads(p.read_text(encoding='utf-8-sig'))
    ast.parse((R/'tools/export-mage-fall.py').read_text(encoding='utf-8'))
    links=[]
    for p in [D/'FICHA_BASE.md',R/'doc/MAGE_HAMMERFELL39_PESQUISA.md']:
        for link in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
            link=link.split('#')[0]
            if link and '://' not in link:links.append((p.parent/link).resolve())
    result=dict(status='candidata aguardando avaliação visual',base=BASE,
                approvals=dict(idle='40e93c6',southMap='0eb7f7e',walk='a8ad2fb',staffAttack='75115c0',cast='a95c367',hurt='ff04d69; explicit owner approval in this request'),
                protectedFilesUnchanged=hashes,protectionMethod='Git clean filter for CRLF texts, exact PNG/GIF bytes; old records not rewritten',
                runtime=dict(changed=[],untracked=[],trackedFilesCompared=runtime_count),twoExportsStable=True,outputHashes=after,
                candidate=dict(size=[width*6,160],cell=[width,160],distinctFrames=6,realAlpha=True,noClipping=True,support=152,
                               occupiedBoxes=[t['occupiedBox'] for t in ex['transforms']],commonScale=88/498,bodyNotShrunkForProne=True,
                               approximateStaffAxisFinalPx=[t['approximateStaffAxisFinalPx'] for t in ex['transforms']],cyanGuideAbsent=True),
                framing=ex['framing'],previewFrames=7,previewPlaysOnce=True,finalHoldMs=3000,timelineCheck=timeline,
                imageGenerationCalls=3,documentLinksChecked=len(links),
                inspected=['generated sources and labelled1x/2x montage; initial idle reused unchanged',
                           'articulated support loss, descent, left-palm brace, side contact, settling and final still pose',
                           'same face/clothes/limb proportions; no stand-up-sized rescale of kneeling/prone phases',
                           'right hand continues holding staff; long visible pole painted by image model using guide, not a procedural replacement',
                           'floor contact, margins, no blood/wound/magic; final pose remains a combat frame only'],
                gameTestsRun=False,personalSavesUsed=False,functionalLabCreated=False,mapBodyProduced=False,
                limits=['original examined families lack own fall frames; adaptation, not literal original recreation',
                        'residual grip-segment/shaft-angle/cloth/ground-contact details and fluency await owner evaluation',
                        'approximate pole axis74-78px; no claim of perfect physical invariance',
                        'no game defeat, removal, respawn, bodies, loot or save implementation/tests',
                        'manual tests deferred; no develop/main merge, Pages, tag or release'])
    (D/'fall-verificacao.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    for link in links:assert link.exists(),link
    print(json.dumps(dict(stable=True,protectedFiles=len(protected),runtimeFiles=runtime_count,runtimeChanged=[],frames=6,
                         previewFrames=7,playsOnce=True,finalHoldMs=3000,cell=[width,160],links=len(links))))


if __name__=='__main__':main()
