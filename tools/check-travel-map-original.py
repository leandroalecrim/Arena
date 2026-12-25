"""Conferência focal, somente leitura, dos mapas e da viagem do Arena original.

Uso: python -I tools/check-travel-map-original.py <ARENA> <exe-unpacked.bin> <index.json do GLOBAL.BSA> <pasta em tmp/> [tmp/world-map]
Confere hashes, textos e trechos do executável já descompactado e decodifica só os recursos citados no estudo.
Com o quinto argumento, compara Tamriel e Hammerfell com as extrações anteriores. Não executa nem altera o original.
"""
import hashlib, json, struct, sys
from pathlib import Path
from PIL import Image

def t8(b,n):
  # LZHUF (Okumura/Yoshizaki)
  N,F,TH=4096,60,2;NC=256-TH+F;T=NC*2-1;R=T-1;MF=0x8000
  freq=[0]*(T+1);prnt=[0]*(T+NC);son=[0]*T
  for i in range(NC):freq[i]=1;son[i]=i+T;prnt[i+T]=i
  i=0;j=NC
  while j<=R:
    freq[j]=freq[i]+freq[i+1];son[j]=i;prnt[i]=prnt[i+1]=j;i+=2;j+=1
  freq[T]=0xffff;prnt[R]=0
  bits=[(c>>k)&1 for c in b for k in range(7,-1,-1)]+[0]*64;bp=0
  dl=[(1,3),(3,4),(8,5),(12,6),(24,7),(16,8)];codes={};val=0;code=0;prev=3
  for cnt,ln in dl:
    code<<=ln-prev;prev=ln
    for _ in range(cnt):codes[(ln,code)]=val;val+=1;code+=1
  def upd(c):
    c=prnt[c+T]
    while True:
      freq[c]+=1;k=freq[c];l=c+1
      if k>freq[l]:
        while k>freq[l+1]:l+=1
        freq[c]=freq[l];freq[l]=k
        i=son[c];prnt[i]=l
        if i<T:prnt[i+1]=l
        j=son[l];son[l]=i;prnt[j]=c
        if j<T:prnt[j+1]=c
        son[c]=j;c=l
      c=prnt[c]
      if c==0:break
  o=bytearray();h=bytearray(b' '*N);r=N-F
  while len(o)<n:
    c=son[R]
    while c<T:c=son[c+bits[bp]];bp+=1
    c-=T;upd(c)
    if c<256:o.append(c);h[r]=c;r=r+1&N-1
    else:
      ln=code=0
      while (ln,code) not in codes:code=code<<1|bits[bp];bp+=1;ln+=1
      lo=0
      for _ in range(6):lo=lo<<1|bits[bp];bp+=1
      q=r-(codes[(ln,code)]<<6|lo)-1
      for _ in range(c-255+TH):
        v=h[q&N-1];q+=1;o.append(v);h[r]=v;r=r+1&N-1
  return bytes(o[:n])

FILES = {
    'ACD.EXE': '40dfed48a66154feeda2dc33b9549570b4392874750101f264e7de25ece98a7d',
    'GLOBAL.BSA': '345385c1565d9ca73e2d59d71a422498135485e2d01d4df66355ed804209042d',
    'PAL.COL': 'e2ac903f3580024ed5a50b03066786a52d48558f2a326d898693803c9044641a',
    'CITYDATA.65': None, 'MAPBTNS.MNU': None, 'TAMRIEL.MNU': None,
}
UNPACKED = '8999c88aef7a55c7d45b0da7383457b2d81e1824509036a8f9032be80ae981ca'
CODE = {  # endereço no executável descompactado: (bytes, leitura)
    0x2559F: ('b83200', 'tecla M'),
    0x255B3: ('a0dfac0a06ebac7404', 'Shift junto com M separa mapa de viagem e mapa local'),
    0x257A0: ('f6062479ff7504', 'botão usado no ícone separa os mesmos dois mapas'),
    0x257AF: ('f70698c304007526', 'viagem só com o sinal de área externa, salvo uma exceção'),
    0x2580F: ('f706fb0fffff', 'bloqueio por inimigos próximos'),
    0x271EA: ('803ee14708', 'Imperial Province tem um único local'),
    0x272DF: ('f6441802', 'dungeon só é desenhada com o sinal de revelada'),
    0x27595: ('e85205', 'a cada quadro, procura o local mais próximo do cursor'),
    0x27643: ('f606f9afff', 'clique seleciona o local apontado'),
    0x27384: ('803e470a03', 'compara com o local atual'),
    0x2766B: ('f606c4a803', 'destino escolhido pisca'),
    0x2773D: ('f606286cff', 'cavalo exige destino escolhido'),
    0x27762: ('f706b1050100', 'aviso de risco conforme o estado do personagem'),
    0x271A6: ('f706a212ffff', 'sem viagem, sair da província redesenha Tamriel'),
}
TEXT = {
    0x37784: 'You can not travel until you have chosen', 0x376F3: 'Based on the current weather',
    0x37712: 'it will take %d days', 0x37738: 'The total distance is %d km.', 0x37756: 'You should arrive by',
    0x3776C: 'You are already in %s.', 0x37687: ' It took %d days', 0x4170D: 'You cannot travel from here.',
    0x4172A: 'You cannot travel when monsters', 0x41756: 'You cannot travel from a boat',
    0x424D1: 'Enter the name of the city', 0x4251D: 'Considering your condition',
}
IMAGES = ['AUTOMAP.IMG', 'TAMRIEL.IMG', 'HAMERFEL.IMG', 'MAPBLINK.CIF', 'MAPOUT.CIF', 'OUTPROV.CIF', 'STAFDUNG.CIF']

