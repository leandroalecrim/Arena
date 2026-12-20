"""One static hanging-roots sprite (ROOTS2.IMG identity) for the Hammerfell dungeon 39 pilot only.

RD1.INF declares roots2.img with Y:-50 and without F:1: it hangs from the ceiling and does not block.
ROOTS2 is not a resized ROOTS1: three roots leave the ceiling, the two on the left cross and close a
loop, and a single long tail continues below it; the right root is shorter. Deterministic painting;
the original 36x88 image is only measured, its pixels are neither used nor shipped.
"""
from pathlib import Path
from PIL import Image
import hashlib,json
import numpy as np
R=Path(__file__).resolve().parents[1];A=R/'doc/arte/hammerfell39-roots2-v01';A.mkdir(parents=True,exist_ok=True)
MASTER='art/masters/hammerfell39-roots2-v01/roots2-source.png';DEST='img/characters/!$Arena_Hammerfell39_Roots2_V01.png'
K=8;W,H=30,72;CELL=(48,112);TOP=3;OW,OH=36,88 # 0.82 px per original pixel; body hangs from the top of the cell
w,h=W*K,H*K;gen=np.random.default_rng(2039)
Y,X=np.mgrid[0:h,0:w].astype('float32');relief=np.zeros((h,w),'float32');dim=np.ones((h,w),'float32')
def root(path,thick,thin,value=1.0,wobble=.5):
    """Tapered cylinder following a path given in original pixels."""
    pts=np.array(path,'float32')*[w/OW,h/OH];lengths=np.hypot(*np.diff(pts,axis=0).T);acc=np.r_[0,np.cumsum(lengths)];total=acc[-1]
    samples=np.linspace(0,total,int(total/1.2)+2);px=np.interp(samples,acc,pts[:,0]);py=np.interp(samples,acc,pts[:,1])
    drift=np.convolve(gen.normal(0,wobble*K/3,len(px)),np.ones(9)/9,'same');px=px+drift
    for i,(x,y) in enumerate(zip(px,py)):
        f=samples[i]/total;r=(thick+(thin-thick)*f**.7)*K*(1+.15*np.sin(f*29+thick*3))
        a,b,c,d=int(max(x-r-1,0)),int(min(x+r+2,w)),int(max(y-r-1,0)),int(min(y+r+2,h))
        if a>=b or c>=d:continue
        z=np.sqrt(np.clip(r*r-(X[c:d,a:b]-x)**2-(Y[c:d,a:b]-y)**2,0,None));v=relief[c:d,a:b];m=z>v;v[m]=z[m];dim[c:d,a:b][m]=value
# Left pair: two roots that cross twice and close a loop, then one long tail.
root([(7,0),(8,9),(13,19),(12,28),(6,38),(4,47),(7,55),(11,61),(13,70),(11,78),(9,87)],1.8,.35,1.0,.9)
root([(15,0),(13,9),(8,18),(5,28),(9,40),(13,49),(10,58)],1.6,.45,.9,.9)
# Right root, shorter, swinging outwards before it ends.
root([(27,0),(28,8),(31,17),(29,27),(27,36),(26,44),(29,52),(31,60)],1.5,.35,1.0,.9)
for x,y,dx,l in [(7,11,-1,4),(5,24,-1,5),(15,22,1,4),(13,33,-1,5),(4,46,-1,5),(12,64,1,4),(10,74,-1,5),(31,15,1,4),(26,40,-1,4),(29,52,1,5),(16,10,-1,3)]:
    root([(x,y),(x+dx*l*.5,y+l*.3),(x+dx*l,y+l*.75)],.6,.15,.85,.2)
for x,r in [(7,2.0),(15,1.8),(27,1.9)]:root([(x-.5,0),(x+.5,.8)],r,r*.8,.7,0) # soil knots at the ceiling
alpha=relief>0
gy,gx=np.gradient(relief);n=1/np.sqrt(1+gx*gx+gy*gy);lit=((gx*.55+gy*.45)*n+.7*n).clip(0) # light from the upper left
fibre=np.asarray(Image.fromarray(gen.random((h//4,w//20)).astype('float32')).resize((w,h),Image.Resampling.BICUBIC))
bark=(.80+.28*fibre)*(1+.08*np.sin(Y/K*3.1+X/K*.5))
wood=np.array([90,64,46],'float32') # wood/leather family of the palette, readable on the gravel
rgb=wood*((.36+.95*lit)*bark*dim)[:,:,None]
earth=np.clip(1-Y/(2.4*K),0,1)*.6;rgb=rgb*(1-earth[:,:,None])+np.array([50,44,37])*(.5+.6*lit)[:,:,None]*earth[:,:,None]
rgb*=np.clip(.70+Y/h*.42,0,1)[:,:,None]
px=np.dstack([rgb.clip(0,255),alpha*255.]).round().astype('uint8');px[~alpha]=0
body=Image.fromarray(px,'RGBA');(R/MASTER).parent.mkdir(parents=True,exist_ok=True);body.save(R/MASTER)
small=body.convert('RGBa').resize((W,H),Image.Resampling.LANCZOS).convert('RGBA');small.putalpha(small.getchannel('A').point(lambda a:a if a>28 else 0))
frame=Image.new('RGBA',CELL);frame.alpha_composite(small,((CELL[0]-W)//2,TOP));sheet=Image.new('RGBA',(CELL[0]*3,CELL[1]*4))
for i in range(12):sheet.alpha_composite(frame,(i%3*CELL[0],i//3*CELL[1]))
sheet.save(R/DEST);sha=lambda f:hashlib.sha256((R/f).read_bytes()).hexdigest()
record={'resource':'ROOTS2.IMG','status':'amostra para avaliação; sem aprovação visual','scope':'somente Map026, objetos hammerfell39.prop.mif55.1 e hammerfell39.prop.mif62.13',
 'reference':{'file':'GLOBAL.BSA/ROOTS2.IMG','sha256':'8611597955a5c96d06108d081d70f3d68d9e7f136cae0688c7b63ec437cd688f','size':[OW,OH],'inf':'RD1.INF @FLATS roots2.img Y:-50 (sem F:1)',
  'differenceFromROOTS1':'três raízes em vez de duas; as duas da esquerda se cruzam e fecham um laço, seguido de uma cauda única mais longa; a da direita é mais curta. 36×88 contra 34×76; mesma paleta média.','role':'forma e proporções; nenhum pixel original usado ou distribuído'},
 'method':'Pintura procedural determinística deste script; sem geração por IA; independente da proposta de ROOTS1','master':{'file':MASTER,'sha256':sha(MASTER),'size':[w,h]},
 'export':{'file':DEST,'sha256':sha(DEST),'cell':CELL,'alphaBox':frame.getbbox(),'identicalFrames':12},
 'placement':{'anchor':'centro inferior do tile de origem','visualSpanAboveFloor':[CELL[1]-TOP-H,CELL[1]-TOP],'layer':'acima do personagem e passável, como o evento da base','transparency':'nenhuma nesta branch'}}
(A/'exports.json').write_text(json.dumps(record,ensure_ascii=False,indent=1)+'\n',encoding='utf8',newline='\n');print(record['export'],record['placement']['visualSpanAboveFloor'])
