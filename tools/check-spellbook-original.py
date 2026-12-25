"""Conferência focal, somente leitura, do grimório do Arena original.

Uso: python -I tools/check-spellbook-original.py <ARENA> <exe-unpacked.bin> <index.json do GLOBAL.BSA> <pasta em tmp/>
Confere hashes e trechos do executável já descompactado e decodifica só os recursos deste menu.
Não executa nem altera o original.
"""
import hashlib, json, struct, sys
from pathlib import Path
from PIL import Image

def t4(b,n):
  h=bytearray(b' '*4096);p=0;o=bytearray();i=0
  while len(o)<n and i<len(b):
    f=b[i];i+=1
    for k in range(8):
      if len(o)>=n or i>=len(b):break
      if f>>k&1:
        c=b[i];i+=1;o.append(c);h[p]=c;p=p+1&4095
      else:
        a,c=b[i],b[i+1];i+=2;q=((c&0xF0)<<4|a)+18
        for _ in range((c&15)+3):
          v=h[q&4095];q+=1;o.append(v);h[p]=v;p=p+1&4095
  return bytes(o[:n])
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
    'SPELLSG.65': '25f50131451eb406ef7222a1839da9e1ba3326db17370a1ea2cfabd7052db364',
}
UNPACKED = '8999c88aef7a55c7d45b0da7383457b2d81e1824509036a8f9032be80ae981ca'
CODE = {  # endereço no executável descompactado: (bytes, leitura)
    0x259A4: ('a0dfac0a06ebac', 'Shift esquerdo ou direito junto com C'),
    0x259AD: ('f6062579ff', 'botão direito'),
    0x259B4: ('a0ae5c3cff', 'lê a última posição; FF = nenhuma'),
    0x259C2: ('23c07811a2ae5c', 'lista cancelada sai; senão guarda a posição'),
    0x2A320: ('9a9c0b0000', 'ordena os nomes antes da lista pequena'),
    0x2A40F: ('f706be050002', 'bloqueio por silêncio'),
    0x2A45E: ('0fb60eaa0141f7f1', 'custo dividido por nível'),
    0x2A469: ('391e0a027226291e0a02891e840f', 'compara, desconta e guarda o custo'),
    0x285A4: ('a1840f3d0080740401060a02', 'cancelar alvo devolve o custo guardado'),
    0x2A533: ('c706840f0080', 'marca de uso por item em um dos caminhos'),
    0x29ED1: ('65807c2400', 'tipo de alvo zero dispensa escolha'),
    0x295DA: ('f606a90120', 'personagem não conjurador'),
    0x13CA5: ('f606a90120741380369a1201', 'botão da ficha alterna equipamento e magias'),
    0x13CC0: ('bed75a', 'aviso de não conjurador'),
}
TEXT = {0x38237: 'You are not a spellcaster!', 0x405AA: 'Delete spell', 0x43777: 'Silence spell prevents',
        0x4379D: 'Not enough spell points', 0x43935: 'Pick spell target', 0x4394A: 'Fire spell at target',
        0x43962: 'Release spell in your area'}
IMAGES = ['CHARSPEL.IMG', 'SPELLBK.IMG', 'EQUIPB.IMG', 'NOSPELL.IMG', 'EQUIP.IMG', 'PAGE2.IMG', 'P1.IMG']
RAW = {'P1.IMG': (320, 53), 'NOSPELL.IMG': (19, 13)}

def sha(b): return hashlib.sha256(b).hexdigest()

def main(arena, exe, index, out):
    arena, out = Path(arena), Path(out)
    assert 'tmp' in out.resolve().parts, 'a saída precisa ficar em tmp/'
    for n, h in FILES.items(): assert sha((arena / n).read_bytes()) == h, n
    x = Path(exe).read_bytes(); assert sha(x) == UNPACKED, 'executável descompactado'
    for a, (h, _) in CODE.items():
        b = bytes.fromhex(h); assert x[a:a + len(b)] == b, hex(a)
    for a, t in TEXT.items(): assert x[a:a + len(t)] == t.encode(), hex(a)
    assert x[0x416AE] == 0xFF and x[0x43A36] == 9
    sp = (arena / 'SPELLSG.65').read_bytes(); alvos = {}
    for i in range(128):
        r = sp[i * 85:i * 85 + 85]
        if r[0x34]: alvos[str(r[0x24])] = alvos.get(str(r[0x24]), 0) + 1
    bsa = (arena / 'GLOBAL.BSA').read_bytes(); pal = (arena / 'PAL.COL').read_bytes()[8:]
    ix = {e['name']: e for e in json.loads(Path(index).read_text())}
    out.mkdir(parents=True, exist_ok=True); rec = []
    for n in IMAGES:
        solto = (arena / n).exists(); e = ix.get(n)
        b = (arena / n).read_bytes() if solto else bsa[e['offset']:e['offset'] + e['size']]
        p = pal
        if n in RAW: (w, h), k, d = RAW[n], 0, b
        else:
            _, _, w, h, f, l = struct.unpack_from('<6H', b); k = f & 255; d = b[12:12 + l]
            if f & 0x100: p = bytes(min(255, v * 4) for v in b[12 + l:12 + l + 768])
        q = d if k == 0 else t4(d, w * h) if k == 4 else t8(d[2:], w * h)
        im = Image.frombytes('P', (w, h), q[:w * h]); im.putpalette(p); im.convert('RGB').save(out / (n + '.png'))
        rec.append({'nome': n, 'origem': 'arquivo solto' if solto else 'GLOBAL.BSA', 'offset': None if solto else e['offset'],
                    'bytes': len(b), 'sha256': sha(b), 'dimensoes': [w, h]})
    print(json.dumps({'arquivos': FILES, 'executavel_descompactado': UNPACKED,
        'codigo': [{'endereco': hex(a), 'bytes': h, 'leitura': t} for a, (h, t) in CODE.items()],
        'textos': {hex(a): t for a, t in TEXT.items()}, 'recursos': rec, 'magias_padrao_por_alvo': alvos}, ensure_ascii=False, indent=1))

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); main(*sys.argv[1:])
