"""Conferência focal, somente leitura, do diário (logbook) do Arena original.

Uso: python -I tools/check-logbook-original.py <ARENA> <exe-unpacked.bin> <index.json do GLOBAL.BSA> <pasta em tmp/>
Confere hashes, trechos do executável já descompactado e textos de TEMPLATE.DAT, e decodifica só LOGBOOK.IMG.
Não executa nem altera o original.
"""
import hashlib, json, re, struct, sys
from pathlib import Path
from PIL import Image

FILES = {
    'ACD.EXE': '40dfed48a66154feeda2dc33b9549570b4392874750101f264e7de25ece98a7d',
    'GLOBAL.BSA': '345385c1565d9ca73e2d59d71a422498135485e2d01d4df66355ed804209042d',
    'TEMPLATE.DAT': None, 'LOG.00': None, 'LOG.65': None,
}
UNPACKED = '8999c88aef7a55c7d45b0da7383457b2d81e1824509036a8f9032be80ae981ca'
CODE = {  # endereço no executável descompactado: (bytes, leitura)
    0x255EC: ('b826000ee8', 'tecla L abre o diário'),
    0x27F20: ('23c0741d', 'arquivo vazio mostra aviso próprio'),
    0x27F85: ('803c2a7403', 'asterisco separa os registros'),
    0x28170: ('803c267412', 'linha iniciada por & é a data e recebe outra cor'),
    0x28135: ('64833e7ea80d', 'até 13 linhas por página'),
    0x281BE: ('bedf78b80e01bbaa00', 'More... quando há outra página'),
    0x2805D: ('f606b6acff', 'Esc fecha'),
    0x2806B: ('813e948fb400', 'faixa clicável de print e exit'),
    0x27E62: ('c60426', 'novo registro começa por & e pela data'),
    0x27E54: ('26c745ff202a', 'novo registro termina por asterisco'),
    0x27FF1: ('66817c1ad0070000', 'compara o tamanho do arquivo com 2.000 bytes'),
    0x27FBF: ('b02af2ae', 'procura o fim do registro mais antigo para removê-lo'),
    0x1AC1B: ('052700', 'missão aleatória: texto 39 + tipo'),
    0x1E8EF: ('c7067a13f601', 'artefato: texto 502'),
    0x1F02D: ('b80d02', 'principal: texto 525 + etapa do cajado'),
    0x1F0FF: ('b81702', 'principal, local intermediário: texto 535 + etapa do cajado'),
}
TEXT = {
    0x416A2: 'logbook.img', 0x432D6: 'log.', 0x432DF: 'More...', 0x432EF: 'Your logbook is empty.',
    0x38253: 'This item is needed to\rcomplete your quest...\rSee your logbook...', 0x38296: 'You currently have\r%d piece(s) of the\rStaff of Chaos.',
}
CALLS = [0x1AC47, 0x1E8E9, 0x1F04F, 0x1F11F]  # chamadas distantes à rotina que acrescenta registros
TEMPLATES = ['0039', '0040', '0041', '0042', '0043', '0044', '0045', '0502', '0503', '0525', '0535', '0537', '1277']

def sha(b): return hashlib.sha256(b).hexdigest()

def main(arena, exe, index, out):
    arena, out = Path(arena), Path(out)
    assert 'tmp' in out.resolve().parts, 'a saída precisa ficar em tmp/'
    hashes = {n: sha((arena / n).read_bytes()) for n in FILES}
    for n, h in FILES.items(): assert h in (None, hashes[n]), n
    x = Path(exe).read_bytes(); assert sha(x) == UNPACKED, 'executável descompactado'
    for a, (h, _) in CODE.items():
        b = bytes.fromhex(h); assert x[a:a + len(b)] == b, (hex(a), x[a:a + len(b)].hex())
    for a, t in TEXT.items(): assert x[a:a + len(t)] == t.encode(), (hex(a), x[a:a + len(t)])
    target = bytes.fromhex('9a0a00')  # call far segmento:000A; segmento relocado conforme a imagem
    calls = [m.start() for m in re.finditer(re.escape(target), x) if struct.unpack_from('<H', x, m.start() + 3)[0] == 0x27E3]
    assert calls == CALLS, [hex(c) for c in calls]
    raw = (arena / 'TEMPLATE.DAT').read_bytes(); rec = {}
    for m in re.finditer(rb'(?ms)^#(\d{4})[^\n]*\n(.*?)(?=^#|\Z)', raw):
        k = m[1].decode()
        if k in TEMPLATES: rec[k] = {'offset': m.start(), 'bytes': len(m[0]), 'sha256': sha(m[0]), 'tem_prazo': b'%da' in m[2]}
    assert sorted(rec) == TEMPLATES
    logs = {p.name: sha(p.read_bytes()) for p in sorted(arena.glob('LOG.0?'))}
    log = (arena / 'LOG.00').read_bytes()
    e = {i['name']: i for i in json.loads(Path(index).read_text())}['LOGBOOK.IMG']
    b = (arena / 'GLOBAL.BSA').read_bytes()[e['offset']:e['offset'] + e['size']]
    _, _, w, h, f, l = struct.unpack_from('<6H', b); d = b[12:12 + l]
    assert f & 0x100, 'paleta própria'
    assert f & 255 == 0, 'sem compressão'
    out.mkdir(parents=True, exist_ok=True)
    im = Image.frombytes('P', (w, h), d[:w * h]); im.putpalette(bytes(min(255, v * 4) for v in b[12 + l:12 + l + 768]))
    im.convert('RGB').save(out / 'LOGBOOK.IMG.png')
    print(json.dumps({'arquivos': hashes, 'executavel_descompactado': UNPACKED,
        'codigo': [{'endereco': hex(a), 'bytes': v, 'leitura': t} for a, (v, t) in CODE.items()],
        'textos': {hex(a): t.replace('\r', ' ') for a, t in TEXT.items()},
        'chamadas_que_registram': [hex(c) for c in calls], 'TEMPLATE.DAT': rec,
        'LOG_por_slot': {'arquivos': len(logs), 'identicos': len(set(logs.values())) == 1, 'bytes': len(log), 'registros': log.count(b'*')},
        'recurso_GLOBAL.BSA': {'nome': 'LOGBOOK.IMG', 'offset': e['offset'], 'bytes': len(b), 'sha256': sha(b), 'dimensoes': [w, h]}}, ensure_ascii=False, indent=1))

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); main(*sys.argv[1:])
