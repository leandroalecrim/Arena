"""Native1:1 contact sheet; approved sprite is never transformed."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
P=Path(__file__).resolve().parents[1]/'doc/evidencias/stonekeep-skel03-prototipo'
b=Image.new('RGB',(1152,682),'#202932');d=ImageDraw.Draw(b);f=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',16)
d.text((12,8),'SKEL03 / PROTÓTIPO RAM — recortes1:1;contrato em avaliação',font=f,fill='white')
for row,case in enumerate(['38-10','12-28','25-57']):
 for col,side in enumerate(['norte','sobre-oeste','sobre-leste','inimigo-tecnico']):
  x=col*288;y=40+row*214;d.text((x+4,y),'MIF '+case+' / '+side,font=f,fill='white')
  im=Image.open(P/('mif'+case+'-'+side+'.png'));assert im.size==(816,624)
  b.paste(im.crop((288,216,576,408)),(x,y+22))
b.save(P/'prancha-1x.png')
