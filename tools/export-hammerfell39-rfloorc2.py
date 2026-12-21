"""Floor panel overlay (RFLOORC.SET frame 2 identity) for the Hammerfell dungeon 39 pilot only.

The original frame is plain rough floor with an iron-framed square panel: red planks, a horned
skull in relief and a hasp with a ring on the south edge. RD1.INF lists it only as a floor texture
(@FLOORS, *BOXCAP 2); no trigger, lock or other function is declared, and none is implemented.
The overlay covers one source cell (3x3 tiles) and goes on map layer 1 over the existing gravel,
so the surrounding floor stays continuous. Deterministic painting; the original 64x64 frame is
only measured, its pixels are neither used nor shipped.
"""
from pathlib import Path
from PIL import Image
import hashlib,json
import numpy as np
R=Path(__file__).resolve().parents[1];A=R/'doc/arte/hammerfell39-rfloorc2-v01';A.mkdir(parents=True,exist_ok=True)
MASTER='art/masters/hammerfell39-rfloorc2-v01/rfloorc2-source.png';DEST='img/tilesets/Arena_Hammerfell39_RFloorC2_V01.png'
CELL=144;SS=8;N=CELL*SS;U=N/64 # one source cell = 64 original units = 3x3 tiles
yy,xx=(np.mgrid[0:N,0:N].astype('float32')+.5)/U;rng=np.random.default_rng(3908)
def noise(cells):
    a=rng.random((cells+2,cells+2)).astype('float32');return np.asarray(Image.fromarray(a).resize((N,N),Image.Resampling.BICUBIC))
def box(x0,y0,x1,y1,soft=.35):
    d=np.maximum.reduce([x0-xx,xx-x1,y0-yy,yy-y1]);return np.clip(.5-d/soft,0,1),-d
def disc(cx,cy,rx,ry):return ((xx-cx)/rx)**2+((yy-cy)/ry)**2
def tube(points,r0,r1):
    """Height of a tapered round stroke through points (original units)."""
    out=np.zeros((N,N),'float32');p=np.array(points,'float32');seg=np.linalg.norm(np.diff(p,axis=0),axis=1);acc=np.r_[0,np.cumsum(seg)]
    for t in np.linspace(0,acc[-1],int(acc[-1]*6)+2):
        x,y=np.interp(t,acc,p[:,0]),np.interp(t,acc,p[:,1]);r=r0+(r1-r0)*t/acc[-1]
        sl=(slice(max(int((y-r-1)*U),0),min(int((y+r+1)*U)+1,N)),slice(max(int((x-r-1)*U),0),min(int((x+r+1)*U)+1,N)))
        out[sl]=np.maximum(out[sl],np.sqrt(np.clip(r*r-(xx[sl]-x)**2-(yy[sl]-y)**2,0,None)))
    return out
inside,_=box(16,15,50,51);outer,dist=box(13,12,53,54);frame=np.clip(outer-inside,0,1)
height=np.zeros((N,N),'float32');mat=np.zeros((N,N),'int8') # 0 none, 1 planks, 2 iron, 3 relief
# Planks: five horizontal boards with dark seams and grain.
plank=1+.25*np.sin(yy*np.pi/7.2)**8*0;seam=np.abs(((yy-15)%7.2)-3.6)>3.25
grain=noise(40)*.5+np.asarray(Image.fromarray(rng.random((8,90)).astype('float32')).resize((N,N),Image.Resampling.BICUBIC))*.5
height+=inside*(1.0-seam*.8);mat[inside>.5]=1
# Horned skull in relief, iron-grey, as on the original.
skull=np.zeros((N,N),'float32')
cran=disc(33,26,8.6,7.4);skull=np.maximum(skull,np.sqrt(np.clip(1-cran,0,None))*2.6)
jaw=disc(33,34,5.4,3.2);skull=np.maximum(skull,np.sqrt(np.clip(1-jaw,0,None))*2.0)
for sx in (-1,1):
    skull=np.maximum(skull,tube([(33+sx*6,21),(33+sx*11,18),(33+sx*15.5,21),(33+sx*16.5,28),(33+sx*14,34)],2.3,.7))
    skull=np.maximum(skull,tube([(33+sx*3,35),(33+sx*5,40),(33+sx*7.5,45)],1.4,.5))
    skull=np.maximum(skull,tube([(33+sx*8,31),(33+sx*11.5,37),(33+sx*13,43)],1.2,.4))
