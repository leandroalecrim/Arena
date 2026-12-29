"""V02 review boards, native1:1 screenshot crops and a labelled physical diagram.
Never edits the approved asset or creates a new furniture variant.
"""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json
R=Path(__file__).resolve().parents[1];O=R/'doc/evidencias/stonekeep-wardrobe-v02';v=json.loads((O/'resultado.json').read_text(encoding='utf8'))
f=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',14);title=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',17)
for name,rows in [('norte-antes-depois',[('norte','offCapture','Sem transparência'),('norte','onCapture','Com transparência')]),('altura-sul-laterais',[(s,'onCapture',s+' / efeito ON')for s in ['norte2','sul','oeste','leste']])]:
 b=Image.new('RGB',(1440,54+len(rows)*340),'#202a33');d=ImageDraw.Draw(b);d.text((12,10),'WARDROBE V02 / RAM — imagem intacta; colisão3×1 inalterada; recortes nativos1:1',font=title,fill='white')
 for row,(side,field,label)in enumerate(rows):
  for col,r in enumerate(v['results']):
   x=col*288;y=44+row*340;a=r['views'][side];d.text((x+5,y),r['label']+' / '+label,font=f,fill='#eddbb8')
   if a['available']:
    opacity=255 if field=='offCapture' else a['transparency']['opacity'];d.text((x+5,y+18),'Sprite opacity '+str(opacity)+' / Game_Event255',font=f,fill='#c8d6df')
    d.text((x+5,y+35),'Piso ligado à chegada'if a['reachableFromArrival']else'Inspeção posicionada: sem contorno',font=f,fill='#e1c496')
    im=Image.open(O/a[field]);assert im.size==(816,624);b.paste(im.crop((264,144,552,432)),(x,y+52))
   else:
    d.text((x+12,y+90),'Parede/cenário existente.',font=f,fill='white');d.text((x+12,y+118),'Sem posição de inspeção válida.',font=f,fill='white')
 b.save(O/(name+'.png'))
# Diagram marks declared physical cells. Pixel alpha is not used to build masks.
b=Image.new('RGB',(1120,650),'#202a33');d=ImageDraw.Draw(b);d.text((18,12),'ANÁLISE FÍSICA / não é nova arte ou alteração do mapa',font=title,fill='white')
a=Image.open(R/'art/candidates/stonekeep-wardrobe-v01/wardrobe-south.png').convert('RGBA');b.paste(a.resize((432,432),Image.Resampling.NEAREST),(20,70),a.resize((432,432),Image.Resampling.NEAREST))
for x in range(20,453,144):d.line((x,70,x,502),fill='#5b7d89')
for y in range(70,503,144):d.line((20,y,452,y),fill='#5b7d89')
d.rectangle((20,358,451,501),outline='#58d3d0',width=3);d.text((20,520),'Base declarada: três setores sob o móvel.',font=f,fill='white');d.text((20,544),'Apoios/plinto atravessam os três setores.',font=f,fill='white');d.text((20,568),'Não se deduz a máscara a partir do alfa.',font=f,fill='white')
m=json.loads((R/'data/Map015.json').read_text(encoding='utf8'));w=m['width'];h=m['height'];lost={(122,35),(123,35),(124,35)}
for i,label in enumerate(['Antes do móvel','3×1 anterior = V02']):
 x0=510+i*280;y0=90;d.text((x0,y0-28),label,font=title,fill='#eddbb8')
 for row,y in enumerate(range(34,39)):
  for col,x in enumerate(range(121,126)):
   reg=m['data'][(5*h+y)*w+x];color='#11171c'if reg!=4 else'#b4b6b0'
   if i and y==36 and 122<=x<=124:color='#b58446'
   elif i and (x,y)in lost:color='#9c79b8'
   d.rectangle((x0+col*48,y0+row*48,x0+col*48+46,y0+row*48+46),fill=color)
 d.text((x0,y0+254),'MIF(49,11) / Map015(123,36)',font=f,fill='white')
for n,t in enumerate(['Laranja: base física3×1, anterior e atual.','Roxo: piso isolado; continua piso, não parede.','1×1/2×1: rejeitadas, omitiriam parte do corpo/apoios.','3×2: sem evidência de profundidade; não testada.','Transparência não abre contorno nem altera a base.']):d.text((510,410+n*30),t,font=f,fill='white')
b.save(O/'base-justificativa.png');print('Two native comparison boards and one physical-analysis diagram; no asset changes.')