def sha(b): return hashlib.sha256(b).hexdigest()

def main(arena, exe, index, out, previous=None):
    arena, out = Path(arena), Path(out)
    assert 'tmp' in out.resolve().parts, 'a saída precisa ficar em tmp/'
    hashes = {n: sha((arena / n).read_bytes()) for n in FILES}
    for n, h in FILES.items(): assert h in (None, hashes[n]), n
    x = Path(exe).read_bytes(); assert sha(x) == UNPACKED, 'executável descompactado'
    for a, (h, _) in CODE.items():
        b = bytes.fromhex(h); assert x[a:a + len(b)] == b, (hex(a), x[a:a + len(b)].hex())
    for a, t in TEXT.items(): assert x[a:a + len(t)] == t.encode(), hex(a)
    areas = []
    for base, count in ((0x394F0, 10), (0x398C4, 4)):  # 98 bytes por área: x, y, largura, altura, nome, tecla em +0x59
        for i in range(count):
            r = x[base + i * 98:base + i * 98 + 98]
            areas.append({'endereco': hex(base + i * 98), 'area': struct.unpack_from('<4H', r),
                          'nome': r[8:40].split(b'\0')[0].decode(), 'tecla': hex(r[0x59])})
    city = (arena / 'CITYDATA.65').read_bytes(); nomes = {}
    for p in range(9):  # 28 bytes de cabeçalho e 48 locais de 25 bytes
        o = p * 1228; loc = [city[o + 28 + i * 25:o + 53 + i * 25] for i in range(48)]
        nomes[city[o:o + 20].split(b'\0')[0].decode()] = {'com_nome': sum(r[0] != 0 for r in loc), 'reveladas': sum(r[24] & 2 != 0 for r in loc)}
    bsa = (arena / 'GLOBAL.BSA').read_bytes(); pal = (arena / 'PAL.COL').read_bytes()[8:]
    ix = {e['name']: e for e in json.loads(Path(index).read_text())}
    out.mkdir(parents=True, exist_ok=True); rec = []
    for n in IMAGES:
        e = ix[n]; b = bsa[e['offset']:e['offset'] + e['size']]
        _, _, w, h, f, l = struct.unpack_from('<6H', b); d = b[12:12 + l]
        p = bytes(min(255, v * 4) for v in b[12 + l:12 + l + 768]) if f & 0x100 else pal
        q = d if f & 255 == 0 else t8(d[2:], w * h)
        igual = None
        if previous and (Path(previous) / (n[:-4] + '.pixels')).exists():
            igual = (Path(previous) / (n[:-4] + '.pixels')).read_bytes() == q; assert igual, n
        im = Image.frombytes('P', (w, h), q[:w * h]); im.putpalette(p); im.convert('RGB').save(out / (n + '.png'))
        rec.append({'nome': n, 'offset': e['offset'], 'bytes': len(b), 'sha256': sha(b), 'primeiro_quadro': [w, h], 'igual_a_extracao_anterior': igual})
    print(json.dumps({'arquivos': hashes, 'executavel_descompactado': UNPACKED,
        'codigo': [{'endereco': hex(a), 'bytes': h, 'leitura': t} for a, (h, t) in CODE.items()],
        'textos': {hex(a): t.strip() for a, t in TEXT.items()}, 'areas_de_clique': areas,
        'locais_por_provincia': nomes, 'recursos_GLOBAL.BSA': rec}, ensure_ascii=False, indent=1))

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); main(*sys.argv[1:])
