# Mage — recuperação de pontos de magia no caminho do piloto da dungeon 39

23/12/2026. Branch `feature/opcional-hammerfell39-mage-recuperacao-magia`, base `2fca833fffcb0307e1255501bbfe9fe36c6330cc` (origin/develop). Continua a [pesquisa das magias do Mage](https://github.com/tjsp-lalecrim/Arena/blob/b64ea7c/doc/MAGE_MAGIAS_ORIGINAL.md) (commit `b64ea7c`, em branch própria), que não foi alterada. Entrega somente documental.

**Conclusão:** recuperação espontânea **não encontrada nos caminhos examinados**. Pela leitura do código, o Mage gasta os pontos recebidos na criação e nada os repõe por tempo, movimento, afastamento ou descanso do jogador. Quando o jogador se afasta, o inimigo é removido, e um encontro posterior cria **outro indivíduo**, com novos sorteios.

Existem rotinas que aumentam os pontos de um alvo por efeito de magia. Nenhuma das 16 magias do Mage aciona essas rotinas.

**Certeza:** interpretação estática sólida, sem observação no jogo. A busca cobriu as gravações diretas no campo de pontos; um acesso por endereço calculado poderia escapar. Por isso, não se afirma inexistência universal.

## Respostas

| Pergunta | Resultado | Certeza |
| --- | --- | --- |
| Recupera com o tempo? | Não encontrada | Sólida |
| Recupera ao se mover ou ficar parado? | Não encontrada | Sólida |
| Recupera por algum estado ou efeito? | O código permite, mas não pelas magias do próprio Mage | Sólida |
| Recupera quando o jogador descansa? | Não. O descanso repõe só os pontos do jogador | Sólida |
| Recupera quando o jogador se afasta? | Não. O inimigo é removido | Sólida |
| Recupera ao salvar e carregar? | Não. Os registros são gravados e lidos inteiros | Sólida |
| Recupera ao trocar de cenário? | Uma rotina de cenário remove os inimigos; quando ela é chamada não foi rastreado | Parcial |

## Dados presentes nos arquivos

Endereços, bytes e hashes em [mage-recuperacao-magia.json](evidencias/mage-recuperacao-magia.json).

- O executável contém a mensagem "You can't camp. Enemies are nearby!!!" (`0x416D2`).
- Nenhum dos 128 registros de `SPELLSG.65` combina o efeito Heal ou Transfer com pontos de magia.
- Só dois registros têm o efeito Spell Absorption: Staff of Magnus e Necromancer's Amulet. Nenhum deles está na lista do Mage.

## Interpretação estática do código

### Quem altera os pontos atuais

Cada inimigo guarda os pontos atuais em `+66` e o máximo em `+68`. Estas foram todas as gravações diretas encontradas em `+66`:

| Endereço | Situação | Efeito sobre o Mage |
| --- | --- | --- |
| `0x150F4` | Criação | Define o valor inicial |
| `0x1F2E` | Lançamento de magia | Diminui |
| `0x2D0D4` | Dano a pontos de magia | Diminui |
| `0x2D43B` | Transferência | Diminui o alvo; o ganho vai para o jogador |
| `0x2EF73` | Efeito com duração | Só foi encontrada variação negativa |
| `0x2D350` | Cura de pontos de magia | Aumentaria, se alguém lançasse esse efeito nele |
| `0x2D8AE` | Absorção de magia ativa | Aumentaria, se ele estivesse sob esse efeito |
| `0x2D841` | Absorção própria da classe `0x23` | Não se aplica ao Mage |
| `0x1A62A` | Ajuste da classe `0x23` na criação | Não se aplica ao Mage |
| `0x12D64` | Ficha do jogador | Não se aplica |

O recálculo de atributos (`0x14F7D`) muda o máximo, não os pontos atuais.

### Tempo, movimento e estados

- A atualização periódica percorre os efeitos com duração (`0x2EE38`). Ela só altera pontos de magia quando um efeito traz essa variação.
- O efeito Regenerate preenche a variação de vida, não a de pontos (`0x2D573`).
- Não foi encontrada soma de pontos nas rotinas de comportamento do inimigo examinadas.

### Descanso do jogador

- O jogo recusa o acampamento quando há inimigo ativo (`0x25625`).
- Quando o descanso começa, todas as posições de inimigo são liberadas (`0x15BF9`).
- A recuperação por hora usa o endereço fixo do jogador (`0x2924A`).

Portanto, o descanso não cura o Mage: ele deixa de existir no mapa.

### Afastamento e perda de contato

O laço principal mede a distância até o jogador (`0x18D4`, `0x2313`). A partir de 800 unidades, cerca de seis células em linha reta, a posição do inimigo é liberada. Perder a visão, sozinho, não aciona essa remoção.

O que acontece depois depende da origem do inimigo:

| Origem | Ao se afastar | Ao voltar |
| --- | --- | --- |
| **Encontro aleatório**, caminho do piloto | Removido, sem marcador no mapa (`0x25CE`) | Não há retorno previsto do mesmo indivíduo |
| Inimigo fixo do mapa | Removido, com marcador no mapa | O marcador gera um registro novo |

O sinal que separa os dois casos é global, não individual. Se inimigos fixos e aleatórios coexistirem, um caso misto pode se comportar de outra forma. Isso não foi investigado.

### Mesmo indivíduo ou outro?

| Situação | Indivíduo | Pontos |
| --- | --- | --- |
| Continua ativo perto do jogador | O mesmo | Os que restaram |
| Salvar e carregar | O mesmo | Os que foram gravados (`0x26158`, `0x2635E`) |
| Afastamento e novo encontro | Outro | Novo sorteio |
| Descanso e novo encontro | Outro | Novo sorteio |

Na criação, o registro é zerado e refeito (`0x14E6F`). Um Mage encontrado depois com pontos cheios **não é prova de recuperação**: pode ser outro Mage. O próximo encontro também pode ser de outra criatura.

## Impacto sobre as magias possíveis

A pesquisa anterior encontrou no máximo cinco magias possíveis com os pontos iniciais, no nível bruto 2. Sem recuperação, esse conjunto **só pode diminuir** durante a existência do indivíduo.

Com os mesmos custos e limites já registrados, a consequência aritmética é:

| Inteligência-base da raça | Pontos iniciais | Lançamentos no máximo |
| --- | --- | --- |
| 30 | 60 a 100 | 1; nenhum com menos de 66 pontos |
| 40 | 80 a 120 | 1 |
| 50 | 100 a 140 | 2, só a partir de 128 pontos |

O segundo lançamento só seria possível se os dois fossem Wizard's Fire. São tetos do código, **não frequências observadas** nem valores propostos para o remake. Um efeito externo que aumentasse os pontos invalidaria esses tetos.

## Comportamento do OpenTESArena

Consulta ao commit `db340fcd27dd`:

- A estrutura `NPCData` nomeia os campos de pontos atuais e máximos (`ArenaTypes.h`).
- Em `EntityChunkManager.cpp`, o estado de combate do inimigo registra vida, mas não foram encontrados pontos de magia nem recuperação.

O OpenTESArena não confirma nem contradiz a conclusão.

## Informações secundárias

Wiki UESP, cópias locais em `doc/wiki/` do repositório principal, não versionadas:

- *Arena Combat* diz que os pontos voltam com descanso ou poção, em conselho dirigido ao jogador. Não trata dos inimigos.
- *Arena Monsters* diz que dormir remove os corpos do mapa. É compatível com a limpeza lida em `0x15BF9`.
- Nas páginas consultadas, não foi encontrada menção à recuperação de pontos por inimigos humanos.

## Pontos que exigem observação no original

1. Se um Mage que parou de conjurar volta a fazê-lo enquanto permanece perto do jogador.
2. Se o Mage de encontro aleatório some ao ultrapassar a distância lida no código.
3. O que ocorre ao trocar de cenário com um Mage ativo.

## Dúvidas restantes

- Os pontos iniciais do Mage do piloto continuam desconhecidos.
- O momento em que a rotina de cenário (`0x44E2`) é chamada não foi rastreado.
- Itens mágicos carregados pelo inimigo não foram investigados como fonte de pontos.
- Efeitos criados pelo jogador que mirem o inimigo não foram testados.

## Pesquisa e adaptação

Este documento descreve o original em tempo real. **Não define** se o Mage recuperará pontos no combate por turnos nem propõe custos ou valores. Nenhuma implementação está autorizada por esta pesquisa.

## Verificação

O ACD.EXE descompactado usado está em `tmp/warrior/exe-unpacked.bin` do repositório principal. Para reconferir os trechos, a partir da raiz desta branch:

```powershell
node -e "const f=require('fs'),x=f.readFileSync(process.argv[1]),r=JSON.parse(f.readFileSync('doc/evidencias/mage-recuperacao-magia.json'));const bad=r.executable.filter(e=>x.subarray(Number(e.at),Number(e.at)+e.hex.length/2).toString('hex')!==e.hex);console.log(r.executable.length+' trechos, '+bad.length+' divergentes')" "D:\RPG Maker MV\Projects\Arena\tmp\warrior\exe-unpacked.bin"
```

A instalação original foi apenas lida. Nenhuma imagem foi gerada e nenhum teste do jogo foi executado. Os testes manuais continuam adiados; isto não é aprovação visual ou funcional.
