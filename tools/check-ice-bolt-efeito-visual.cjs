'use strict';
// Conferência somente leitura: efeito visual de Ice Bolt lançado pelo Lobo da Neve. Não executa, altera nem extrai o original.
// Uso: node tools/check-ice-bolt-efeito-visual.cjs <exe-unpacked.bin> <GLOBAL.BSA> <SPELLSG.65>
const fs = require('fs'), path = require('path'), crypto = require('crypto'), assert = require('assert');
const [exePath, bsaPath, spellPath] = process.argv.slice(2);
assert(exePath && bsaPath && spellPath, 'informe exe-unpacked.bin, GLOBAL.BSA e SPELLSG.65');
const ref = JSON.parse(fs.readFileSync(path.join(__dirname, '../doc/evidencias/ice-bolt-efeito-visual/evidencias.json'), 'utf8'));
const exe = fs.readFileSync(exePath), bsa = fs.readFileSync(bsaPath), spells = fs.readFileSync(spellPath);
const sha = b => crypto.createHash('sha256').update(b).digest('hex');
assert.strictEqual(sha(exe), ref.files['ACD.EXE descompactado'], 'executável diferente do documentado');
assert.strictEqual(sha(bsa), ref.files['GLOBAL.BSA'], 'GLOBAL.BSA diferente do documentado');
assert.strictEqual(sha(spells), ref.files['SPELLSG.65'], 'SPELLSG.65 diferente do documentado');
for (const e of ref.executable)
    assert.strictEqual(exe.subarray(Number(e.at), Number(e.at) + e.hex.length / 2).toString('hex'), e.hex, 'trecho divergente em ' + e.at);

// Busca direta das chamadas no código (antes dos dados, em 0x3BA00). Não enxerga endereços calculados em tempo de execução.
const DS = 0x3BA00, hex = n => '0x' + n.toString(16).toUpperCase();
const near = t => { const r = []; for (let i = 0; i < DS - 3; i++) if (exe[i] === 0xE8 && i + 3 + exe.readInt16LE(i + 1) === t) r.push(hex(i)); return r; };
const far = t => { const r = []; for (let i = 0; i < DS - 5; i++) if (exe[i] === 0x9A && exe.readUInt16LE(i + 3) * 16 + exe.readUInt16LE(i + 1) === t) r.push(hex(i)); return r; };
const writes = []; for (let i = 0; i < DS; i++) if (exe.readUInt32BE(i) === 0xC606807F) writes.push(hex(i));
assert.deepStrictEqual([near(0x2A5CA), near(0x29FD2), far(0x29E35), far(0x2A718), writes], Object.values(ref.callers), 'chamadas divergentes');

const names = (at, count) => { const r = []; for (let i = 0; i < count; i++) { const end = exe.indexOf(0, at); r.push(exe.toString('latin1', at, end)); at = end + 1; } return r; };
const record = spells.subarray(12 * 85, 13 * 85), element = record.readUInt16LE(0x26);
assert.strictEqual(record.toString('latin1', 52).split('\0')[0], 'Ice Bolt');
const effects = names(DS + 0x3B08, 26);
const options = [0, 1].map(random => exe[DS + 0x7F21 + element * 4 + random * 2 + 1]); // mesma conta de 0x2A619
assert.strictEqual(options[0], options[1]);
assert.deepStrictEqual({ spellId: 12, target: record.readUInt16LE(0x24), element, projectile: effects[options[0] + 12],
    impact: effects[options[0]], playerCastAnimation: names(DS + 0x7D49, 5)[element] }, ref.result);

// Diretório no fim do GLOBAL.BSA: 18 bytes por arquivo (nome de 14 e tamanho de 4).
const count = bsa.readUInt16LE(0), dir = bsa.length - count * 18, files = {};
for (let i = 0, at = 2; i < count; i++) { const p = dir + i * 18, size = bsa.readUInt32LE(p + 14); files[bsa.toString('latin1', p, p + 14).split('\0')[0]] = [at, size]; at += size; }
for (const r of ref.resources) {
    const [at, size] = files[r.file], raw = bsa.subarray(at, at + size);
    assert.deepStrictEqual([at, size, raw[11], raw.readUInt16LE(0), raw.readUInt16LE(2), sha(raw)], [r.offset, r.size, r.frames, ...r.dimensions, r.sha256], r.file);
}
console.log('Ice Bolt, elemento ' + element + ': projétil ' + ref.result.projectile + ', impacto ' + ref.result.impact + ' (posição ' + (options[0] + 12) + ' e ' + options[0] + ')');
console.log('Animação carregada só no ramo do jogador: ' + ref.result.playerCastAnimation);
console.log(ref.executable.length + ' trechos, ' + ref.resources.length + ' recursos e ' + Object.keys(ref.callers).length + ' buscas conferidos, 0 divergentes');
