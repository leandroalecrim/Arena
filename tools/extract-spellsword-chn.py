"""Extrai, para consulta local, os quadros originais da família CHN (malha).

Lê GLOBAL.BSA e PAL.COL da instalação, sem gravar nela, e salva cada quadro como PNG
em tmp/spellsword-chn/ (ignorado pelo Git, não distribuível). Não desenha, não espelha,
não redimensiona e não altera a ordem dos quadros.

Reaproveita o decodificador de tools/check-mage-hammerfell39-sources.py.

Uso: python tools/extract-spellsword-chn.py [--out PASTA] [--write]
  ARENA_ORIGINAL  pasta ARENA da instalação
  --out           pasta de saída; dentro do repositório, só em tmp/
  --write         regrava doc/evidencias/spellsword-chn-extracao.json

Sem --write, qualquer diferença em relação ao manifesto interrompe a execução antes de
gravar os quadros.
"""
from pathlib import Path
import argparse, importlib.util, json, struct, sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / 'doc/evidencias/spellsword-chn-extracao.json'
READER = ROOT / 'tools/check-mage-hammerfell39-sources.py'
VIEWS = {1: 'frente', 2: 'diagonal frontal', 3: 'perfil', 4: 'diagonal traseira', 5: 'costas'}
STATES = {'WLK': 'caminhada', 'ATT': 'ataque', 'BOW': 'arco'}

sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('mage_sources', READER)
reader = importlib.util.module_from_spec(spec); spec.loader.exec_module(reader)


def entries(bsa):
    """Nome, posição e tamanho de cada recurso, na ordem do GLOBAL.BSA."""
    n = struct.unpack_from('<H', bsa)[0]; at = 2; found = []
    for i in range(n):
        q = len(bsa) - 18 * (n - i); size = struct.unpack_from('<I', bsa, q + 14)[0]
        found.append((bsa[q:q + 12].split(b'\0')[0].decode('latin1'), at, size)); at += size
    assert at == len(bsa) - 18 * n, 'índice do GLOBAL.BSA não fecha com o tamanho do arquivo'
    return found


def stream_ends(data):
    """Confirma que não sobram dados depois do último quadro declarado."""
    w, h, cw, x, y, bpp, n, head = struct.unpack_from('<5HBBH', data)
    try:
        reader.rle(data, head, cw * h * n + 1)
    except IndexError:
        return True
    return False


