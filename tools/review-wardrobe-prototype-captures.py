"""Native 1:1 review boards; no asset transformation, missing views explicitly marked."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json
R=Path(__file__).resolve().parents[1];O=R/'doc/evidencias/stonekeep-wardrobe-prototipo'
v=json.loads((O/'resultado.json').read_text(encoding='utf8'));font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',14)
for name,sides in [('comparacao-norte-sul',['norte','sul']),('laterais-altura',['oeste','leste','norte2'])]:
 b=Image.new('RGB',(1440,54+len(sides)*340),'#202a33');d=ImageDraw.Draw(b)
 d.text((12,10),'WARDROBE / PROTÓTIPO RAM — recortes 1:1; imagem/proporções aprovadas; contrato físico em avaliação',font=font,fill='white')
 for row,side in enumerate(sides):
  for col,r in enumerate(v['results']):
   x=col*288;y=44+row*340;view=r['views'][side]
   d.text((x+5,y),r['label']+' / '+side,font=font,fill='#f0d9ae')
   if view['available']:
    text=f"Cobertura do jogador: {view['coverageRatio']*100:.1f}%"
    d.text((x+5,y+17),text,font=font,fill='#f0c78d')
    d.text((x+5,y+34),'Piso alcançável'if view['reachableFromArrival']else'Inspeção posicionada: sem contorno',font=font,fill='#c8d6df')
    im=Image.open(O/view['capture']);assert im.size==(816,624);b.paste(im.crop((264,144,552,432)),(x,y+52))
   else:
    d.text((x+12,y+80),'Parede/cenário existente.',font=font,fill='white');d.text((x+12,y+108),'Sem posição de inspeção válida.',font=font,fill='white');d.text((x+12,y+136),'Não se colocou jogador na parede.',font=font,fill='white')
 b.save(O/(name+'.png'))
print('Two native1:1 boards, unavailable sides explicitly marked; approved image unchanged.')
