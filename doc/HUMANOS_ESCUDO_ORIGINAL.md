# Mage e Spellsword — escudo equipado e escudo visível no original

23/12/2026. Branch `feature/opcional-hammerfell39-spellsword-arma`, base `2fca833fffcb0307e1255501bbfe9fe36c6330cc` (origin/develop). Complementa a [pesquisa da arma do Spellsword](SPELLSWORD_ARMA_ORIGINAL.md). Restrito ao Mage e ao Spellsword dos encontros do piloto da dungeon 39. Nenhuma imagem, amostra, ficha, prompt, dado ou regra foi criado ou alterado.

**Conclusão:** a ausência de escudo nas duas amostras é **compatível com o original**. Pela leitura do código, estes inimigos podem ter um escudo equipado, mas a rotina de desenho examinada não o mostra. O jogo não foi observado.

- **Mage (MAG):** a família não recebe camada de escudo. Além disso, a amostra usa cajado, arma de duas mãos, e com ela o gerador não dá escudo.
- **Spellsword (LTR e CHN):** o jogo prepara a camada `SHIELD`, mas um salto fixo no código pula o desenho.

Não ver escudo **não prova** que o inimigo esteja sem escudo.

## 1. Valores presentes nos arquivos

Bytes, endereços e hashes em [humanos-escudo-camadas.json](evidencias/humanos-escudo-camadas.json).

| Dado | Endereço no ACD.EXE descompactado |
| --- | --- |
| Escudos permitidos ao Mage: só 7, Buckler (broquel) | `0x363F6` |
| Escudos permitidos ao Spellsword: 7, 8 e 9, Buckler, Round Shield e Kite Shield | `0x363FB` |
| Nomes dos escudos | `0x3DE63` |
| Mãos por arma | `0x3DC9E` |
| Nomes de camada: `0@shield`, `0@pshld`, `0@bshld` | `0x4247A` |

O GLOBAL.BSA contém `01SHIELD.CFA` e `11SHIELD.CFA`, com nove quadros cada, só na direção frontal. Mostram um escudo avermelhado e oval, ora de lado, ora mais aberto. A função de cada quadro não está nos arquivos.

A caminhada e o ataque de LTR e CHN não têm escudo desenhado no corpo, nos dois gêneros. `MAGSWD` e `MAGSTF` também não.

Permissão e arquivo existente **não provam** que o escudo seja sorteado ou exibido.

## 2. Interpretação estática do código

Leitura das instruções, sem executar o jogo.

### Seleção e equipamento

1. O escudo é decidido depois da arma, na criação do inimigo (`0x2532E`).
2. Se a arma é de duas mãos, a rotina termina sem escudo (`0x253A5`).
3. Se é de uma mão, um escudo sai da lista da classe, com índice `rand % tamanho` (`0x253D4`). Não há outra condição que o dispense.
4. A peça é criada como comum e marcada como equipada (`0x253F3`, `0x25413`).

| Classe | Arma equipada | Escudo equipado |
| --- | --- | --- |
| Mage | Staff | Nenhum |
| Mage | Dagger | Buckler, o único da lista |
| Spellsword | Uma mão: Shortsword, Broadsword, Saber, Longsword, Tanto, Wakizashi, Katana, Mace | Buckler, Round ou Kite |
| Spellsword | Duas mãos: Claymore, Dai-Katana, Flail, War Hammer, War Axe, Battle Axe, Short Bow | Nenhum |

O nível do piloto não entra nesta escolha.

### Do escudo equipado à camada

`0x26D73` procura um escudo equipado e decide a camada:

- **MAG:** devolve "sem camada", mesmo com broquel equipado.
- **LTR e CHN:** marcam o sinal `0x800` e escolhem `SHIELD`. O tipo do escudo não importa: os três usariam o mesmo arquivo.

### Condição de exibição

A rotina de desenho só trata camadas nos quadros de ataque (`0x1B93`). Depois da arma, ela testa o sinal `0x800` (`0x1C38`). A instrução seguinte, porém, é um **salto incondicional** para a saída (`0x1C3F`). O trecho que prepararia o escudo, em `0x1C43`, fica sem uso.

