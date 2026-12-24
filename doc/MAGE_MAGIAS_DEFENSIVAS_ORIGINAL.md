# Mage — Shield e Spell Shield lançadas no próprio inimigo

23/12/2026. Branch `feature/opcional-hammerfell39-mage-magias-defensivas`, base `2fca833fffcb0307e1255501bbfe9fe36c6330cc` (origin/develop). Continua as pesquisas de [magias](https://github.com/tjsp-lalecrim/Arena/blob/b64ea7c/doc/MAGE_MAGIAS_ORIGINAL.md) (`b64ea7c`), de [recuperação](https://github.com/tjsp-lalecrim/Arena/blob/9467eb2/doc/MAGE_RECUPERACAO_MAGIA_ORIGINAL.md) (`9467eb2`) e de [estados de conjuração](MAGE_ESTADOS_ATAQUE_CONJURACAO.md). Nenhuma foi alterada. Entrega somente documental.

**Conclusão:** pela leitura do código, as duas magias **são aplicadas de fato** ao Mage que as lança.

- **Shield** cria uma reserva que absorve dano de magia. No caminho examinado, ela **não é consultada quando o jogador acerta o Mage com uma arma**.
- **Spell Shield** dá uma chance de anular uma magia hostil inteira, por alguns minutos do relógio do jogo.
- Repetir a mesma magia **substitui** o valor anterior; não acumula. As duas usam campos separados e podem coexistir.

**Certeza:** interpretação estática sólida, sem observação no jogo. Vale somente para Shield e Spell Shield.

## Criação e uso são coisas diferentes

| Etapa | Shield | Spell Shield |
| --- | --- | --- |
| O efeito é gravado no Mage | Sim | Sim |
| É consultado diante de magia do jogador | Sim, no dano à vida | Sim, antes de qualquer efeito |
| É consultado diante de golpe de arma do jogador | **Não encontrado** | Não se aplica; o teste é só de magias |
| Termina com o tempo | Não encontrado | Sim |
| Termina por uso | Sim, ao esgotar | Não; continua até o prazo |

## Dados presentes nos arquivos

Endereços, bytes e hashes em [mage-magias-defensivas.json](evidencias/mage-magias-defensivas.json).

| Campo | Shield (id 7) | Spell Shield (id 36) |
| --- | --- | --- |
| Alvo | 0 | 0 |
| Efeito | 2, Create, subtipo Shield | 24, Spell Resistance |
| Parâmetros usados | 15 de base, 5 por nível | Chance: 50 de base, 2 por nível. Duração: 1 de base, 1 por nível |

- A posição 25 (`0x19`) da lista de efeitos visuais é `sparkle.cfa`.
- O executável contém os textos de condição "resistant to spells" e "shielded".

A associação de cada parâmetro a base, nível e duração vem da leitura das rotinas, não de um rótulo no arquivo.

## Interpretação estática do código

### Como "o próprio" chega ao registro do inimigo

1. O Mage desconta os pontos e chama o lançamento com o endereço do seu registro (`0x1F2E`).
2. O jogo guarda o conjurador e o nível, que é o valor bruto mais 1 (`0x29E35`).
3. Com alvo 0, a lista de alvos recebe só o próprio conjurador, sem projétil (`0x29E93`).
4. Como alvo e conjurador são o mesmo, o jogo pula o teste de resistência (`0x2A631`). A própria magia não é barrada por um Spell Shield ativo.
5. Os efeitos são aplicados ao registro (`0x2CDDC`).

Esse caminho não exige que o alvo seja o jogador.

### Shield

**Aplicação.** O valor calculado é gravado em um campo do registro (`0x2CF8C`). Pela fórmula, com nível bruto 2 são 30 pontos: 15 + 5 × 3.

**Uso.** Uma rotina desconta o dano da reserva e devolve só o que exceder (`0x2A93F`). Ela **ignora criaturas**, mas o Mage é humano e não tem esse sinal. Foram encontradas quatro chamadas:

| Situação | Vale para o Mage atingido? |
| --- | --- |
| Dano de magia à vida (`0x2D06B`) | Sim |
| Dano contínuo de magia (`0x2CF32`) | Sim |
| Dano periódico de efeito com duração (`0x2EFC5`) | Sim, quando não é criatura |
| Golpe de inimigo (`0x2AB63`) | Não; essa chamada protege o jogador |

No golpe de arma do jogador, o dano é descontado direto da vida do inimigo (`0x2AA8E`). As rotinas intermediárias lidas não consultam a reserva. É uma diferença entre o Mage e o jogador: o Shield do jogador absorve golpes, e o do Mage não, neste caminho.

**Término.** Não foi encontrada contagem de tempo. A reserva acaba quando o dano a esgota, ou quando o registro do inimigo é refeito.

### Spell Shield

**Aplicação.** O jogo liga um sinal de resistência no registro. A chance e a duração vão para uma linha própria do inimigo em uma tabela de tempos (`0x2D633`, `0x2D7B0`).

A chance **não decide se a magia pega**. Ela é guardada e sorteada depois, a cada magia hostil.

**Uso.** Quando uma magia de outro conjurador atinge o Mage, o jogo sorteia um número de 0 a 99. Se for menor ou igual à chance ajustada, a magia inteira deixa de ser aplicada a ele (`0x2D85C`, `0x2D916`, `0x2A67F`).

Com nível bruto 2, a chance gravada é 56. No uso, ela muda 5 pontos por nível de diferença entre o Mage e o conjurador da magia. É a condição lida no código, **não uma frequência observada**.

**Término.** A contagem cai a cada minuto do relógio do jogo (`0x15EF`, `0x2D734`). Pela fórmula, com nível bruto 2 a duração é 4: 1 + 1 × 3. Ao chegar a zero, o sinal é desligado. Não foi encontrado gasto por uso.

### Repetição

| Situação | Resultado no código |
| --- | --- |
| Shield sobre Shield | O valor novo substitui o que restava |
| Spell Shield sobre Spell Shield | Chance e duração são gravadas de novo; a contagem recomeça |
| Shield e Spell Shield | Campos independentes; coexistem |

O sorteio de magias do Mage não verifica se uma defesa já está ativa.

**No Mage do piloto, isso é teórico.** Pelos custos da pesquisa anterior, Shield consome 83 pontos e Spell Shield, 133, de um máximo de 140. Sem recuperação, qualquer uma das duas deixa menos que o mínimo de 66 para outro lançamento.

### Sinais visuais e mensagens

| Sinal | Resultado |
| --- | --- |
| Efeito `sparkle.cfa` na posição do Mage | Encontrado ao aplicar magia em si mesmo (`0x29EAB`) |
| Diferença visual entre Shield e Spell Shield | Não encontrada neste caminho |
| Projétil | Não há |
| Mensagem de aplicação no inimigo | Não encontrada |
| Textos "shielded" e "resistant to spells" | Estão na descrição de condição iniciada por "You are"; uso para o inimigo não encontrado |
| Sinal de magia anulada por Spell Shield | Não encontrado neste caminho |
| Sinal de fim do efeito | Não encontrado |

O mesmo brilho também é usado quando uma magia é refletida. Portanto, vê-lo não identifica qual magia foi lançada. O corpo do Mage foi tratado na [pesquisa de estados](MAGE_ESTADOS_ATAQUE_CONJURACAO.md): não há uso encontrado de uma pose própria de conjuração.

## Comportamento do OpenTESArena

No commit `db340fcd27dd`, `EntityChunkManager.cpp` não mostra lançamento de magias defensivas por inimigos humanos nem reserva de escudo. O arquivo não confirma nem contradiz esta leitura.

## Documentação secundária

Wiki UESP, cópias locais em `doc/wiki/` do repositório principal, não versionadas:

| Afirmação da wiki | Comparação |
| --- | --- |
| Shield: 15 pontos + 5 por nível | Igual aos dados |
| Shield não termina com o tempo e se desgasta no combate corpo a corpo | O prazo coincide. O desgaste corpo a corpo foi encontrado para o jogador, não para o Mage |
| O último Create Shield substitui os anteriores | Coincide com a gravação lida |
| Spell Shield: 50% + 2% por nível | Igual aos dados, mas a wiki sugere sorteio na aplicação ("if successful"); o código sorteia no uso |
| Spell Shield: 1 rodada por nível | O código soma também 1 de base e conta minutos do jogo |

A wiki descreve as magias em geral e não afirma como funcionam em inimigos.

## Pontos que exigem observação no original

1. Se golpes de arma reduzem a vida de um Mage com Shield ativo.
2. Se uma magia do jogador é absorvida ou anulada por essas defesas.
3. Se o brilho aparece e é visível durante o combate.
4. Quanto tempo real corresponde à duração do Spell Shield em combate.

## Dúvidas restantes

- Não se sabe se o golpe de arma ignorar o Shield é intenção ou falha do original.
- O nível do conjurador hostil é lido de um valor compartilhado. Lançamentos quase simultâneos podem alterar o ajuste; isso não foi investigado.
- A preservação da contagem do Spell Shield ao salvar não foi confirmada.
- Se o Mage do piloto lançaria alguma dessas magias continua desconhecido.

Force Wall, Shalidor's Mirror e outras defesas não foram analisadas. Estes resultados não se estendem a elas.

## Pesquisa e adaptação

Este documento descreve o original em tempo real. Os números explicam o código e **não são valores propostos** para o remake. Nenhuma regra, cadastro ou implementação está autorizada por esta pesquisa.

## Verificação

O ACD.EXE descompactado usado está em `tmp/warrior/exe-unpacked.bin` do repositório principal. Para reconferir os trechos, a partir da raiz desta branch:

```powershell
node -e "const f=require('fs'),x=f.readFileSync(process.argv[1]),r=JSON.parse(f.readFileSync('doc/evidencias/mage-magias-defensivas.json'));const bad=r.executable.filter(e=>x.subarray(Number(e.at),Number(e.at)+e.hex.length/2).toString('hex')!==e.hex);console.log(r.executable.length+' trechos, '+bad.length+' divergentes')" "D:\RPG Maker MV\Projects\Arena\tmp\warrior\exe-unpacked.bin"
```

A instalação original foi apenas lida. Nenhuma imagem foi gerada e nenhum teste do jogo foi executado. Os testes manuais continuam adiados; isto não é aprovação visual ou funcional.
