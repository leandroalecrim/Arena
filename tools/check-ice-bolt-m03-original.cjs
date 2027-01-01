'use strict';
// Conferência somente leitura da pesquisa Ice Bolt (Lobo da Neve e Golem de Gelo). Não executa, altera nem copia o original.
// Uso: node tools/check-ice-bolt-m03-original.cjs <exe-unpacked.bin> <SPELLSG.65>
const fs = require('fs'), path = require('path'), crypto = require('crypto'), assert = require('assert');
const [exePath, spellPath] = process.argv.slice(2);
assert(exePath && spellPath, 'informe exe-unpacked.bin e SPELLSG.65');
const ref = JSON.parse(fs.readFileSync(path.join(__dirname, '../doc/evidencias/ice-bolt-m03/evidencias.json'), 'utf8'));
const exe = fs.readFileSync(exePath), spells = fs.readFileSync(spellPath);
const sha = b => crypto.createHash('sha256').update(b).digest('hex');
assert.strictEqual(sha(exe), ref.files['ACD.EXE descompactado'], 'executável diferente do documentado');
assert.strictEqual(sha(spells), ref.files['SPELLSG.65'], 'SPELLSG.65 diferente do documentado');
for (const e of ref.executable)
    assert.strictEqual(exe.subarray(Number(e.at), Number(e.at) + e.hex.length / 2).toString('hex'), e.hex, 'trecho divergente em ' + e.at);

const names = [];
for (let i = 0, at = 0x36DBE; i < 23; i++) { const end = exe.indexOf(0, at); names.push(exe.toString('latin1', at, end)); at = end + 1; }
const record = id => spells.subarray(id * 85, id * 85 + 85);
const spellName = id => record(id).toString('latin1', 52).split('\0')[0];
// Ramos explícitos da criação: o imediato está dentro da própria instrução.
const explicit = { 4: 0x1A76C, 11: 0x1A787, 10: 0x1A7A2 };
const creatures = names.map((name, index) => {
    let count = 0, spell = null, field5 = null;
    if (explicit[index]) {
        const at = explicit[index]; // cmp bx,indice / jne / mov [366],qtd / mov [367],id / mov [8],FF / mov [5],valor
        assert.strictEqual(exe[at + 2], index);
        count = exe[at + 10]; spell = exe[at + 16]; field5 = exe[at + 26];
    } else if (index >= 14) {
        count = exe[0x3E7BA + index - 14]; spell = exe[0x3E7C4 + index - 14]; field5 = exe[0x3E7D3 + index - 14];
    }
    return { index, id: index + 1, name, spellCount: count, spellId: count ? spell : null,
        spell: count ? spellName(spell) : null, levelByte: exe[0x3E66A + index], field5 };
});
assert.deepStrictEqual(creatures, ref.creatures, 'quadro de criaturas divergente');

const ice = record(12), w = at => ice.readUInt16LE(at);
assert.strictEqual(spellName(12), 'Ice Bolt');
const level = creatures[4].levelByte + 1;
const range = l => [w(0) + w(12) * Math.floor(l / w(24)), w(6) + w(18) * Math.floor(l / w(24))];
assert.deepStrictEqual(range(level), ref.iceBolt.grossDamageAtLevel5);
console.table(creatures.filter(c => c.index === 4 || c.index === 16 || c.spellCount));
console.log(`Ice Bolt: id 12, alvo ${w(36)}, elemento ${w(38)}, custo do registro ${w(50)}`);
console.log(`Dano bruto, antes de Shield e reduções: nível ${level} = ${range(level).join(' a ')}; nível 6 (wiki) = ${range(6).join(' a ')}`);
console.log(ref.executable.length + ' trechos conferidos, 0 divergentes');
