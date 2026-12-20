"""One static fluted column (NCOLUMN1.IMG identity) for the Hammerfell dungeon 39 pilot only.

Deterministic painting: the surface is the approved stone master; silhouette proportions were
measured on the original 56x130 image. No original pixel is read, copied or shipped.
"""
from pathlib import Path
from PIL import Image
import hashlib,json
import numpy as np
R=Path(__file__).resolve().parents[1];A=R/'doc/arte/hammerfell39-column-v01';A.mkdir(parents=True,exist_ok=True)
STONE='art/masters/pedra-piso-parede-v01.png';CROP=(515,400,785,612)
MASTER='art/masters/hammerfell39-column-v01/column-source.png';DEST='img/characters/!$Arena_Hammerfell39_Column_V01.png'
SS=8;W,H=46,107;CELL=(64,112);FOOT=2 # final body, sheet cell and transparent margin under the support
w,h=W*SS,H*SS
# (y, half width, depth) in the 130 x 56 units measured on the original silhouette.
PROFILE=[(0,25,'flat'),(8,25,'flat'),(8.01,24,'round'),(13,25,'round'),(18,24,'round'),(20,20,'round'),(24,15.5,'round'),(27,14.2,'round'),(27.5,14.2,'shaft'),(60,15.3,'shaft'),(101,17,'shaft'),
 (101.5,18.5,'round'),(104,19.5,'round'),(106.5,18.5,'round'),(107,19,'round'),(110,23,'round'),(114,25.2,'round'),(118,24,'round'),(119.5,22,'round'),(119.8,28,'flat'),(130,28,'flat')]
