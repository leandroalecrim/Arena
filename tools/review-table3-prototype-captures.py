"""One 1:1 contact board from native captures; never changes the approved asset."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json
R=Path(__file__).resolve().parents[1];O=R/'doc/evidencias/stonekeep-table3-prototipo'
c=json.loads((R/'doc/prototipos/STONEKEEP_TABLE3_PROTO.json').read_text(encoding='utf8'))
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',13)
b=Image.new('RGB',(1200,610),'#202a33');d=ImageDraw.Draw(b)
d.text((12,10),'TABLE3 / PROTÓTIPO RAM — recortes nativos1:1; imagem aprovada, base3×1 em avaliação',font=font,fill='white')
for row,side in enumerate(['norte','sul']):
 for i,s in enumerate(c['cases']):
  p=O/('mif'+'-'.join(map(str,s['original']))+'-'+side+'.png');im=Image.open(p);assert im.size==(816,624)
  x=i*240;y=42+row*280
  d.text((x+4,y),side.upper()+' MIF'+str(tuple(s['original']))+' MV'+str(tuple(s['logical'])),font=font,fill='#f0d9ae')
  d.text((x+4,y+17),'IDs '+ '/'.join(map(str,s['eventIds']))+' (centro visível)',font=font,fill='#ced8df')
  b.paste(im.crop((288,192,528,432)),(x,y+36))
b.save(O/'comparacao-norte-sul.png');print('One native1:1 comparison board,5positions×2sides; no new art or resampling.')
