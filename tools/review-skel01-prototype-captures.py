"""Arrange native screenshots at1:1; no sprite/active image edits."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
P=Path(__file__).resolve().parents[1]/'doc/evidencias/stonekeep-skel01-prototipo'
b=Image.new('RGB',(1152,900),'#202932');d=ImageDraw.Draw(b)
f=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',16)
d.text((12,8),'PROTÓTIPO RAM / SKEL01 — recortes nativos 1:1; contrato em avaliação',font=f,fill='white')
for row,case in enumerate(['39-18','6-22','12-6','21-30']):
 for col,side in enumerate(['norte','sobre-oeste','sobre-leste','inimigo-tecnico']):
  x=col*288;y=40+row*214
  d.text((x+5,y),'MIF '+case+' / '+side,font=f,fill='white')
  im=Image.open(P/('mif'+case+'-'+side+'.png'))
  b.paste(im.crop((288,216,576,408)),(x,y+22))
b.save(P/'prancha-1x.png')
