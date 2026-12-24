# Mage — dano mágico recebido: efeito visual e interrupção

23/12/2026. Branch `feature/opcional-hammerfell39-mage-dano-magico`, base `2fca833fffcb0307e1255501bbfe9fe36c6330cc` (origin/develop). Trata a lacuna registrada na pesquisa de [dano e derrota](HUMANOS_DANO_DERROTA_ORIGINAL.md). Também consulta [estados de ataque e conjuração](MAGE_ESTADOS_ATAQUE_CONJURACAO.md) e [magias defensivas](https://github.com/tjsp-lalecrim/Arena/blob/adb86c5/doc/MAGE_MAGIAS_DEFENSIVAS_ORIGINAL.md) (`adb86c5`). Nenhuma foi alterada. Entrega somente documental.

**Conclusão:** pela leitura do código, o dano mágico **não usa o sangue** do golpe de arma. O que aparece é o efeito da própria magia: a explosão do projétil ou, no toque, um brilho sobre o alvo.

**Não foi encontrada interrupção** nos caminhos examinados. Perder vida não muda quadro, movimento, ataque nem conjuração do Mage; só a derrota ou a desistência encerram a ação.

**Certeza:** interpretação estática sólida, sem observação no jogo. A ausência vale para os caminhos listados abaixo e não prova que nenhuma reação exista em outro ponto.

## Resumo

| Situação | O que aparece | O Mage reage? |
| --- | --- | --- |
| Projétil de magia | Explosão do elemento no ponto de impacto | Não encontrado |
| Magia por toque | Brilho (`SPARKLE.CFA`) no Mage | Não encontrado |
| Área centrada no jogador | Nenhum efeito encontrado no Mage | Não encontrado |
| Dano periódico | Nenhum efeito encontrado a cada aplicação | Não encontrado |
| Golpe ou projétil de arma, para comparação | Sangue (`BLOODEXP.CFA`) | Não encontrado |

## Caminhos examinados

- Magia do jogador por projétil, por toque e em área.
- Dano imediato e dano periódico à vida.
- Atualização de quadro, movimento, ataque e conjuração do humano.
- Derrota e desistência do humano.

Efeitos que não são dano à vida, como paralisia e silêncio, ficaram fora. Uma magia que combine dano com um deles pode parar o Mage por causa do outro efeito.

## Dados presentes nos arquivos

Endereços, bytes, tamanhos e hashes em [mage-dano-magico.json](evidencias/mage-dano-magico.json).

A lista de efeitos do executável (`0x3F503`) tem 12 explosões `EXP_`, 12 projéteis `FX_`, sangue na posição `0x18` e brilho na `0x19`. Outra tabela (`0x43921`) liga os elementos a essas posições.

| Elemento | Projétil | Explosão no impacto | Quadros da explosão |
| --- | --- | --- | ---: |
| Fogo | `FX_FB.CFA` | `EXP_FB.CFA` | 14 |
| Frio | `FX_ID.CFA` | `EXP_ID.CFA` | 9 |
| Veneno | `FX_GD.CFA` ou `FX_AD.CFA` | `EXP_GD.CFA` ou `EXP_AD.CFA` | 14 ou 12 |
| Choque | `FX_ED.CFA` | `EXP_ED.CFA` | 10 |
| Magia | `FX_MD.CFA` | `EXP_MD.CFA` | 12 |

Os arquivos, as quantidades e os valores da tabela são dados. A ligação com cada elemento combina a tabela com a leitura da rotina de escolha (`0x2A5CB`). As imagens não foram abertas nesta tarefa.

## Interpretação estática do código

### Projétil

1. Ao atingir algo, o jogo separa projétil de arma e projétil de magia (`0x2A1D1`).
2. O de arma segue para a rotina do golpe, que cria o sangue (`0x3B78`, `0x2AA52`).
3. O de magia toca outro som e vira explosão (`0x2A1FB`). A explosão fica no centro da célula do impacto, não presa ao corpo do Mage.
4. Só depois a magia é aplicada aos alvos (`0x2A6A8`).

Em magia de área, os inimigos das células próximas também são alvos (`0x2D6D0`). Há uma explosão no impacto; não foi encontrado efeito individual em cada atingido.

### Toque e área centrada no jogador

- **Toque:** o brilho é criado na posição do alvo, antes da aplicação (`0x29D6D`). É o mesmo recurso visto quando o Mage lança magia em si mesmo.
- **Área centrada no jogador:** toca o som e aplica a magia (`0x29D0A`). Nenhum efeito no Mage foi encontrado nesse caminho.

### Desconto da vida

**Imediato.** O dano passa pelo Shield, sofre redução por atributo e é descontado (`0x2D058`). A rotina não grava quadro, estado de reação nem cria sangue.

**Periódico.** A cada aplicação, o valor passa pelo Shield e sai da vida (`0x2EFB9`). Também não foi encontrado efeito visual nem gravação de quadro.

### Ação em andamento

A rotina de quadro do humano consulta o estado de golpe ou conjuração, a paralisia e a derrota (`0x228B`). Ela não consulta a vida nem um sinal de dano recente. A conjuração também não (`0x1ED4`).

| Ação do Mage | Ao perder vida e continuar ativo |
| --- | --- |
| Parado ou andando | Continua |
| Golpe em andamento | Os quadros seguem até aplicar o golpe |
| Preparando magia | Continua; nenhum cancelamento encontrado |
| Magia já lançada | O projétil é uma entidade separada |

### Shield e Spell Shield evitam os sinais?

| Defesa | Vida | Efeito visual |
| --- | --- | --- |
| Shield absorve tudo | Não diminui | Explosão ou brilho **continuam aparecendo** |
| Spell Shield anula a magia | Não diminui | Explosão ou brilho **continuam aparecendo** |

O efeito visual é criado antes dos dois testes. Portanto, ver a explosão não prova que o Mage perdeu vida. Não foi encontrado sinal que diferencie dano recebido, absorvido ou anulado.

### Derrota

O dano imediato e o periódico chegam à mesma rotina usada pelo golpe de arma (`0x2B0B0`). Com a vida zerada, ela liga o sinal de derrota `0x100`, e o quadro passa ao corpo genérico já documentado. O golpe em andamento não prossegue depois dessa troca.

A desistência também é testada após dano mágico imediato que deixe o Mage vivo. As ressalvas da pesquisa anterior sobre esse caso continuam valendo. No dano periódico, esse teste não foi encontrado enquanto resta vida.

## Comportamento do OpenTESArena

No commit `db340fcd27dd`, `EntityChunkManager.cpp` atualiza projéteis de magia e os remove por distância ou fim da animação. No trecho consultado, não foi encontrado dano mágico aplicado ao inimigo nem reação a ele. O arquivo não confirma nem contradiz esta leitura.

## Documentação secundária

Wiki UESP, cópias locais em `doc/wiki/` do repositório principal, não versionadas:

- *Magical Effects* descreve alcance por toque, alvo à distância e explosões. É compatível com os caminhos lidos.
- *Arena Combat* diz que o inimigo costuma emitir um som quando um golpe acerta. Não trata de interrupção por magia.
- Nos trechos consultados, não foi encontrada descrição da reação de humanos a dano mágico.

## Pontos que exigem observação no original

1. Se o sangue realmente não aparece quando uma magia atinge o Mage.
2. Se a explosão cobre o Mage ou parece deslocada em relação ao corpo.
3. Se um golpe ou uma conjuração prossegue sem pausa após o dano.
4. Se a explosão aparece quando Shield absorve ou Spell Shield anula a magia.

## Dúvidas restantes

- Os sons foram localizados por número; seus arquivos não foram identificados.
- O efeito em tela da magia centrada no jogador não foi seguido.
- Magias que combinam dano com paralisia ou silêncio não foram analisadas.
- Itens mágicos usados pelo jogador não foram conferidos separadamente.

## Pesquisa e adaptação

Este documento descreve o original. Ele não altera a decisão já registrada de que, no remake, o dano terá pose de reação. Se essa pose valerá também para dano absorvido ou anulado **não está definido** e cabe ao responsável. Nenhuma implementação está autorizada por esta pesquisa.

## Verificação

O ACD.EXE descompactado usado está em `tmp/warrior/exe-unpacked.bin` do repositório principal. Para reconferir os trechos, a partir da raiz desta branch:

```powershell
node -e "const f=require('fs'),x=f.readFileSync(process.argv[1]),r=JSON.parse(f.readFileSync('doc/evidencias/mage-dano-magico.json'));const bad=r.executable.filter(e=>x.subarray(Number(e.at),Number(e.at)+e.hex.length/2).toString('hex')!==e.hex);console.log(r.executable.length+' trechos, '+bad.length+' divergentes')" "D:\RPG Maker MV\Projects\Arena\tmp\warrior\exe-unpacked.bin"
```

A instalação original foi apenas lida. Nenhuma imagem foi gerada e nenhum teste do jogo foi executado. Os testes manuais continuam adiados; isto não é aprovação visual ou funcional.
