"""One static hanging-roots sprite (ROOTS1.IMG identity) for the Hammerfell dungeon 39 pilot only.

RD1.INF declares roots1.img with Y:-50: it hangs from the ceiling, it is not a floor object.
Deterministic painting; proportions and branching read from the original 34x76 image, whose
pixels are neither used nor shipped. Ceiling and floor are not part of the sprite.
"""
from pathlib import Path
from PIL import Image
import hashlib,json
import numpy as np
R=Path(__file__).resolve().parents[1];A=R/'doc/arte/hammerfell39-roots1-v01';A.mkdir(parents=True,exist_ok=True)
MASTER='art/masters/hammerfell39-roots1-v01/roots1-source.png';DEST='img/characters/!$Arena_Hammerfell39_Roots1_V01.png'
SS=8;W,H=28,62;CELL=(48,112);TOP=3 # body size (original 34x76 at the 0.82 scale used for the column), sheet cell, top margin
w,h=W*SS,H*SS;rng=np.random.default_rng(1039)
height=np.zeros((h,w),'float32');tone=np.zeros((h,w),'float32')
yy,xx=np.mgrid[0:h,0:w].astype('float32')
def stroke(points,r0,r1,shade=1.0):
    """Tapered root along a polyline (units of the original 34x76 image)."""
    p=np.array(points,'float32')*[w/34,h/76];seg=np.linalg.norm(np.diff(p,axis=0),axis=1);t=np.concatenate([[0],np.cumsum(seg)])/max(seg.sum(),1)
    n=int(seg.sum()/1.5)+2;s=np.linspace(0,1,n);cx=np.interp(s,t,p[:,0]);cy=np.interp(s,t,p[:,1])
    jitter=np.cumsum(rng.normal(0,.35,n))*.6;cx=cx+jitter-np.linspace(0,jitter[-1],n)
    for x,y,k in zip(cx,cy,s):
        r=(r0+(r1-r0)*k**.8)*1.3*SS*(1+.12*np.sin(k*37+r0));
        x0,x1,y0,y1=int(max(x-r-1,0)),int(min(x+r+2,w)),int(max(y-r-1,0)),int(min(y+r+2,h))
        if x1<=x0 or y1<=y0:continue
        d2=(xx[y0:y1,x0:x1]-x)**2+(yy[y0:y1,x0:x1]-y)**2;z=np.sqrt(np.clip(r*r-d2,0,None))+r*(1-k)*.15
        sub=height[y0:y1,x0:x1];m=z>sub;sub[m]=z[m];tone[y0:y1,x0:x1][m]=shade
# Two main roots as in the original, the left one forking; thin side rootlets hang off both.
stroke([(9,0),(8,9),(5,20),(7,31),(6,43),(8,55),(7,64),(9,75)],1.55,.35)
stroke([(7,29),(11,37),(12,46),(10,55)],.95,.25,.9)
stroke([(25,0),(24,11),(28,22),(30,33),(26,44),(22,54),(23,64),(25,76)],1.7,.35)
stroke([(29,30),(32,38),(31,46)],.8,.22,.9)
for x,y,dx,l in [(8,8,-1,6),(5,20,-1,5),(7,42,1,5),(8,56,-1,4),(24,10,1,5),(30,32,1,3),(26,44,-1,6),(22,55,1,5),(23,66,-1,4),(12,46,1,3)]:
    stroke([(x,y),(x+dx*l*.6,y+l*.35),(x+dx*l,y+l*.8)],.5,.15,.85)
# Small knots of soil where the roots leave the ceiling; no ceiling surface is painted.
for x,y,r in [(9,1,1.9),(11,.5,1.1),(25,1,2.0),(23,.4,1.2),(27,.6,1.0)]:stroke([(x,y),(x+.4,y+.6)],r,r*.85,.7)
alpha=height>0
gy,gx=np.gradient(height);nz=1/np.sqrt(1+gx**2+gy**2);light=((-gx*-.55+-gy*-.45)*nz+nz*.7).clip(0) # upper-left light
grain=np.asarray(Image.fromarray(rng.random((h//3,w//18)).astype('float32')).resize((w,h),Image.Resampling.BICUBIC))
bark=.78+.30*grain+.10*np.sin(yy/SS*2.6+xx/SS*.7)
base=np.array([92,66,47],'float32') # #5C4232 wood/leather family
rgb=base*((.38+.95*light)*bark*tone)[:,:,None]
soil=np.clip(1-yy/(2.2*SS),0,1)*.6;rgb=rgb*(1-soil[:,:,None])+np.array([48,42,36])*(.5+.6*light)[:,:,None]*soil[:,:,None]
rgb*=np.clip(.72+yy/h*.4,0,1)[:,:,None] # darker near the ceiling, as on the original
pixels=np.dstack([rgb.clip(0,255),alpha*255.]).round().astype('uint8');pixels[~alpha]=0
body=Image.fromarray(pixels,'RGBA');(R/MASTER).parent.mkdir(parents=True,exist_ok=True);body.save(R/MASTER)
small=body.convert('RGBa').resize((W,H),Image.Resampling.LANCZOS).convert('RGBA');small.putalpha(small.getchannel('A').point(lambda a:a if a>28 else 0))
frame=Image.new('RGBA',CELL);frame.alpha_composite(small,((CELL[0]-W)//2,TOP))
sheet=Image.new('RGBA',(CELL[0]*3,CELL[1]*4))
for r in range(4):
    for c in range(3):sheet.alpha_composite(frame,(c*CELL[0],r*CELL[1]))
sheet.save(R/DEST);sha=lambda f:hashlib.sha256((R/f).read_bytes()).hexdigest()
record={'resource':'ROOTS1.IMG','status':'amostra para avaliação; sem aprovação visual','scope':'somente Map026, objetos hammerfell39.prop.mif2.10 e hammerfell39.prop.mif15.27',
 'reference':{'file':'GLOBAL.BSA/ROOTS1.IMG','sha256':'aa1fce569b8c4f511587d1e7e693a3117880fbfc2ab9a7c6219364877da657cc','size':[34,76],'inf':'RD1.INF @FLATS roots1.img Y:-50 (sem F:1)','role':'duas raízes pendentes do teto com radículas; nenhum pixel original usado ou distribuído'},
 'method':'Pintura procedural determinística deste script; sem geração por IA','master':{'file':MASTER,'sha256':sha(MASTER),'size':[w,h]},
 'export':{'file':DEST,'sha256':sha(DEST),'cell':CELL,'alphaBox':frame.getbbox(),'identicalFrames':12},
 'placement':{'anchor':'centro inferior do tile de origem','visualSpanAboveFloor':[CELL[1]-TOP-H,CELL[1]-TOP],'layer':'acima do personagem, passável','scale':'0,82 px por pixel original, igual à coluna proposta'}}
(A/'exports.json').write_text(json.dumps(record,ensure_ascii=False,indent=1)+'\n',encoding='utf8',newline='\n');print(record['export'],record['placement'])
