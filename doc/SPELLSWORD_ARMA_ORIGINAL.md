# Spellsword — seleção e representação da arma no original

22/12/2026. Branch `feature/opcional-hammerfell39-spellsword-arma`, continuação de `claude/project-thread-4d2qs7` (preservada em `82d5908`), base `2fca833fffcb0307e1255501bbfe9fe36c6330cc` (origin/develop). Documento independente, restrito à arma do Spellsword nos encontros do piloto da dungeon 39. Nenhuma imagem, ficha, prompt, dado ou regra foi criado ou alterado.

**Conclusão:** a espada reta simples é uma representação **compatível**. Pela leitura do código, nas famílias LTR e CHN toda arma de lâmina que este inimigo pode receber usa a mesma camada, `SWORD`, que mostra uma espada reta. Ela **não é a única** possibilidade: o sorteio também dá maça, mangual, martelo, machado e arco curto. A arma de cada encontro do piloto continua desconhecida.

A camada só é desenhada durante o golpe. Em espera e caminhada, o original mostra mãos vazias. A espada empunhada na v02 parada é, portanto, adaptação do projeto.

Este documento **não recomenda regenerar nem alterar a v02**.

## 1. Valores presentes nos arquivos

Bytes, endereços e hashes em [spellsword-arma-camadas.json](evidencias/spellsword-arma-camadas.json).

| Dado | Endereço no ACD.EXE descompactado |
| --- | --- |
| Armas permitidas por classe: o Spellsword tem ponteiro **0**, sem lista própria (o Mage tem lista) | `0x36385` |
| Dezoito nomes de arma, ids 0 a 17 | `0x3DC04` |
| Mãos por arma | `0x3DC9E` |
| Três tipos de arma com camada: 1, 5 e 2 | `0x42397` |
| Nomes de camada: `sword`, `axe`, `mace` e as versões `p` | `0x42411` |

O GLOBAL.BSA contém `SWORD`, `AXE` e `MACE` nos dois gêneros (prefixos `01` e `11`), só na direção frontal e com três quadros cada. Decodificados:

- **SWORD:** lâmina reta e fina, guarda em cruz, punho escuro e pomo redondo cor de latão.
- **AXE:** cabo longo escuro com lâmina de machado.
- **MACE:** cabo longo escuro com cabeça de abas.

`LTRATT` e `CHNATT` têm as mãos vazias, e a caminhada masculina frontal das duas famílias também.

Esses dados provam que os arquivos existem. **Não dizem** qual arma cada inimigo usa.

## 2. Interpretação estática do código

Leitura das instruções, sem executar o jogo.

### Seleção e equipamento

1. O gerador de equipamento leva todo humano ao sorteio de arma (`0x2532E`, `0x2534A`).
2. Ponteiro 0 significa "sem lista". O id sai de `rand % 15 + 2`, ou seja, de **2 a 16** (`0x2536E`, `0x6EEE`).
3. Quando `rand % 100 <= 2`, a arma passa pelo ramo mágico. O tipo sorteado não muda (`0x20262`, `0x20542`).
4. A arma é marcada como equipada (`0x25413`). Só depois o jogo monta os nomes dos sprites (`0x1A59D`, `0x1A47A`).

Permissão e sorteio são coisas diferentes. A classe pode usar todas as armas, mas este sorteio **não alcança** cajado (0), adaga (1) nem arco longo (17). O nível 2 do piloto não entra na escolha do tipo.

### Da arma à camada

`0x18C5A` converte o id em tipo, e `0x26DA1` escolhe a camada.

| Arma equipada (id) | Arquivo de ataque | Camada em LTR e CHN |
| --- | --- | --- |
| Shortsword, Broadsword, Saber, Longsword, Claymore, Tanto, Wakizashi, Katana, Dai-Katana (2–10) | `LTRATT` ou `CHNATT` | **`SWORD`** |
| Mace, Flail (11–12) | `LTRATT` ou `CHNATT` | `MACE` |
| War Hammer, War Axe, Battle Axe (13–15) | `LTRATT` ou `CHNATT` | `AXE` |
| Short Bow (16) | `LTRBOW` ou `CHNBOW` | Nenhuma |

- **LTR e CHN se comportam igual:** a armadura escolhe o corpo, e a arma escolhe a camada. As versões `p` pertencem à família de placas.
- **O desenho é genérico:** sabre e katana usam a mesma lâmina reta. O martelo aparece como machado, e o mangual como maça.
- **O gênero** só troca o prefixo do arquivo, `01` ou `11` (`0x26E7E`).