Não foi encontrado desvio direto para esse trecho nem outro teste direto do sinal. É uma conclusão estática forte, não uma prova: um endereço calculado em outro ponto não pode ser excluído por completo.

## 3. Comportamento do OpenTESArena

Commit `db340fcd27dd`. É outra implementação, não prova do original.

- `getHumanEnemyShield` segue a mesma regra: sem escudo com arma de duas mãos; senão, sorteio na lista da classe.
- O escudo sorteado entra no inventário do inimigo.
- `ArenaAnimUtils.cpp` não menciona escudo. Outros pontos do programa não foram examinados.

A wiki local concorda com o equipamento: `Arena_Classes` indica Buckler para o Mage e Kite como melhor escudo do Spellsword; `Arena_Monsters`, p.26, prevê escudo quando a arma gerada é de uma mão. Nenhuma trata da camada gráfica.

## 4. Amostras, hipóteses e adaptações

| Ponto | Situação |
| --- | --- |
| Mage com cajado e sem escudo | Compatível no equipamento e na imagem |
| Mage com adaga e sem escudo visível | Compatível na imagem; o broquel estaria equipado |
| Spellsword com espada e sem escudo visível | Compatível na imagem |
| Spellsword da amostra sem escudo **equipado** | Desconhecido: a camada `SWORD` serve a lâminas de uma mão, que levam a escudo, e à Claymore e à Dai-Katana, que não levam |
| Desenhar um escudo nestes inimigos | Seria adaptação do projeto, não reprodução do que o código exibe |

Este documento não recomenda alterar nem regenerar as amostras.

A documentação da amostra do Spellsword diz que não há escudo fora da família PLT. O arquivo `SHIELD` e sua seleção para LTR e CHN corrigem esse ponto. O efeito visual descrito lá não muda, e o registro não foi editado.

## Grau de certeza

| Afirmação | Grau |
| --- | --- |
| Listas de escudos permitidos; existência de `SHIELD` | Comprovado por arquivo |
| Arma de uma mão leva a escudo equipado, e de duas mãos não | Interpretação estática sólida |
| MAG não recebe camada de escudo | Interpretação estática sólida |
| LTR e CHN preparam o escudo, mas não o desenham | Interpretação estática sólida, na versão do executável registrada |
| Escudo de cada encontro do piloto | **Desconhecido** |

As condições `rand` descrevem o código. Não são frequências medidas.

## Dúvidas restantes

1. **Observação no DOS.** Falta ver um Spellsword com arma de uma mão golpeando de frente, para confirmar que o escudo não aparece.
2. **Equipamento de cada encontro.** O piloto não registra arma nem escudo.
3. **Motivo do salto.** Não se sabe se é correção, recurso abandonado ou descuido.
4. **Outras versões do executável.** Não foram comparadas.
5. **Outras classes.** A rotina de desenho é comum aos humanos, mas o efeito nas demais famílias não foi examinado.

Defesa, atributos e recompensas ficaram fora do escopo.

## Verificação

A partir da raiz desta branch:

```powershell
node -e "const f=require('fs'),h=b=>require('crypto').createHash('sha256').update(b).digest('hex'),x=f.readFileSync(process.argv[1]),g=f.readFileSync(process.argv[2]),r=JSON.parse(f.readFileSync('doc/evidencias/humanos-escudo-camadas.json'));const a=r.executable.filter(e=>x.subarray(Number(e.at),Number(e.at)+e.hex.length/2).toString('hex')!==e.hex),c=Object.values(r.archive).filter(e=>h(g.subarray(Number(e.offset),Number(e.offset)+e.bytes))!==e.sha256);console.log(r.executable.length+' trechos, '+a.length+' divergentes; '+Object.keys(r.archive).length+' CFA, '+c.length+' divergentes')" "D:\RPG Maker MV\Projects\Arena\tmp\warrior\exe-unpacked.bin" "D:\SteamLibrary\steamapps\common\The Elder Scrolls Arena\ARENA\GLOBAL.BSA"
```

A instalação original foi apenas lida. Nenhum teste do jogo foi executado. Os testes manuais continuam adiados, e isto não é aprovação visual ou funcional.
