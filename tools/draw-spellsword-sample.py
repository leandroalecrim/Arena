"""REPROVADA em 21/12/2026 (não atende a direção de arte); mantida só para reprodução do registro.
Amostra visual candidata do Spellsword (família CHN masculina) para o piloto Hammerfell 39.

Desenho procedural autoral (sem pixels originais, sem gerador de imagem). Gera mestres e exportações em
art/candidates/spellsword-v01/ e pranchas descartáveis em doc/arte/spellsword-v01/.
Uso: python tools/draw-spellsword-sample.py
"""
import numpy as np, math, random, json, hashlib
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

def hexrgb(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in (0,2,4)],np.float32)

class Canvas:
    def __init__(s,w,h,S=8,light=(-0.55,-0.83)):
        s.w,s.h,s.S=w,h,S; s.W,s.H=w*S,h*S
        s.rgb=np.zeros((s.H,s.W,3),np.float32); s.a=np.zeros((s.H,s.W),np.float32); s.light=light; s.fy=lambda y:y; s.fx=lambda x,y:x
    def P(s,pts): return [(s.fx(x,y)*s.S,s.fy(y)*s.S) for x,y in pts]
    def mask(s,shapes):
        im=Image.new('L',(s.W,s.H),0); d=ImageDraw.Draw(im)
        for sh in shapes:
            k=sh[0]
            if k=='poly': d.polygon(s.P(sh[1]),fill=255)
            elif k=='ell':
                (cx,cy),rx,ry=sh[1],sh[2],sh[3]; X=s.fx(cx,cy); d.ellipse([ (X-rx)*s.S,s.fy(cy-ry)*s.S,(X+rx)*s.S,s.fy(cy+ry)*s.S],fill=255)
            elif k=='limb':
                (x1,y1),(x2,y2),w1,w2=sh[1],sh[2],sh[3],sh[4]
                dx,dy=x2-x1,y2-y1; L=math.hypot(dx,dy) or 1; nx,ny=-dy/L,dx/L
                d.polygon(s.P([(x1+nx*w1/2,y1+ny*w1/2),(x2+nx*w2/2,y2+ny*w2/2),(x2-nx*w2/2,y2-ny*w2/2),(x1-nx*w1/2,y1-ny*w1/2)]),fill=255)
                for (cx,cy),r in (((x1,y1),w1/2),((x2,y2),w2/2)): X=s.fx(cx,cy); d.ellipse([(X-r)*s.S,s.fy(cy-r)*s.S,(X+r)*s.S,s.fy(cy+r)*s.S],fill=255)
            elif k=='sub':
                sub=s.mask(sh[1]); im=Image.fromarray(np.minimum(np.array(im),255-np.array(sub)).astype(np.uint8))
                d=ImageDraw.Draw(im)
        return im
    def blur(s,im,r): return np.array(im.filter(ImageFilter.GaussianBlur(r*s.S)),np.float32)/255
    def shift(s,arr,dx,dy):
        dx,dy=int(round(dx*s.S)),int(round(dy*s.S)); out=np.zeros_like(arr)
        H,W=arr.shape[:2]
        ys=slice(max(dy,0),H+min(dy,0)); yd=slice(max(-dy,0),H+min(-dy,0))
        xs=slice(max(dx,0),W+min(dx,0)); xd=slice(max(-dx,0),W+min(-dx,0))
        out[ys,xs]=arr[yd,xd]; return out
    def part(s,shapes,base,lit=None,dark=None,round_=1.6,contrast=1.0,tex=None,texamt=0.0,clip=None,shadow=0.35,rim=0.0,noise=0.04,seed=1):
        m=s.mask(shapes)
        if clip is not None: m=Image.fromarray(np.minimum(np.array(m),np.array(clip)).astype(np.uint8))
        a=np.array(m,np.float32)/255
        if a.max()==0: return m
        b=s.blur(m,round_)
        lx,ly=s.light; d=round_*0.9
        diff=b-s.shift(b,-lx*d,-ly*d)  # positive on lit edges
        # broad form light: gradient across shape bbox
        illum=np.clip(0.5+contrast*1.6*diff,0,1)
        base=hexrgb(base); lit=hexrgb(lit) if lit else np.minimum(base*1.45+18,255); dark=hexrgb(dark) if dark else base*0.45
        t=illum[...,None]
        col=np.where(t<0.5, dark+(base-dark)*(t*2), base+(lit-base)*((t-0.5)*2))
        if tex is not None: col=col*(1-texamt+texamt*tex[...,None])
        if noise:
            rng=np.random.default_rng(seed); n=rng.normal(0,1,(s.H//s.S+1,s.W//s.S+1)).astype(np.float32)
            n=np.kron(n,np.ones((s.S,s.S),np.float32))[:s.H,:s.W]
            n=np.array(Image.fromarray(((n*30)+128).clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(s.S*0.5)),np.float32)/128-1
            col=col*(1+noise*n[...,None])
        if rim: 
            col=col+rim*255*np.clip(diff*3,0,1)[...,None]
        # cast soft shadow of this part onto what is below
        if shadow:
            sh=s.blur(m,1.2); sh=s.shift(sh,-lx*1.2,-ly*1.2)*shadow
            s.rgb*= (1-sh[...,None]*(s.a[...,None]>0))
        s.rgb=s.rgb*(1-a[...,None])+np.clip(col,0,255)*a[...,None]
        s.a=np.maximum(s.a,a); return m
    def stroke(s,pts,width,color,alpha=1.0):
        im=Image.new('L',(s.W,s.H),0); d=ImageDraw.Draw(im); d.line(s.P(pts),fill=255,width=max(1,int(width*s.S)),joint='curve')
        a=np.array(im,np.float32)/255*alpha*(s.a>0); c=hexrgb(color)
        s.rgb=s.rgb*(1-a[...,None])+c*a[...,None]
    def dab(s,center,rx,ry,color,alpha=1.0,clip=True,blur=0.3):
        m=s.mask([('ell',center,rx,ry)]); a=s.blur(m,blur)*alpha
        if clip: a=a*(s.a>0)
        s.rgb=s.rgb*(1-a[...,None])+hexrgb(color)*a[...,None]
    def tint(s,maskimg,color,alpha):
        a=np.array(maskimg,np.float32)/255*alpha; s.rgb=s.rgb*(1-a[...,None])+hexrgb(color)*a[...,None]
    def finish(s,top=1.06,bottom=0.78,left=1.06,right=0.9,edge=0.38,edge_r=0.7):
        H,W=s.H,s.W; ys,xs=np.nonzero(s.a>0.01); y0,y1=ys.min(),ys.max(); x0,x1=xs.min(),xs.max()
        gy=np.clip((np.arange(H)-y0)/(y1-y0+1),0,1); gx=np.clip((np.arange(W)-x0)/(x1-x0+1),0,1)
        g=(top+(bottom-top)*gy)[:,None]*(left+(right-left)*gx)[None,:]
        s.rgb*=g[...,None]
        am=Image.fromarray((s.a*255).astype(np.uint8)); b=s.blur(am,edge_r)
        e=np.clip(s.a-b,0,1)*2.2; s.rgb*=(1-edge*np.clip(e,0,1))[...,None]
    def image(s):
        arr=np.dstack([np.clip(s.rgb,0,255),s.a*255]).astype(np.uint8)
        big=Image.fromarray(arr,'RGBA')
        # premultiplied downsample
        pm=np.dstack([s.rgb*s.a[...,None],s.a*255]).astype(np.float32)
        imgs=[Image.fromarray(pm[...,i].clip(0,255).astype(np.uint8) if i<3 else pm[...,3].astype(np.uint8),'L') for i in range(4)]
        sm=[np.array(im.resize((s.w,s.h),Image.LANCZOS),np.float32) for im in imgs]
        A=np.clip(sm[3],0,255); rgb=np.stack(sm[:3],-1)/np.maximum(A[...,None]/255,1e-3)
        A[A<10]=0
        out=np.dstack([np.clip(rgb,0,255),A]).astype(np.uint8)
        return Image.fromarray(out,'RGBA'),big

def mail_texture(W,H,S,period=1.4,seed=3):
    p=period*S; im=Image.new('L',(W,H),110); d=ImageDraw.Draw(im); rng=random.Random(seed)
    r=p*0.42; y=0; row=0
    while y<H+p:
        x=(p/2 if row%2 else 0)
        while x<W+p:
            v=rng.randint(170,235)
            d.ellipse([x-r,y-r*0.8,x+r,y+r*0.8],outline=v,width=max(1,int(S*0.28)))
            d.point((x-r*0.4,y-r*0.5),fill=255)
            x+=p
        y+=p*0.62; row+=1
    return np.array(im.filter(ImageFilter.GaussianBlur(S*0.12)),np.float32)/255

# Ficha-base de cores do Spellsword (família CHN masculina), tons dark fantasy
MAIL=dict(base='#4f5a62',lit='#9aa5a9',dark='#1b2127')
MAIL_FAR=dict(base='#3d464d',lit='#6f7a80',dark='#14191e')
LEATHER=dict(base='#5f2b23',lit='#8e4a38',dark='#2c1310')
BOOT=dict(base='#2b2522',lit='#6a5d52',dark='#0c0a0a')
STEEL_DARK=dict(base='#4a4e52',lit='#8a8f92',dark='#1c1e21')
SKIN=dict(base='#c99d84',lit='#ecc8ae',dark='#7c5243')
HAIR=dict(base='#b08a3e',lit='#e2c873',dark='#5e4518')
BLADE=dict(base='#9aa1a4',lit='#e3e6e4',dark='#4f5659')
BRASS=dict(base='#8f7442',lit='#cdb27a',dark='#45361c')
GRIP=dict(base='#4b3021',lit='#7a5238',dark='#21140c')

def draw_battle():
    c=Canvas(192,160,S=8); tex=mail_texture(c.W,c.H,c.S,1.35)
    # far leg (anatomical right), forward
    c.part([('limb',(91,108),(84.5,127.5),8.0,6.0)],tex=tex,texamt=0.55,contrast=1.5,**MAIL_FAR,seed=2)
    c.part([('limb',(84.5,128),(81.5,146.5),5.6,4.2),('poly',[(78.6,145),(84.6,145),(85.2,152),(73.2,152),(73.8,149.8)])],contrast=1.6,**BOOT,seed=3)
    c.stroke([(82.6,131),(81.4,144)],0.45,'#6a5d52',0.5)
    c.part([('ell',(84.3,127.8),3.1,3.4)],**STEEL_DARK,seed=4)
    # near leg (anatomical left), back
    c.part([('limb',(99,108),(104,127.5),8.2,6.2)],tex=tex,texamt=0.55,contrast=1.5,**MAIL,seed=5)
    c.part([('limb',(104,128),(107.6,146.5),5.8,4.3),('poly',[(104.6,145),(110.6,145),(111.8,152),(100.6,152),(101.4,149.6)])],contrast=1.6,**BOOT,seed=6)
    c.stroke([(105.6,131),(106.8,144)],0.45,'#6a5d52',0.4)
    c.stroke([(73.4,151.6),(85,151.6)],0.6,'#050404',0.9);c.stroke([(100.8,151.6),(111.6,151.6)],0.6,'#050404',0.9)
    c.part([('ell',(103.9,127.8),3.2,3.5)],**STEEL_DARK,seed=7)
    # far arm (sword arm)
    c.part([('limb',(88,84.5),(81.5,95.5),5.8,5.0),('limb',(81.5,95.5),(75.5,100),5.0,4.4)],tex=tex,texamt=0.55,contrast=1.5,**MAIL_FAR,seed=8)
    c.part([('limb',(79.6,97.2),(75.2,100.3),4.9,4.3)],**LEATHER,seed=9)
    # sword: pommel (76,104.6) guard (70.4,98.6) tip (47.5,71)
    import math
    gx,gy=70.4,98.6; tx,ty=47.2,70.6; dx,dy=tx-gx,ty-gy; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L; nx,ny=-uy,ux
    w0=1.15; blade=[(gx+nx*w0,gy+ny*w0),(tx-ux*2.5+nx*0.55,ty-uy*2.5+ny*0.55),(tx,ty),(tx-ux*2.5-nx*0.55,ty-uy*2.5-ny*0.55),(gx-nx*w0,gy-ny*w0)]
    c.part([('poly',blade)],round_=0.5,contrast=1.4,shadow=0.2,noise=0.01,**BLADE,seed=10)
    c.stroke([(gx+ux*1.5,gy+uy*1.5),(tx-ux*7,ty-uy*7)],0.35,'#5d6467',0.7)  # fuller
    c.stroke([(gx+ux*1+nx*0.75,gy+uy*1+ny*0.75),(tx-ux*3+nx*0.35,ty-uy*3+ny*0.35)],0.25,'#f0f2ee',0.55)  # edge glint
    c.part([('limb',(gx+nx*3.6,gy+ny*3.6),(gx-nx*3.6,gy-ny*3.6),1.25,1.25)],round_=0.5,**BRASS,seed=11)
    c.part([('limb',(gx-ux*0.8,gy-uy*0.8),(76,104.8),1.45,1.35)],round_=0.5,**GRIP,seed=12)
    c.part([('ell',(76.6,105.5),1.35,1.35)],round_=0.5,**BRASS,seed=13)
    # far hand (fist around grip)
    c.part([('ell',(73.4,101.4),2.4,2.7),('poly',[(71.6,99.5),(74.8,99.2),(75.6,102.4),(72.4,103.6)])],round_=0.8,**SKIN,seed=14)
    c.stroke([(72.3,100.6),(74.6,102.6)],0.3,'#6e4636',0.6)
    # hauberk skirt
    skirt=[(86.6,102.5),(102.8,102.8),(105.2,110),(106.6,117.6),(98.2,118.6),(96.4,114.2),(94.2,118.7),(83.4,117.4),(84.2,110)]
    c.part([('poly',skirt)],tex=tex,texamt=0.6,round_=2.0,contrast=1.5,**MAIL,seed=15)
    c.stroke([(83.6,117.2),(94.2,118.5)],0.7,'#2a3137',0.8); c.stroke([(98.3,118.4),(106.4,117.4)],0.7,'#2a3137',0.8)
    c.stroke([(96.3,114.6),(95.6,107)],0.45,'#2b3238',0.7)
    # torso
    torso=[(87.2,80.6),(92,79.4),(98.2,79.6),(103.4,81.4),(105.2,86.4),(104.4,95),(103,103),(86.8,103.2),(85.2,95.4),(84.2,88.2),(85,83.4)]
    c.part([('poly',torso)],tex=tex,texamt=0.6,round_=2.6,contrast=1.6,**MAIL,seed=16)
    c.stroke([(85.3,89),(88,91.5),(89,97)],0.5,'#2c3339',0.45)   # chest plane
    c.stroke([(92,80.2),(91.4,84.5)],0.5,'#2c3339',0.35)
    # collar, sleeve seam, mail folds
    c.stroke([(91.8,80.4),(94.6,81.6),(97.8,80.6)],0.55,'#171c21',0.7)
    c.stroke([(86,95.5),(88.6,97.6),(92,98.4)],0.45,'#1b2127',0.45)
    c.stroke([(99,86),(100.4,92)],0.45,'#1b2127',0.4)
    # belt
    c.part([('poly',[(86.3,101),(103.1,101.4),(103.2,104.5),(86.2,104.3)])],round_=0.7,**LEATHER,seed=17)
    # neck + head
    c.part([('poly',[(92.6,75.5),(97.2,75.6),(98.2,80.6),(91.9,80.6)])],round_=1.0,**SKIN,seed=18)
    c.dab((95.5,79.6),3.2,1.0,'#3a2a24',0.35)
    head=[('ell',(94.4,70.2),5.0,5.9),('poly',[(90,71),(89.2,74.4),(90.4,76.6),(92.6,77.5),(95.6,77.1),(98,74.4),(97,70)]),('poly',[(89.8,69.4),(88.2,72.6),(89.6,73)])]
    c.part(head,round_=1.4,**SKIN,seed=19)
    c.part([('ell',(96.9,71.4),1.1,1.6)],round_=0.4,shadow=0.15,**SKIN,seed=20)    # ear
    c.stroke([(89.9,69.2),(91.6,68.9)],0.55,'#5b3c2c',0.75)   # brow
    c.dab((90.95,70.35),0.62,0.38,'#2a1b16',0.9)               # eye
    c.stroke([(89.6,74.9),(91.1,74.8)],0.35,'#6f4434',0.7)   # mouth
    c.dab((92.8,75.3),2.2,1.4,'#7c5243',0.25)                # jaw shadow
    hair=[('poly',[(89.3,68.3),(90.1,65.6),(92.6,63.9),(95.8,63.7),(98.6,65),(100,67.8),(99.9,71.4),(98.9,74.8),(97.8,75.8),(97.6,72.6),(96.6,69.6),(94.6,68.9),(93,67.6),(91.6,68.6)])]
    c.part(hair,round_=1.2,contrast=1.2,**HAIR,seed=21)
    for p in [[(92.2,64.6),(90.6,67.7)],[(95,64.1),(93.8,67.4)],[(97.6,65),(98.6,69.5)],[(98.9,68),(98.8,73.5)]]:
        c.stroke(p,0.3,'#e6cf86',0.45)
    c.stroke([(96.2,69.6),(97.4,73.6)],0.35,'#5e4518',0.6)
    # near arm
    c.part([('limb',(101.2,84.6),(102.8,96.2),6.0,5.2),('limb',(102.8,96.2),(96.4,102.2),5.2,4.4)],tex=tex,texamt=0.55,round_=1.8,**MAIL,seed=22)
    c.part([('limb',(101.2,98.4),(96.6,102),5.0,4.4)],round_=0.9,**LEATHER,seed=23)
    c.part([('ell',(94.6,103.4),2.2,2.5),('poly',[(93.2,101.4),(96.4,101.2),(96.2,104.6),(93.4,105.4)])],round_=0.8,**SKIN,seed=24)
    c.stroke([(93.4,104.6),(95.6,105.4)],0.3,'#6e4636',0.5)
    c.stroke([(99.4,85),(103.6,85.8)],0.5,'#1b2127',0.55)
    c.stroke([(101.4,90.5),(104.2,92.6)],0.4,'#1b2127',0.4)
    c.finish()
    return c

def draw_map():
    c=Canvas(64,80,S=12,light=(-0.5,-0.86)); tex=mail_texture(c.W,c.H,c.S,1.15)
    c.fy=lambda y: 23.0+(y-24.8)*0.974
    c.fx=lambda x,y: 32+(x-32)*1.04
    X=32
    # legs (front view, slight top-down foreshortening)
    for side,sx,seed in ((-1,28.6,2),(1,35.4,5)):
        pal=MAIL if side>0 else MAIL
        c.part([('limb',(sx-side*0.3,56),(sx+side*0.2,63.4),5.4,4.6)],tex=tex,texamt=0.55,contrast=1.5,**pal,seed=seed)
        c.part([('limb',(sx+side*0.2,64.5),(sx+side*0.5,73.5),4.3,3.7),('ell',(sx+side*0.6,75.6),2.5,2.6)],contrast=1.6,**BOOT,seed=seed+1)
        c.part([('ell',(sx+side*0.2,63.8),2.3,2.2)],**STEEL_DARK,seed=seed+2)
        c.stroke([(sx-0.9,66),(sx-0.7,73)],0.35,'#6a5d52',0.45)
    # sword in anatomical right hand = viewer's left; point down and slightly out
    import math
    gx,gy=20.6,59.4; tx,ty=17.4,76.6; dx,dy=tx-gx,ty-gy; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L; nx,ny=-uy,ux
    blade=[(gx+nx*0.85,gy+ny*0.85),(tx-ux*2+nx*0.45,ty-uy*2+ny*0.45),(tx,ty),(tx-ux*2-nx*0.45,ty-uy*2-ny*0.45),(gx-nx*0.85,gy-ny*0.85)]
    c.part([('poly',blade)],round_=0.4,contrast=1.4,shadow=0.2,noise=0.01,**BLADE,seed=9)
    c.stroke([(gx+ux*1+nx*0.4,gy+uy*1+ny*0.4),(tx-ux*3,ty-uy*3)],0.25,'#eef0ec',0.6)
    c.part([('limb',(gx+nx*2.8,gy+ny*2.8),(gx-nx*2.8,gy-ny*2.8),1.0,1.0)],round_=0.4,**BRASS,seed=10)
    c.part([('limb',(gx-ux*0.5,gy-uy*0.5),(21.6,54.6),1.2,1.1)],round_=0.4,**GRIP,seed=11)
    c.part([('ell',(21.8,53.9),1.05,1.05)],round_=0.4,**BRASS,seed=12)
    # hauberk skirt + torso
    skirt=[(25.2,50),(38.8,50),(40.4,56),(41,61.2),(33.4,61.8),(32,58.4),(30.6,61.8),(23,61.2),(23.6,56)]
    c.part([('poly',skirt)],tex=tex,texamt=0.6,round_=1.6,contrast=1.5,**MAIL,seed=13)
    c.stroke([(32,58.6),(32,52)],0.4,'#1b2127',0.6)
    c.stroke([(23.2,61),(30.6,61.6)],0.6,'#1d2429',0.7);c.stroke([(33.4,61.6),(40.8,61)],0.6,'#1d2429',0.7)
    torso=[(24.6,38.6),(28.4,37.2),(35.6,37.2),(39.4,38.6),(40.6,42),(39.6,46.8),(38.8,51),(25.2,51),(24.4,46.8),(23.4,42)]
    c.part([('poly',torso)],tex=tex,texamt=0.6,round_=2.2,contrast=1.6,**MAIL,seed=14)
    c.stroke([(29.6,38),(32,39.6),(34.4,38)],0.5,'#171c21',0.7)
    c.stroke([(27.2,44.6),(29.6,46.4)],0.4,'#1b2127',0.4);c.stroke([(36.8,44.6),(34.4,46.4)],0.4,'#1b2127',0.4)
    c.part([('poly',[(24.9,48.6),(39.1,48.6),(39.0,51.2),(25.0,51.2)])],round_=0.6,**LEATHER,seed=15)
    # arms: right (viewer left) holding sword; left relaxed
    c.part([('limb',(25.2,40),(22.8,48.4),4.4,3.9),('limb',(22.8,48.4),(21.6,55.4),3.9,3.4)],tex=tex,texamt=0.55,contrast=1.5,**MAIL,seed=16)
    c.part([('limb',(22.5,51),(21.7,55.4),3.8,3.4)],round_=0.7,**LEATHER,seed=17)
    c.part([('ell',(21.5,56.8),1.9,2.1)],round_=0.6,**SKIN,seed=18)
    c.part([('limb',(38.8,40),(41.2,48.4),4.4,3.9),('limb',(41.2,48.4),(42.4,55.4),3.9,3.4)],tex=tex,texamt=0.55,contrast=1.5,**MAIL,seed=19)
    c.part([('limb',(41.5,51),(42.3,55.4),3.8,3.4)],round_=0.7,**LEATHER,seed=20)
    c.part([('ell',(42.6,57.0),1.8,2.0)],round_=0.6,**SKIN,seed=21)
    c.stroke([(24.6,39.2),(25.8,42.4)],0.4,'#1b2127',0.5);c.stroke([(39.4,39.2),(38.2,42.4)],0.4,'#1b2127',0.5)
    # neck, head (front, slightly from above)
    c.part([('poly',[(30.2,34.4),(33.8,34.4),(34.2,37.8),(29.8,37.8)])],round_=0.8,**SKIN,seed=22)
    c.dab((32,37.2),2.6,0.8,'#3a2a24',0.35)
    c.part([('ell',(32,30.4),4.5,5.0),('poly',[(28.4,31.5),(29.3,34.6),(32,36),(34.7,34.6),(35.6,31.5)])],round_=1.1,**SKIN,seed=23)
    c.part([('ell',(27.6,31.6),0.8,1.3)],round_=0.3,shadow=0.1,**SKIN,seed=24); c.part([('ell',(36.4,31.6),0.8,1.3)],round_=0.3,shadow=0.1,**SKIN,seed=25)
    c.dab((30.3,31.2),0.55,0.35,'#2a1b16',0.9); c.dab((33.7,31.2),0.55,0.35,'#2a1b16',0.9)
    c.stroke([(29.4,30.2),(31,30.1)],0.45,'#5b3c2c',0.7); c.stroke([(33,30.1),(34.6,30.2)],0.45,'#5b3c2c',0.7)
    c.stroke([(32,31.6),(32.2,33.2)],0.35,'#8a5c48',0.6); c.stroke([(31.1,34.4),(32.9,34.4)],0.35,'#6f4434',0.7)
    hair=[('poly',[(27.4,30.6),(27.6,27.6),(29.2,25.6),(32,24.8),(34.8,25.6),(36.4,27.6),(36.6,30.6),(35.6,29.2),(34.6,28.6),(33.4,29.4),(32,28.4),(30.4,29.2),(29.2,28.4),(28.4,29.4)])]
    c.part(hair,round_=1.0,contrast=1.3,**HAIR,seed=26)
    for p in [[(30.2,25.8),(29,28.4)],[(32.4,25.4),(32,28)],[(34.4,26),(35.4,28.6)]]: c.stroke(p,0.3,'#e6cf86',0.5)
    c.finish(edge=0.42)
    return c

ROOT=Path(__file__).resolve().parents[1]
CAND=ROOT/'art/candidates/spellsword-v01'; DOC=ROOT/'doc/arte/spellsword-v01'
EVID=ROOT/'doc/evidencias/hammerfell-dungeon39'
BATTLE_GROUND=152; MAP_GROUND=76

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def patch(img,src_box,dst_xy,feather=6):
    # copia de piso vizinho com borda suavizada, somente nas previas descartaveis
    tile=img.crop(src_box).convert('RGBA'); w,h=tile.size
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rectangle([feather,feather,w-1-feather,h-1-feather],fill=255)
    tile.putalpha(m.filter(ImageFilter.GaussianBlur(feather/2))); img.alpha_composite(tile,dst_xy)

from PIL import ImageFont
def label(d,xy,text,fill='#D8CCAF'):
    d.text(xy,text,fill=fill,font=ImageFont.truetype(str(ROOT/'fonts/mplus-1m-regular.ttf'),15))

def boards(battle,mapimg):
    # 1) combate 1:1 sobre a captura existente (copia descartavel; goblin coberto por piso vizinho)
    b=Image.open(EVID/'12-combate-goblin.png').convert('RGBA')
    patch(b,(548,286,640,396),(624,286))
    b.alpha_composite(battle,(662-96,378-BATTLE_GROUND))
    b.crop((0,0,816,444)).save(DOC/'prancha-combate-1x1.png')  # sem a janela de mensagem do encontro original
    # 2) mapa 1:1 sobre a captura existente (goblins cobertos; amostra a dois tiles do jogador)
    m=Image.open(EVID/'11-encontro-goblin.png').convert('RGBA')
    for y in (88,232): patch(m,(470,y,540,y+54),(374,y))
    m.alpha_composite(mapimg,(504-32,327-MAP_GROUND))
    m.save(DOC/'prancha-mapa-1x1.png')
    # 3) poses: 1:1 e 3x (vizinho mais próximo), com jogador e Warrior existentes como escala
    war=Image.open(ROOT/'img/enemies/Arena_Combat_warrior_v01.png').crop((0,0,192,160))
    ply=Image.open(ROOT/'img/sv_actors/Arena_Combat_nord_male_r03.png').crop((0,0,96,98))
    warw=Image.open(ROOT/'img/characters/$Arena_warrior_walk_v01.png').crop((64,0,128,80))
    plw=Image.open(ROOT/'img/characters/$Arena_nord_male_walk_r02.png').crop((64,0,128,64))
    W,H=1180,700; s=Image.new('RGBA',(W,H),'#2b3036'); d=ImageDraw.Draw(s)
    label(d,(16,10),'Spellsword (família CHN) - amostra candidata v01 - aguardando avaliação visual')
    label(d,(16,34),'Combate lateral, espera, voltado à esquerda · célula 192x160, apoio y=152',fill='#A58A55')
    base=58; floor=base+152
    s.alpha_composite(ply,(16,floor-98)); s.alpha_composite(battle,(100,base)); s.alpha_composite(war,(250,base))
    d.line([(16,floor),(410,floor)],fill='#777568')
    label(d,(16,floor+6),'1:1  jogador (Nord r03) | Spellsword | Warrior v01',fill='#8B8D86')
    big=battle.crop((40,58,120,156)).resize((240,294),Image.NEAREST); s.alpha_composite(big,(430,40))
    label(d,(430,338),'3x',fill='#8B8D86')
    label(d,(16,380),'Mapa ortogonal, parado, voltado ao sul · célula 64x80, apoio y=76',fill='#A58A55')
    mb=400; mf=mb+76
    s.alpha_composite(plw,(16,mf-62)); s.alpha_composite(mapimg,(90,mb)); s.alpha_composite(warw,(160,mb+1))
    d.line([(16,mf),(240,mf)],fill='#777568')
    label(d,(16,mf+8),'1:1  jogador | Spellsword | Warrior v01',fill='#8B8D86')
    s.alpha_composite(mapimg.resize((192,240),Image.NEAREST),(430,400)); label(d,(430,644),'3x',fill='#8B8D86')
    tile=Image.open(EVID/'11-encontro-goblin.png').convert('RGBA').crop((480,240,624,336))
    t=tile.copy(); t.alpha_composite(mapimg,(40,96-MAP_GROUND-6)); s.alpha_composite(t.resize((288,192),Image.NEAREST),(700,420))
    label(d,(700,618),'2x sobre o piso existente (tiles de 48)',fill='#8B8D86')
    bgc=Image.open(EVID/'12-combate-goblin.png').convert('RGBA').crop((380,250,580,400))
    bgc.alpha_composite(battle,(110-96,128-BATTLE_GROUND)); s.alpha_composite(bgc.resize((400,300),Image.NEAREST),(720,40))
    label(d,(720,344),'2x sobre o fundo de combate existente',fill='#8B8D86')
    s.save(DOC/'prancha-poses.png')

def main():
    CAND.mkdir(parents=True,exist_ok=True); DOC.mkdir(parents=True,exist_ok=True)
    cb=draw_battle(); battle,bmaster=cb.image()
    cm=draw_map(); mapimg,mmaster=cm.image()
    battle.save(CAND/'Arena_Combat_spellsword_idle_v01.png'); bmaster.save(CAND/'battle-master-8x.png')
    mapimg.save(CAND/'$Arena_spellsword_south_v01.png'); mmaster.save(CAND/'map-master-12x.png')
    boards(battle,mapimg)
    rec={'battle':{'file':'art/candidates/spellsword-v01/Arena_Combat_spellsword_idle_v01.png','size':list(battle.size),'ground':BATTLE_GROUND,'alphaBox':list(battle.getchannel('A').getbbox()),'master':'art/candidates/spellsword-v01/battle-master-8x.png','supersample':8},
         'map':{'file':'art/candidates/spellsword-v01/$Arena_spellsword_south_v01.png','size':list(mapimg.size),'ground':MAP_GROUND,'alphaBox':list(mapimg.getchannel('A').getbbox()),'master':'art/candidates/spellsword-v01/map-master-12x.png','supersample':12}}
    for k in rec:
        for f in ('file','master'): rec[k][f+'Sha256']=sha(ROOT/rec[k][f])
    for b in ('prancha-combate-1x1.png','prancha-mapa-1x1.png','prancha-poses.png'): rec[b]=sha(DOC/b)
    (DOC/'exports.json').write_text(json.dumps(rec,indent=2,ensure_ascii=False)+'\n',encoding='utf8'); print(json.dumps(rec,indent=1))

if __name__=='__main__': main()