for ex in (29.6,36.4):skull-=np.sqrt(np.clip(1-disc(ex,26.5,2.3,2.0),0,None))*2.6
skull-=np.sqrt(np.clip(1-disc(33,30,.9,1.2),0,None))*1.4
teeth=(np.abs(yy-34.2)<.5)&(np.abs(xx-33)<4.2);skull-=teeth*.8
relief=(skull>.05)&(inside>.5);height=np.where(relief,1.2+skull,height);mat[relief]=3
# Iron frame, rivets, hasp plate and ring.
height=np.where(frame>.5,2.4+.6*np.clip(np.minimum(dist+3,-dist)/1.5,0,1),height);mat[frame>.5]=2
for cx in (16.5,20,46,49.5):
    r=disc(cx,13.6,.9,.9)<1;height=np.where(r,3.6-disc(cx,13.6,.9,.9),height);mat[r]=2
hasp,_=box(27,45.5,39,50.5);height=np.where(hasp>.5,2.6,height);mat[hasp>.5]=2
ring=tube([(30,49.5),(30,53.3),(36,53.3),(36,49.5)],.55,.55);height=np.where(ring>0,3+ring,height);mat[ring>0]=2
alpha=outer>.5
gy,gx=np.gradient(height*U/6);nz=1/np.sqrt(1+gx*gx+gy*gy);light=((gx*.6+gy*.55)*nz+.75*nz).clip(0) # upper-left light
col=np.zeros((N,N,3),'float32')
wood=np.array([96,40,27])*(0.55+.5*grain)[:,:,None]*np.where(seam,.45,1)[:,:,None]
iron=np.array([40,40,46])*(.85+.3*noise(30))[:,:,None]
stone=np.array([66,68,76])*(.75+.4*noise(24))[:,:,None]
for m,c in [(1,wood),(2,iron),(3,stone)]:col[mat==m]=c[mat==m]
col*=(.38+.85*light)[:,:,None]*(.78+.3*noise(16))[:,:,None]
col[mat==1]*=np.clip(1-.6*np.exp(-np.maximum(np.minimum(xx-16,51-xx).clip(0),0)/1.2)[mat==1],0,1)[:,None]*0+1
# Shadow of the frame and relief on the planks (light from the upper left).
cast=np.zeros((N,N),'float32');sh=int(.9*U);cast[sh:,sh:]=np.maximum(height[:-sh,:-sh]-height[sh:,sh:],0)
col*=np.clip(1-.18*cast,0.45,1)[:,:,None]
rust=np.clip((noise(18)-.62)*3,0,1)*(mat==2);col=col*(1-rust[:,:,None]*.5)+np.array([92,52,30])*rust[:,:,None]*.5
px=np.dstack([col.clip(0,255),alpha*255.]).round().astype('uint8');px[~alpha]=0
# The map is mirrored in X, like every other cell of the pilot.
body=Image.fromarray(px,'RGBA').transpose(Image.Transpose.FLIP_LEFT_RIGHT);(R/MASTER).parent.mkdir(parents=True,exist_ok=True);body.save(R/MASTER)
small=body.convert('RGBa').resize((CELL,CELL),Image.Resampling.LANCZOS).convert('RGBA');small.putalpha(small.getchannel('A').point(lambda a:255 if a>=128 else 0))
sheet=Image.new('RGBA',(768,768))
for r in range(3):
    for c in range(3):sheet.alpha_composite(small.crop((c*48,r*48,c*48+48,r*48+48)),(c*48,r*48)) # tile id 768+8r+c
sheet.save(R/DEST);sha=lambda f:hashlib.sha256((R/f).read_bytes()).hexdigest()
record={'resource':'RFLOORC.SET#2','status':'amostra para avaliação; sem aprovação visual','scope':'somente Map026, 31 células FLOR 8',
 'reference':{'file':'GLOBAL.BSA/RFLOORC.SET, quadro 2 (bytes 8192–12287)','sha256':'2a397a4f1f7cf4f91e494168ad2d11ef6cc74a69d1f7360c6697cee7977f2cc9','inf':'RD1.INF @FLOORS *BOXCAP 2 rfloorc.set #3 (índice de piso 8)',
  'content':'piso áspero com painel quadrado de moldura de ferro, tábuas avermelhadas, crânio com chifres em relevo e ferrolho com argola na borda sul','function':'nenhuma declarada: textura de piso, sem TRIG/LOCK nas células; não implementada','role':'forma e proporções; nenhum pixel original usado ou distribuído'},
 'method':'Pintura procedural determinística deste script; sem geração por IA','master':{'file':MASTER,'sha256':sha(MASTER),'size':[N,N]},
 'export':{'file':DEST,'sha256':sha(DEST),'tiles':'E, ids 768+8×linha+coluna (3×3)','layer':1,'flags':0,'alphaBox':small.getbbox()},
 'placement':'sobreposição na camada 1 sobre o cascalho existente; espelhada em X como a planta'}
(A/'exports.json').write_text(json.dumps(record,ensure_ascii=False,indent=1)+'\n',encoding='utf8',newline='\n');print(record['export'])
