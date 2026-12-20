"""STAIRUP exit face for the Hammerfell dungeon 39 pilot only.

Reference: STAIRUP.IMG (64x64 wall texture of the LEVELUP voxel). It shows a rectangular opening
with rounded upper corners framed by squared grey stone blocks (three in the lintel, stacked blocks
in each jamb), and stone steps that climb away into darkness. Orthographic translation: the texture
becomes the 3x2-tile front face of the stair cell (144x96, like the pilot's doors); the steps are
drawn as treads that shrink and darken toward a vanishing line, as on the reference. Deterministic
painting; the original pixels are only measured, never used or shipped.
"""
from pathlib import Path
from PIL import Image
import hashlib,json
import numpy as np
R=Path(__file__).resolve().parents[1];A=R/'doc/arte/hammerfell39-stairup-v01';A.mkdir(parents=True,exist_ok=True)
MASTER='art/masters/hammerfell39-stairup-v01/stairup-source.png';DEST='img/characters/!$Arena_Hammerfell39_StairUp_V01.png'
FW,FH=144,96;SS=8;W,H=FW*SS,FH*SS;U=SS # units = final pixels
yy,xx=(np.mgrid[0:H,0:W].astype('float32')+.5)/U;rng=np.random.default_rng(3910)
def noise(cx,cy):
    a=rng.random((cy+2,cx+2)).astype('float32');return np.asarray(Image.fromarray(a).resize((W,H),Image.Resampling.BICUBIC))
def rbox(x0,y0,x1,y1,r=1.2):
    """Signed distance (negative inside) of a rounded rectangle."""
    cx,cy,hx,hy=(x0+x1)/2,(y0+y1)/2,(x1-x0)/2-r,(y1-y0)/2-r
    qx,qy=np.abs(xx-cx)-hx,np.abs(yy-cy)-hy;return np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-r
# Opening: x 28..116, from y 18 to the floor line; rounded upper corners (radius 14), as on the reference.
OX0,OX1,OY0,RAD=28,116,19,16
ox=np.clip(xx,OX0+RAD,OX1-RAD);opening=(xx>OX0)&(xx<OX1)&(yy>OY0)&(np.hypot(xx-ox,np.minimum(yy-(OY0+RAD),0))<RAD)
# Masonry frame: lintel of three blocks, four blocks per jamb, mortar between.
blocks=[(2,1,43,18),(45,1,99,18),(101,1,142,18)]+[(x0,y0,x1,y1) for x0,x1 in((2,27),(117,142)) for y0,y1 in((20,38),(40,57),(59,76),(78,95))]
height=np.zeros((H,W),'float32');stone=np.zeros((H,W),bool);bid=np.full((H,W),-1)
for i,b in enumerate(blocks):
    d=rbox(*b,r=2.2);inside=(d<0)&~opening;h=np.clip(-d/2.6,0,1)**.7*(1+.3*noise(10,7)+.25*noise(48,32));upd=inside&(h>height);height[upd]=h[upd];stone|=inside;bid[upd]=i
