"""Conferência focal, somente leitura, da compra e venda no Arena original.

Uso: python -I tools/check-shop-original.py <ARENA> <exe-unpacked.bin> <index.json do GLOBAL.BSA> <pasta em tmp/>
Confere hashes, trechos do executável já descompactado e falas, e decodifica só os botões da negociação.
Não executa nem altera o original.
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
    'EQUIP.DAT': '26ab5ca3323be763f76713476818229d4106ae4da6b33ce166edeb21dc17bb99',
    'SELLING.DAT': 'ddacea79a86c48e43b8ff158859ffb7322767e7698fc693a112f651dd5eed2f3',
}
UNPACKED = '8999c88aef7a55c7d45b0da7383457b2d81e1824509036a8f9032be80ae981ca'
CODE = {  # endereço no executável descompactado: leitura
    0x20E25: 'menu da loja, com as letras B, S, R, T, E',
    0x20E33: 'cancelar ou escolher Exit deixa a loja; as outras opções voltam ao menu',
    0x210E1: 'compra: confere antes se há espaço na mochila',
    0x21101: 'compra: escolha entre Weapon e Armor',
    0x20AF6: 'linha da lista de armas: nome, mãos ocupadas, peso e preço',
    0x20BC1: 'linha da lista de armaduras: nome, parte do corpo, peso e preço',
    0x21243: 'compra: abre a negociação com o preço do item',
    0x21251: 'compra: só depois do acordo compara com o ouro',
    0x21260: 'compra: depois do ouro, confere o peso',
    0x21267: 'compra: só então desconta o ouro',
    0x20F39: 'venda: recusa item especial',
    0x20F48: 'venda: recusa item sem condição, salvo poção',
    0x20F51: 'venda: item equipado pede confirmação',
    0x20F6A: 'venda: poção e acessório mágico partem de um quarto do valor',
    0x20F89: 'venda: os demais usam valor vezes condição atual sobre máxima',
    0x20FC4: 'venda: soma o ouro',
    0x20FE0: 'venda: item comum entra no estoque da loja com preço recalculado, não o valor acordado',
    0x21529: 'lista de venda recebe só o nome do item',
    0x213FD: 'estoque com menos de 1.440 minutos é reaproveitado',
    0x19A1B: 'fala da oferta e botões: aceitar, contrapropor, recusar',
    0x19A37: 'contraproposta: pede o valor',
    0x19BC6: 'cada rodada reduz as tentativas restantes',
    0x163AB: 'feriado: preço vezes fração em quartos, mínimo 1',
    0x19F34: 'acordo pede confirmação final com Yes/No/Cancel',
    0x17951: 'botões da negociação: laço de clique',
    0x1797A: 'faixa clicável dos três botões',
}
TEXT = {
    0x444D5: '\t`BUY  OPTIONS', 0x44546: '\t`Your %s is equipped.\r\t`Do you still want to sell it?', 0x41FCA: 'Enter counter offer :',
    0x3D38C: "You don't have enough money.", 0x3D3DE: 'Your inventory is full.', 0x3D3C5: 'Your inventory is empty.',
    0x3D40D: 'Sorry pal! I am not interested in that...', 0x40533: 'This item will encumber you.', 0x440BD: '\t031%s\n\t201%u\n\t228%s\n\t235%lu gp',
}
BLOCOS = ['oferta inicial', 'acordo', 'proposta absurda', 'encerramento sem acordo', 'nova oferta']

def sha(b): return hashlib.sha256(b).hexdigest()

def main(arena, exe, index, out):
    arena, out = Path(arena), Path(out)
    assert 'tmp' in out.resolve().parts, 'a saída precisa ficar em tmp/'
    for n, h in FILES.items(): assert sha((arena / n).read_bytes()) == h, n
    x = Path(exe).read_bytes(); assert sha(x) == UNPACKED, 'executável descompactado'
    for a, t in TEXT.items(): assert x[a:a + len(t)] == t.encode(), (hex(a), x[a:a + len(t)])
    menu = [int.from_bytes(x[0x4448B + 2 * i:0x4448D + 2 * i], 'little') + 0x3BA00 for i in range(5)]
    limpa = lambda a: ''.join(chr(c) for c in x[a:x.index(b'\r', a)] if 32 <= c < 127)
    opcoes = [limpa(a) for a in menu]; assert opcoes == ['Buy', 'Sell', 'Repair', 'Steal', 'Exit'], opcoes
    feriados = [list(x[0x3ED53 + 6 * i:0x3ED59 + 6 * i]) for i in range(15)]
    assert feriados[7][:4] == [6, 1, 2, 2] and feriados[13][:4] == [6, 1, 2, 4], feriados
    falas = {}
    for n in ('EQUIP.DAT', 'SELLING.DAT'):
        t = (arena / n).read_bytes().split(b'\0'); assert len(t) == 76 and not t[75].strip(b'\r\n\x1a'), n
        falas[n] = {b: 15 for b in BLOCOS}
    ix = {e['name']: e for e in json.loads(Path(index).read_text())}; bsa = (arena / 'GLOBAL.BSA').read_bytes()
    pal = (arena / 'PAL.COL').read_bytes()[8:]; out.mkdir(parents=True, exist_ok=True); rec = []
    for n in ('NEGOTBUT.IMG', 'YESNO.IMG'):
        e = ix[n]; b = bsa[e['offset']:e['offset'] + e['size']]; _, _, w, h, f, l = struct.unpack_from('<6H', b)
        assert f & 255 == 8, (n, f)
        im = Image.frombytes('P', (w, h), t8(b[14:12 + l], w * h)); im.putpalette(pal); im.convert('RGB').save(out / (n + '.png'))
        rec.append({'nome': n, 'offset': e['offset'], 'bytes': len(b), 'sha256': sha(b), 'dimensoes': [w, h]})
    print(json.dumps({'arquivos': FILES, 'executavel_descompactado': UNPACKED,
        'codigo': [{'endereco': hex(a), 'bytes': x[a:a + 8].hex(), 'leitura': t} for a, t in CODE.items()],
        'textos': {hex(a): t for a, t in TEXT.items()}, 'opcoes_da_loja': opcoes, 'falas_por_bloco': falas, 'feriados': [' '.join(map(str, f)) for f in feriados],
        'maos_por_arma': list(x[0x3BA00 + 0x229E:0x3BA00 + 0x22B0]), 'recursos_GLOBAL.BSA': rec}, ensure_ascii=False, indent=1))

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); main(*sys.argv[1:])
