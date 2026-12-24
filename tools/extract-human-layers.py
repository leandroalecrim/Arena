"""Extrai, para consulta local, as camadas humanas SWORD, AXE, MACE e SHIELD do original.

Lê GLOBAL.BSA e PAL.COL da instalação, sem gravar nela, e salva cada quadro como PNG
em tmp/humanos-camadas/ (ignorado pelo Git, não distribuível). Cobre só os prefixos 01 e
11. Não combina camadas com corpos, não espelha, não redimensiona e não reordena.

Reaproveita a leitura do índice e as proteções de tools/extract-spellsword-chn.py e, por
ela, o decodificador de tools/check-mage-hammerfell39-sources.py.

Uso: python tools/extract-human-layers.py [--out PASTA] [--write]
  ARENA_ORIGINAL  pasta ARENA da instalação
  --out           pasta de saída; dentro do repositório, só em tmp/
  --write         regrava doc/evidencias/humanos-camadas-extracao.json

Sem --write, qualquer diferença em relação ao manifesto interrompe a execução antes de
gravar os quadros.
"""
from pathlib import Path
import argparse, importlib.util, json, struct, sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / 'doc/evidencias/humanos-camadas-extracao.json'
LAYERS = ('SWORD', 'AXE', 'MACE', 'SHIELD')
PREFIXES = {'01': 'masculino', '11': 'feminino'}

sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('chn', ROOT / 'tools/extract-spellsword-chn.py')
chn = importlib.util.module_from_spec(spec); spec.loader.exec_module(chn)
reader = chn.reader


def describe(name, at, data, palette):
    """Registro do manifesto e quadros decodificados de um CFA."""
    x, y, bpp, n, head = struct.unpack_from('<2H2BH', data, 6)
    frames, info = reader.decode(data, palette)
    assert len(frames) == n and chn.stream_ends(data), name + ': dados além dos quadros declarados'
    boxes = [im.getchannel('A').getbbox() for im in frames]
    return {
        'file': name, 'layer': name[2:-4], 'gender': PREFIXES[name[:2]], 'direction': int(name[1]),
        'view': chn.VIEWS[int(name[1])], 'offset': hex(at), 'bytes': info['bytes'], 'sha256': info['sha256'],
        'size': info['size'], 'origin': [x, y], 'bitsPerPixel': bpp,
        'paletteLookup': {'offset': 76, 'entries': head - 76, 'sha256': reader.sha(data[76:head])},
        'frames': [{'index': i, 'opaqueBox': list(box) if box else None, 'rgbaSha256': reader.sha(im.tobytes())}
                   for i, (im, box) in enumerate(zip(frames, boxes))]}, frames


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--out', default=str(ROOT / 'tmp/humanos-camadas')); ap.add_argument('--write', action='store_true')
    a = ap.parse_args(); out = Path(a.out).resolve(); arena = reader.ARENA.resolve()
    if out.is_relative_to(arena):
        sys.exit('A instalação original é somente leitura.')
    if out.is_relative_to(ROOT) and not out.is_relative_to(ROOT / 'tmp'):
        sys.exit('Dentro do repositório, a saída precisa ficar em tmp/.')

    bsa = (arena / 'GLOBAL.BSA').read_bytes(); col = (arena / 'PAL.COL').read_bytes(); index = chn.entries(bsa)
    wanted = {p + k + '.CFA' for p in PREFIXES for k in LAYERS}
    found = [e for e in index if e[0].upper() in wanted]; names = [e[0] for e in found]
    assert names and len(names) == len(set(names)), 'camadas ausentes ou com nome repetido no GLOBAL.BSA'
    others = sorted(k for k, _, _ in index if k not in names and any(t in k.upper() for t in LAYERS))
    loose = sorted(p.name for p in arena.iterdir() if p.name.upper() in wanted)
    assert not loose, f'camadas soltas na instalação, não tratadas: {loose}'

    resources, images = [], {}
    for name, at, size in found:
        record, images[name] = describe(name, at, bsa[at:at + size], col[8:776]); resources.append(record)

    total = sum(len(r['frames']) for r in resources)
    manifest = {
        'scope': 'Somente SWORD, AXE, MACE e SHIELD do GLOBAL.BSA, prefixos 01 e 11. Consulta local; os pixels não são versionados.',
        'reading': 'Registra a existência dos recursos, não o uso em jogo. SWORD é a camada genérica das lâminas. A existência de '
                   'SHIELD não comprova que seja desenhado. A função e a sincronização de cada quadro não estão nos arquivos.',
        'version': {'text': 'ARENA CD-ROM V1.07', 'source': 'Texto do ACD.EXE da mesma instalação, conferido fora desta ferramenta',
                    'ACD.EXE sha256': '40dfed48a66154feeda2dc33b9549570b4392874750101f264e7de25ece98a7d'},
        'method': 'Leitura do índice e dos CFA (RLE e índices compactados, bit mais alto primeiro). Cada pixel passa pela '
                  'tabela do próprio CFA e por PAL.COL. O índice 0 vira transparente. Sem espelhar, redimensionar, reordenar ou '
                  'combinar. "origin" é o par X, Y do cabeçalho; não é aplicado ao PNG.',
        'files': {'GLOBAL.BSA': {'bytes': len(bsa), 'sha256': reader.sha(bsa), 'entries': len(index)},
                  'PAL.COL': {'bytes': len(col), 'sha256': reader.sha(col), 'colorsOffset': 8, 'colors': 256}},
        'tool': 'tools/extract-human-layers.py',
        'dependencies': ['tools/extract-spellsword-chn.py', 'tools/check-mage-hammerfell39-sources.py', 'Pillow'],
        'command': 'python tools/extract-human-layers.py', 'output': 'tmp/humanos-camadas/<arquivo>-<quadro>.png',
        'rgbaSha256': 'SHA-256 dos bytes RGBA do quadro, linha a linha; não depende da compressão do PNG',
        'totals': {'files': len(resources), 'frames': total,
                   'byLayer': {k: {'files': sum(r['layer'] == k for r in resources),
                                   'frames': sum(len(r['frames']) for r in resources if r['layer'] == k)} for k in LAYERS}},
        'missing': sorted(wanted - {k.upper() for k in names}),
        'otherNames': {'names': others, 'note': 'Contêm o nome de uma camada, mas estão fora do escopo; não foram extraídos'},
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
    print(f'OK: {len(resources)} camadas e {total} quadros -> {out}')


if __name__ == '__main__':
    main()