### Quando a arma aparece

O desenho sai antes de qualquer camada se o quadro é menor que 6 (`0x1B93`). Os quadros 0 a 5 são a caminhada, e 6 a 8 são o ataque. Fora da vista frontal, o ataque volta ao quadro 0, como já registrado em [Mage — estados](MAGE_ESTADOS_ATAQUE_CONJURACAO.md).

## 3. Comportamento do OpenTESArena

Commit `db340fcd27dd`. É outra implementação, não prova do original.

- `getHumanEnemyWeapon` usa a mesma regra para classe sem lista: `random.next(15) + 2`. O ramo mágico está por fazer.
- A arma sorteada entra no inventário do inimigo.
- Em `ArenaAnimUtils.cpp`, o ataque humano usa só o corpo genérico. Não há seleção de camada de arma nesse arquivo, e outros pontos do programa não foram examinados.

A wiki local é compatível: `Arena_Classes` indica todas as armas para o Spellsword, e `Arena_Monsters`, p.26, fala em arma aleatória. Nenhuma das duas trata da camada gráfica.

## 4. Adaptações e hipóteses do projeto

| Escolha na amostra | Situação |
| --- | --- |
| Espada reta de guarda em cruz, baseada em `01SWORD` | Compatível com a camada original das lâminas |
| Chamar essa arma de Longsword, Broadsword ou outro nome | Hipótese: a camada não distingue as nove lâminas |
| Tratar a espada como arma típica ou exclusiva da classe | Sem apoio: o nome da classe não entra na seleção |
| Espada na mão em espera e no mapa | Adaptação: no original a arma só aparece no golpe |

A pendência "qual sobreposição o original usa para humanos sem placas", registrada na branch da amostra, tem agora resposta por leitura estática. O registro de lá não foi editado.

## Grau de certeza

| Afirmação | Grau |
| --- | --- |
| Os arquivos e nomes de camada existem; o Spellsword não tem lista restrita | Comprovado por arquivo |
| O encontro sorteia ids de 2 a 16 e equipa a arma | Interpretação estática sólida |
| Ids 2 a 10 usam `SWORD` em LTR e CHN | Interpretação estática sólida |
| A arma só aparece no golpe | Interpretação estática sólida |
| A espada reta é compatível com a amostra | Consequência das duas leituras anteriores sobre lâminas |
| A arma de cada um dos cinco encontros | **Desconhecida** |

As condições `rand` descrevem o código. Não são frequências medidas, e a distribuição real do gerador não foi testada.

## Dúvidas restantes

1. **Arma de cada encontro.** Os registros `index` 1, 3, 4, 5 e 6 do piloto guardam quantidade, id e nível, mas não a arma. O sorteio é feito na criação do inimigo.
2. **Observação no DOS.** Falta ver um Spellsword golpeando de frente e parado, para confirmar a camada e as mãos vazias.
3. **Troca ou perda de arma durante o combate.** Não foi investigada.
4. **Outros caminhos de criação.** Só o encontro aleatório, usado pelo piloto, foi seguido.

Escudo, atributos, dano e recompensas ficaram fora do escopo.

## Verificação

Para reconferir os trechos e os arquivos gráficos, a partir da raiz desta branch:

```powershell
node -e "const f=require('fs'),h=b=>require('crypto').createHash('sha256').update(b).digest('hex'),x=f.readFileSync(process.argv[1]),g=f.readFileSync(process.argv[2]),r=JSON.parse(f.readFileSync('doc/evidencias/spellsword-arma-camadas.json'));const a=r.executable.filter(e=>x.subarray(Number(e.at),Number(e.at)+e.hex.length/2).toString('hex')!==e.hex),c=Object.values(r.archive).filter(e=>h(g.subarray(Number(e.offset),Number(e.offset)+e.bytes))!==e.sha256);console.log(r.executable.length+' trechos, '+a.length+' divergentes; '+Object.keys(r.archive).length+' CFA, '+c.length+' divergentes')" "D:\RPG Maker MV\Projects\Arena\tmp\warrior\exe-unpacked.bin" "D:\SteamLibrary\steamapps\common\The Elder Scrolls Arena\ARENA\GLOBAL.BSA"
```

A instalação original foi apenas lida. Nenhum teste do jogo foi executado. Os testes manuais continuam adiados, e isto não é aprovação visual ou funcional.