mortar=~stone&~opening&(xx>1)&(xx<143)&(yy>.5)
# Passage: dark side walls converging and steps receding to a vanishing line at y 30.
VY,BOT=30.0,96.0;t=np.clip((yy-VY)/(BOT-VY),0,1) # 0 far, 1 near
half=np.interp(t,[0,1],[16,44]);cx=72;inner=np.abs(xx-cx)<half
depth=np.log1p(9*t)/np.log(10) # perspective spacing
steps=10;phase=(depth*steps)%1;k=np.floor(depth*steps)
tread=phase>.42;nose=(phase>.38)&(phase<=.46)
pass_col=np.zeros((H,W,3),'float32')
lum=(.1+1.05*depth**1.5)
stepc=np.array([70,66,74],'float32')*(.8+.35*noise(40,30))[:,:,None]
pass_col[:]=np.where(tread[:,:,None],stepc*1.0,stepc*.62)*lum[:,:,None]
pass_col[nose]=(stepc[nose]*1.45)*lum[nose][:,None]
wallc=np.array([40,38,46],'float32')*(.75+.4*noise(14,10))[:,:,None]*(.15+.7*depth)[:,:,None]*.9
pass_col=np.where(inner[:,:,None],pass_col,wallc)
pass_col[yy<VY]=np.array([13,13,22])*(.8+.4*noise(8,6))[yy<VY][:,None]
pass_col*=np.clip((yy-OY0)/10,.35,1)[:,:,None] # lintel shadow
# Stone shading (light from the upper left, like the pilot's walls).
gy,gx=np.gradient(height*U*1.4);nz=1/np.sqrt(1+gx*gx+gy*gy);light=((-gx*.5-gy*.55)*nz*1.4+.8*nz).clip(0,1.4)
tone=np.array([92,87,92],'float32')*(.62+.3*noise(30,20)+.3*noise(110,72))[:,:,None]*(1+.06*(bid%3-1))[:,:,None]
edge=np.clip(1-height*1.6,0,1);stone_col=tone*(.42+.62*light)[:,:,None]*(1-.35*edge)[:,:,None]
spots=np.clip((noise(22,14)-.66)*4,0,1)*stone;stone_col=stone_col*(1-.3*spots[:,:,None])
col=np.where(opening[:,:,None],pass_col,np.where(stone[:,:,None],stone_col,np.array([20,18,22],'float32')))
alpha=(opening|stone|mortar)
px=np.dstack([col.clip(0,255),alpha*255.]).round().astype('uint8');px[~alpha]=0
body=Image.fromarray(px,'RGBA');(R/MASTER).parent.mkdir(parents=True,exist_ok=True);body.save(R/MASTER)
small=body.convert('RGBa').resize((FW,FH),Image.Resampling.LANCZOS).convert('RGBA');small.putalpha(small.getchannel('A').point(lambda a:255 if a>=128 else 0))
frame=Image.new('RGBA',(144,144));frame.alpha_composite(small,(0,48)) # bottom-anchored: only the 2-tile wall face
sheet=Image.new('RGBA',(432,576))
for r in range(4):
    for c in range(3):sheet.alpha_composite(frame,(c*144,r*144))
sheet.save(R/DEST);sha=lambda f:hashlib.sha256((R/f).read_bytes()).hexdigest()
record={'resource':'STAIRUP.IMG','status':'amostra para avaliação; sem aprovação visual','scope':'somente o evento de saída do Map026',
 'reference':{'file':'GLOBAL.BSA/STAIRUP.IMG, textura 64×64 sem cabeçalho','sha256':'16661148e4eac64ac967080d1754e7753c7a3ec44b1770458899bd453a390da9',
  'link':'RANDOM1.MIF: voxel LEVELUP em MIF (42,10), único acesso deste nível; RD1.INF *LEVELUP usa STAIRUP.IMG',
  'confirmed':'vão retangular de cantos superiores arredondados, moldura de blocos de pedra cinza (três no lintel), degraus de pedra subindo para o escuro',
  'translation':'face frontal 3×2 tiles da célula da escada, como as portas do piloto; degraus em fuga vertical',
  'interpretation':'quantidade de degraus, desgaste e tons ajustados à parede escura do piloto'},
 'method':'Pintura procedural determinística deste script; sem geração por IA; nenhum pixel original usado','master':{'file':MASTER,'sha256':sha(MASTER),'size':[W,H]},
 'export':{'file':DEST,'sha256':sha(DEST),'frame':[144,144],'content':[144,96],'anchor':'base do tile do evento; 12 quadros iguais'}}
(A/'exports.json').write_text(json.dumps(record,ensure_ascii=False,indent=1)+'\n',encoding='utf8',newline='\n');print(record['export']['sha256'][:12])
