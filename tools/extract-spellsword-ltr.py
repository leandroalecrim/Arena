"""Extrai, para consulta local, os quadros originais da família LTR (couro).

Lê GLOBAL.BSA e PAL.COL da instalação, sem gravar nela, e salva cada quadro como PNG
em tmp/spellsword-ltr/ (ignorado pelo Git, não distribuível). Não desenha, não espelha,
não redimensiona e não altera a ordem dos quadros.

Reaproveita a leitura do índice e as proteções de tools/extract-spellsword-chn.py e, por ela, o
decodificador de tools/check-mage-hammerfell39-sources.py.

Uso: python tools/extract-spellsword-ltr.py [--out PASTA] [--write]
  ARENA_ORIGINAL  pasta ARENA da instalação
  --out           pasta de saída; dentro do repositório, só em tmp/
  --write         regrava doc/evidencias/spellsword-ltr-extracao.json

Sem --write, qualquer diferença em relação ao manifesto interrompe a execução antes de
gravar os quadros.
"""
from pathlib import Path
import argparse, importlib.util, json, struct, sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / 'doc/evidencias/spellsword-ltr-extracao.json'

sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('chn', ROOT / 'tools/extract-spellsword-chn.py')
chn = importlib.util.module_from_spec(spec); spec.loader.exec_module(chn)
reader = chn.reader


def describe(name, at, data, palette):
    """Registro do manifesto e quadros decodificados de um CFA."""
    kind = name[5:8]
    assert name[0] in '01' and name[1] in '12345' and kind in chn.STATES and name[8:] == '.CFA', \
        name + ': recurso LTR fora do padrão conhecido'
    x, y, bpp, n, head = struct.unpack_from('<2H2BH', data, 6)
    frames, info = reader.decode(data, palette)
    assert len(frames) == n and chn.stream_ends(data), name + ': dados além dos quadros declarados'
    return {
        'file': name, 'gender': 'masculino' if name[0] == '0' else 'feminino', 'direction': int(name[1]),
        'view': chn.VIEWS[int(name[1])], 'state': chn.STATES[kind], 'offset': hex(at), 'bytes': info['bytes'],
        'sha256': info['sha256'], 'size': info['size'], 'origin': [x, y], 'bitsPerPixel': bpp,
        'paletteLookup': {'offset': 76, 'entries': head - 76, 'sha256': reader.sha(data[76:head])},
        'frames': [{'index': i, 'opaqueBox': list(im.getchannel('A').getbbox()), 'rgbaSha256': reader.sha(im.tobytes())}
                   for i, im in enumerate(frames)]}, frames


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--out', default=str(ROOT / 'tmp/spellsword-ltr')); ap.add_argument('--write', action='store_true')
    a = ap.parse_args(); out = Path(a.out).resolve(); arena = reader.ARENA.resolve()
    if out.is_relative_to(arena):
        sys.exit('A instalação original é somente leitura.')
    if out.is_relative_to(ROOT) and not out.is_relative_to(ROOT / 'tmp'):
        sys.exit('Dentro do repositório, a saída precisa ficar em tmp/.')

    bsa = (arena / 'GLOBAL.BSA').read_bytes(); col = (arena / 'PAL.COL').read_bytes(); index = chn.entries(bsa)
    family = [e for e in index if e[0][2:5].upper() == 'LTR']; names = [e[0] for e in family]
    others = sorted(k for k, _, _ in index if 'LTR' in k.upper() and k not in names)
    assert names and len(names) == len(set(names)), 'família LTR ausente ou com nome repetido no GLOBAL.BSA'
    loose = sorted(p.name for p in arena.iterdir() if 'LTR' in p.name.upper() and p.suffix.upper() == '.CFA')
    assert not loose, f'CFA LTR soltos na instalação, não tratados: {loose}'

    resources, images = [], {}
    for name, at, size in family:
        record, images[name] = describe(name, at, bsa[at:at + size], col[8:776]); resources.append(record)

    total = sum(len(r['frames']) for r in resources)
    manifest = {
        'scope': 'Somente a família LTR do GLOBAL.BSA, nos dois gêneros. Consulta local; os pixels não são versionados.',
        'version': {'text': 'ARENA CD-ROM V1.07', 'source': 'Texto do ACD.EXE da mesma instalação, conferido fora desta ferramenta',
                    'ACD.EXE sha256': '40dfed48a66154feeda2dc33b9549570b4392874750101f264e7de25ece98a7d'},
        'method': 'Leitura do índice e dos CFA (RLE e índices compactados, bit mais alto primeiro). Cada pixel passa pela '
                  'tabela do próprio CFA e por PAL.COL. O índice 0 vira transparente. Sem espelhar, redimensionar ou reordenar.',
        'files': {'GLOBAL.BSA': {'bytes': len(bsa), 'sha256': reader.sha(bsa), 'entries': len(index)},
                  'PAL.COL': {'bytes': len(col), 'sha256': reader.sha(col), 'colorsOffset': 8, 'colors': 256}},
        'tool': 'tools/extract-spellsword-ltr.py', 'indexReader': 'tools/extract-spellsword-chn.py',
        'decoder': 'tools/check-mage-hammerfell39-sources.py',
        'command': 'python tools/extract-spellsword-ltr.py', 'output': 'tmp/spellsword-ltr/<arquivo>-<quadro>.png',
        'rgbaSha256': 'SHA-256 dos bytes RGBA do quadro, linha a linha; não depende da compressão do PNG',
        'totals': {'files': len(resources), 'frames': total,
                   'byState': {s: {'files': sum(r['state'] == s for r in resources),
                                   'frames': sum(len(r['frames']) for r in resources if r['state'] == s)} for s in chn.STATES.values()}},
        'otherNamesWithLTR': {'names': others, 'note': 'Contêm as letras LTR, mas não seguem o padrão da família; não foram extraídos'},
        'resources': resources}
    if not a.write and (not MANIFEST.exists() or json.loads(MANIFEST.read_text(encoding='utf8')) != manifest):
        sys.exit('Manifesto ausente ou diferente do registrado; nenhum quadro foi gravado.')

    # Confere todos os destinos antes da primeira gravação, inclusive o manifesto.
    for name, frames in images.items():
        for i in range(len(frames)):
            chn.check_target(out / f'{name}-{i}.png')
    if a.write:
        chn.check_target(MANIFEST)
        MANIFEST.write_text(json.dumps(manifest, indent=1, ensure_ascii=False) + '\n', encoding='utf8', newline='\n')

    out.mkdir(parents=True, exist_ok=True)
    for name, frames in images.items():
        for i, im in enumerate(frames):
            im.save(out / f'{name}-{i}.png')
    print(f'OK: {len(resources)} arquivos LTR e {total} quadros -> {out}')


if __name__ == '__main__':
    main()