def check_target(path):
    """Do not follow existing output aliases or overwrite non-regular files."""
    if path.is_symlink() or (path.exists() and (not path.is_file() or path.stat().st_nlink > 1)):
        sys.exit(f'Saída recusada (link, hardlink ou arquivo não regular): {path}')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--out', default=str(ROOT / 'tmp/spellsword-chn')); ap.add_argument('--write', action='store_true')
    a = ap.parse_args(); out = Path(a.out).resolve(); arena = reader.ARENA.resolve()
    if out.is_relative_to(arena):
        sys.exit('A instalação original é somente leitura.')
    if out.is_relative_to(ROOT) and not out.is_relative_to(ROOT / 'tmp'):
        sys.exit('Dentro do repositório, a saída precisa ficar em tmp/.')

    bsa = (arena / 'GLOBAL.BSA').read_bytes(); col = (arena / 'PAL.COL').read_bytes(); index = entries(bsa)
    names = [k for k, _, _ in index if k[2:5].upper() == 'CHN']
    others = sorted(k for k, _, _ in index if 'CHN' in k.upper() and k not in names)
    assert len(names) == len(set(names)), 'nome CHN repetido no GLOBAL.BSA'
    loose = sorted(p.name for p in arena.iterdir() if 'CHN' in p.name.upper() and p.suffix.upper() == '.CFA')
    assert not loose, f'CFA CHN soltos na instalação, não tratados: {loose}'

    resources, images = [], {}
    for name, at, size in index:
        if name not in names:
            continue
        kind = name[5:8]
        assert name[0] in '01' and name[1] in '12345' and name[2:5] == 'CHN' and kind in STATES and name[8:] == '.CFA', \
            name + ': recurso CHN fora do padrão conhecido'
        data = bsa[at:at + size]; w, h, cw, x, y, bpp, n, head = struct.unpack_from('<5HBBH', data)
        frames, info = reader.decode(data, col[8:776])
        assert len(frames) == n and stream_ends(data), name + ': dados além dos quadros declarados'
        resources.append({
            'file': name, 'gender': 'masculino' if name[0] == '0' else 'feminino', 'direction': int(name[1]),
            'view': VIEWS[int(name[1])], 'state': STATES[kind], 'offset': hex(at), 'bytes': info['bytes'],
            'sha256': info['sha256'], 'size': info['size'], 'origin': [x, y], 'bitsPerPixel': bpp,
            'paletteLookup': {'offset': 76, 'entries': head - 76, 'sha256': reader.sha(data[76:head])},
            'frames': [{'index': i, 'opaqueBox': list(im.getchannel('A').getbbox()), 'rgbaSha256': reader.sha(im.tobytes())}
                       for i, im in enumerate(frames)]})
        images[name] = frames

    total = sum(len(r['frames']) for r in resources)
    record = {
        'scope': 'Somente a família CHN do GLOBAL.BSA, nos dois gêneros. Consulta local; os pixels não são versionados.',
        'version': {'text': 'ARENA CD-ROM V1.07', 'source': 'Texto do ACD.EXE da mesma instalação, conferido fora desta ferramenta',
                    'ACD.EXE sha256': '40dfed48a66154feeda2dc33b9549570b4392874750101f264e7de25ece98a7d'},
        'method': 'Leitura do índice e dos CFA (RLE e índices compactados, bit mais alto primeiro). Cada pixel passa pela '
                  'tabela do próprio CFA e por PAL.COL. O índice 0 vira transparente. Sem espelhar, redimensionar ou reordenar.',
        'files': {'GLOBAL.BSA': {'bytes': len(bsa), 'sha256': reader.sha(bsa), 'entries': len(index)},
                  'PAL.COL': {'bytes': len(col), 'sha256': reader.sha(col), 'colorsOffset': 8, 'colors': 256}},
        'tool': 'tools/extract-spellsword-chn.py', 'decoder': 'tools/check-mage-hammerfell39-sources.py',
        'command': 'python tools/extract-spellsword-chn.py', 'output': 'tmp/spellsword-chn/<arquivo>-<quadro>.png',
        'rgbaSha256': 'SHA-256 dos bytes RGBA do quadro, linha a linha; não depende da compressão do PNG',
        'totals': {'files': len(resources), 'frames': total,
                   'byState': {s: {'files': sum(r['state'] == s for r in resources),
                                   'frames': sum(len(r['frames']) for r in resources if r['state'] == s)} for s in STATES.values()}},
        'otherNamesWithCHN': {'names': others, 'note': 'Contêm as letras CHN, mas não seguem o padrão da família; não foram extraídos'},
        'resources': resources}
    if not a.write and json.loads(MANIFEST.read_text(encoding='utf8')) != record:
        sys.exit('Diferente do manifesto registrado; nenhum quadro foi gravado.')

    # Validate ALL targets before the first write, including the opt-in manifest.
    # Checking only the directory would still let im.save() follow a linked PNG.
    for name, frames in images.items():
        for i in range(len(frames)):
            check_target(out / f'{name}-{i}.png')
    if a.write:
        check_target(MANIFEST)
        MANIFEST.write_text(json.dumps(record, indent=1, ensure_ascii=False) + '\n', encoding='utf8', newline='\n')

    out.mkdir(parents=True, exist_ok=True)
    for name, frames in images.items():
        for i, im in enumerate(frames):
            im.save(out / f'{name}-{i}.png')
    print(f'OK: {len(resources)} arquivos CHN e {total} quadros -> {out}')


if __name__ == '__main__':
    main()