ys=np.array([p[0] for p in PROFILE])*h/130;rs=np.array([p[1] for p in PROFILE])*w/56
y=np.arange(h);radius=np.interp(y,ys,rs);kind=np.array([PROFILE[max(0,np.searchsorted(ys,v,side='right')-1)][2] for v in y])
yy,xx=np.mgrid[0:h,0:w].astype(float);u=(xx-(w-1)/2)/radius[:,None]
rng=np.random.default_rng(39)
def noise(cells):
    small=rng.random((cells*h//w+2,cells+2)).astype('float32');return np.asarray(Image.fromarray(small).resize((w,h),Image.Resampling.BICUBIC))
# Worn silhouette: at most about half a final pixel, strongest on the edges of plinth and capital.
wear=(noise(14)-.35).clip(0)*SS*1.1/radius[:,None]
alpha=np.abs(u)<=1-wear
# Outward surface direction; light comes from the upper left as in the other props.
flat=(kind=='flat')[:,None];shaft=(kind=='shaft')[:,None];v=u.clip(-1,1)
nx=np.where(flat,0,v);slope=np.gradient(radius)/1.0;ny=np.where(flat,0,-slope[:,None].clip(-1.3,1.3)*.62)
nz=np.sqrt((1-nx**2).clip(.02))
light=(nx*-.50+ny*.55+nz*.72).clip(0)
shade=.40+.78*light
shade=np.where(flat,1.0-.10*u,shade)
# Seven visible flutes, equally spaced around the shaft, fading at both ends.
angle=np.arcsin(v);flute=np.cos(angle*14);depth=np.interp(y,np.array([27.5,32,97,101])*h/130,[0,1,1,0])[:,None]*shaft
shade*=1+depth*(.20*flute-.14);shade*=1+depth*.16*np.sin(angle*14)*np.cos(angle)
# Contact shadows below overhangs and lit upper edges of the horizontal mouldings.
def band(at,size,amount):
    global shade
    d=yy-at*h/130;shade=shade*(1+amount*np.exp(-(d/(size*h/130))**2)*(d>=0))
band(0,1.1,.75);band(8,2.2,-.55);band(20,2.5,-.22);band(27,5,-.38);band(101.5,1.0,.35);band(106.5,1.6,-.50);band(118.5,1.6,-.55);band(119.8,1.1,.65);band(127,4,-.40)
shade*=1-.40*np.abs(u.clip(-1,1))**7
# Approved stone surface, mirrored vertically only to extend it; local contrast kept, broad lighting removed.
stone=np.asarray(Image.open(R/STONE).convert('RGB').crop(CROP)).astype(float)
broad=np.asarray(Image.open(R/STONE).convert('L').crop(CROP).resize((6,5),Image.Resampling.BOX).resize((CROP[2]-CROP[0],CROP[3]-CROP[1]),Image.Resampling.BICUBIC)).astype(float)
stone=stone/broad[:,:,None]*broad.mean();tile=np.concatenate([stone,stone[:,::-1]],1);tile=np.concatenate([tile,tile[::-1]],0)
th,tw=tile.shape[:2];sx=((angle/np.pi+.5)*(CROP[2]-CROP[0]-40)+6+34*np.sin(yy/h*5)**2).astype(int);surface=tile[(yy*.72+60).astype(int)%th,sx]
grey=surface.mean(2,keepdims=True);surface=grey+(surface-grey)*.55 # cooler and calmer, towards the slate palette
surface=surface*np.array([.96,.99,1.07])
blotch=.80+.40*noise(7);rgb=surface*(shade*blotch)[:,:,None]*1.12
# Sparse moss: plinth, torus and one corner of the capital, as on the original.
place=np.interp(y,np.array([0,6,14,104,112,130])*h/130,[.42,.30,.04,.04,.26,.46])[:,None];damp=noise(11)*.65+noise(26)*.35
moss=((damp+place-.92)*5).clip(0,.62);moss*=np.where((yy<20*h/130)&(u<.1),.25,1)
rgb=rgb*(1-moss[:,:,None])+np.array([50,57,33])*(.40+.70*shade)[:,:,None]*moss[:,:,None]
# Two chipped cracks across the shaft.
for x0,y0,dx in [(-.55,46,.9),(.15,82,.7)]:
    t=(u-x0)/dx;path=y0*h/130+(t*7+.9*np.sin(t*11)+.5*np.sin(t*29))*SS*.8;d=np.abs(yy-path)/SS;on=(t>0)&(t<1)
    rgb*=np.where(on,1-.50*np.exp(-(d/.45)**2),1)[:,:,None];rgb*=np.where(on,1+.18*np.exp(-((yy-path-SS)/SS/.5)**2),1)[:,:,None]
pixels=np.dstack([rgb.clip(0,255),alpha*255.]).round().astype('uint8');pixels[~alpha]=0
body=Image.fromarray(pixels,'RGBA');(R/MASTER).parent.mkdir(parents=True,exist_ok=True);body.save(R/MASTER)
small=body.convert('RGBa').resize((W,H),Image.Resampling.LANCZOS).convert('RGBA');small.putalpha(small.getchannel('A').point(lambda a:a if a>24 else 0))
frame=Image.new('RGBA',CELL);frame.alpha_composite(small,((CELL[0]-W)//2,CELL[1]-FOOT-H))
sheet=Image.new('RGBA',(CELL[0]*3,CELL[1]*4))
for r in range(4):
    for c in range(3):sheet.alpha_composite(frame,(c*CELL[0],r*CELL[1]))
sheet.save(R/DEST);sha=lambda f:hashlib.sha256((R/f).read_bytes()).hexdigest()
record={'resource':'NCOLUMN1.IMG','status':'amostra para avaliação; sem aprovação visual','scope':'somente Map026, objeto hammerfell39.prop.mif54.29',
 'reference':{'file':'GLOBAL.BSA/NCOLUMN1.IMG','sha256':'193617b6d9009eb4045f3ab9333e83f37f982483fb8330f7f0afef06e04eea00','size':[56,130],'inf':'RD1.INF @FLATS ncolumn1.img F:1','role':'silhueta, proporções e musgo; nenhum pixel original usado ou distribuído'},
 'material':{'file':STONE,'sha256':sha(STONE),'crop':CROP,'role':'superfície de pedra já integrada ao projeto'},
 'method':'Pintura procedural determinística deste script; sem geração por IA','master':{'file':MASTER,'sha256':sha(MASTER),'size':[w,h]},
 'export':{'file':DEST,'sha256':sha(DEST),'cell':CELL,'alphaBox':frame.getbbox(),'identicalFrames':12},'support':{'tiles':[1,1],'anchor':'centro inferior','bottomMargin':FOOT}}
(A/'exports.json').write_text(json.dumps(record,ensure_ascii=False,indent=1)+'\n',encoding='utf8',newline='\n');print(record['export'])
