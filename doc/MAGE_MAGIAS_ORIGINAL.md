# Mage — magias no caminho de criação do piloto da dungeon 39

23/12/2026. Branch `feature/opcional-hammerfell39-mage-magias`, base `2fca833fffcb0307e1255501bbfe9fe36c6330cc` (origin/develop). Responde à dúvida deixada pela [pesquisa do Mage](MAGE_HAMMERFELL39_PESQUISA.md) e complementa [estados de ataque e conjuração](MAGE_ESTADOS_ATAQUE_CONJURACAO.md). Nenhum dos dois foi alterado. Entrega somente documental.

**Conclusão:** pela leitura do código, o Mage **não recebe magias na criação**. O executável tem uma lista fixa de 16 magias para conjuradores humanos, e uma delas é sorteada **a cada lançamento**. O nível e os pontos de magia limitam o que pode sair. Com nível bruto 2 e os pontos iniciais, só cinco cabem: **Wizard's Fire, Shield, Fireball, Ice Bolt e Spell Shield**.

A lista e os registros das magias são dados comprovados. A regra de escolha e o limite de cinco são interpretação estática sólida. Quais magias o indivíduo do piloto lançaria é desconhecido.

## Disponível, atribuída, possível e utilizada

| Conceito | Situação |
| --- | --- |
| **Disponível** na lista dos conjuradores humanos | 16 magias, comprovadas por dados e pelo ponto de uso no código |
| **Atribuída** ao indivíduo | Nenhuma atribuição encontrada neste caminho |
| **Possível** com os pontos iniciais, no nível bruto 2 | No máximo cinco, conforme a inteligência sorteada |
| **Utilizada** pelo Mage do piloto | Desconhecida; exige observação |

## Dados presentes nos arquivos

Endereços, bytes, registros e hashes em [mage-magias-original.json](evidencias/mage-magias-original.json).

- A linha 4 da tabela de encontros traz quantidade 1, id 24 e nível 2 (`0x36CCA`). No piloto, é o registro com `index: 8`, na posição 7 de `sample.rolls`.
- A lista de 16 identificadores está em `0x41C59`.
- Os registros das magias estão em `SPELLSG.65`, com 85 bytes cada. O nome, os efeitos e o custo vêm do próprio registro. O arquivo é idêntico a `SPELLS.LST` nesta instalação.
- Os nomes dos tipos de efeito estão no executável, em ordem (`0x40CC1`).

| Id | Nome original | Alvo | Elemento | Efeito nos dados | Possível no início, nível bruto 2 |
| ---: | --- | --- | --- | --- | --- |
| 6 | Wizard's Fire | À distância | Fogo | Dano à vida | Sim |
| 7 | Shield | O próprio | Nenhum | Criar escudo | Sim, conforme os pontos |
| 10 | Wizard Rend | Toque | Magia | Paralisia, silêncio e dano aos pontos de magia | Não |
| 12 | Ice Bolt | À distância | Frio | Dano à vida | Sim, conforme os pontos |
| 16 | Fireball | Área à distância | Fogo | Dano à vida | Sim, conforme os pontos |
| 19 | Witch's Curse | Toque | Veneno | Maldição | Não |
| 20 | Wyvern's Sting | À distância | Veneno | Envenenamento | Não |
| 22 | Force Bolt | À distância | Choque | Dano à vida e paralisia | Não |
| 26 | Ice Storm | Área à distância | Frio | Dano à vida | Não |
| 27 | Force Wall | O próprio | Nenhum | Criar escudo | Não |
| 32 | Far Silence | À distância | Magia | Silêncio | Não |
| 36 | Spell Shield | O próprio | Nenhum | Resistência a magia | Sim, conforme os pontos |
| 40 | Toxic Cloud | À distância | Veneno | Dano à vida e à fadiga | Não |
| 42 | Medusa's Gaze | À distância | Magia | Paralisia | Não |
| 43 | Spell Drain | À distância | Magia | Dano aos pontos de magia | Não |
| 44 | Shalidor's Mirror | O próprio | Nenhum | Reflexão de magia | Não |

**Certeza dos vínculos:** identificador, nome e números de efeito são leitura direta. Os nomes dos efeitos vêm da ordem da lista do executável. O significado dos números de alvo e elemento foi associado pela documentação secundária; para o alvo 0, o código confirma que a magia é aplicada no próprio conjurador.

A última coluna não é dado: resulta da interpretação a seguir.

## Interpretação estática do código

### Criação: nenhuma magia é atribuída

1. O encontro lê o id e o nível da tabela e cria o humano da classe 0, Mage (`0x1A4EE`, `0x1A56D`).
2. O registro do inimigo é zerado, e só os oito primeiros bytes do modelo são copiados (`0x14E6F`).
3. O caminho sorteia a inteligência, calcula pontos de magia e gera equipamento. Não foi encontrada gravação de lista de magias.

As criaturas têm um campo próprio para suas magias. O ramo dos humanos não o consulta: usa diretamente a lista fixa.

### Lançamento: a escolha acontece na hora

A rotina `0x1FA2` faz o seguinte:

1. Exige o sinal de conjurador na classe e um mínimo de `200 / (nível + 1)` pontos.
2. Sorteia uma posição entre as 16 da lista.
3. Calcula `custo do registro / (nível + 1)`. Se couber nos pontos atuais, aceita; se não, sorteia de novo.
4. Quando a magia é lançada, o custo é descontado (`0x1EF4`).

A **classe** define se o humano conjura e quantos pontos tem, mas não filtra a lista. O **nível** também não filtra a lista: atua no custo e no mínimo exigido.

A rotina não avalia a utilidade da magia. O jogo pode sortear uma defesa ou um ataque pela mesma regra.

### O valor bruto 2

| Uso | Valor aplicado |
| --- | --- |
| Gravado no inimigo | 2, sem ajuste |
| Mínimo de pontos, custo e nível do conjurador na magia | 3 (nível + 1) |
| Ficha do **jogador** | mostra nível + 1 (`0x1281D`) |

O campo é contado a partir de zero. O valor bruto 2 corresponde, portanto, ao que a ficha do jogador apresentaria como nível 3. Essa equivalência é entre contagens; não foi localizada uma tela que mostre o nível do inimigo ao jogador.

A regra de armadura, tratada em [outra conferência](SPELLSWORD_FAMILIA_LTR_CHN.md), usa o valor bruto 2 sem somar 1. As duas leituras não se contradizem: são rotinas diferentes.

### Por que no máximo cinco

Os pontos iniciais do Mage são o dobro da inteligência em escala de 0 a 100. A inteligência parte da raça e recebe um sorteio de 0 a 20. A raça do Mage do piloto não é conhecida.

| Inteligência-base da raça | Pontos iniciais possíveis | Magias que podem caber |
| --- | --- | --- |
| 30 | 60 a 100 | Wizard's Fire, Shield |
| 40 | 80 a 120 | As anteriores e Fireball |
| 50 | 100 a 140 | As anteriores, Ice Bolt e Spell Shield |

- Cada linha mostra o máximo do grupo. Um indivíduo com poucos pontos pode ter menos opções.
- O mínimo exigido no nível bruto 2 é 66. Com 60 a 64 pontos, o Mage não lança magia.
- Cada lançamento reduz os pontos e pode estreitar as opções.
- Os valores são limites aritméticos do código. **Não são frequências nem probabilidades observadas.**

## Comportamento do OpenTESArena

Consulta ao commit `db340fcd27dd`:

- A estrutura `SpellData` descreve os mesmos 85 bytes, incluindo alvo, elemento, efeitos, custo e nome. Ela serviu para interpretar os campos.
- Nos arquivos consultados, o inimigo tem somente comportamento de ataque corpo a corpo. Não foi encontrada escolha de magia por humanos nem a lista de `0x41C59`.

O OpenTESArena, portanto, não confirma nem contradiz a regra de escolha.

## Documentação secundária

Wiki UESP, cópias locais em `doc/wiki/` do repositório principal, não versionadas:

- *The Known Spellbook* confirma nomes, custos, alvos e efeitos gerais das 16 magias.
- *Arena Classes* informa pontos de magia iguais a duas vezes a inteligência para o Mage, o mesmo multiplicador lido no executável.
- *Arena Monsters*, p.26, diz que inimigos humanos têm as habilidades de sua raça e classe. Não lista as magias.

Há uma diferença pontual: o registro de Wizard's Fire traz 6 em um parâmetro que a wiki descreve como 5. Os números brutos estão no manifesto, sem interpretação de dano.

## Pontos que exigem observação no original

1. Quais magias um Mage inimigo lança de fato e em que ordem.
2. Se as magias de defesa têm efeito perceptível no inimigo.
3. Como se comportam as magias de toque quando lançadas à distância.

## O que permanece desconhecido no piloto

- Raça, gênero, inteligência e pontos do indivíduo. O registro do piloto guarda somente quantidade, id, nível e posição.
- A magia de cada lançamento, já que ela não é definida na criação.
- Se ele chegaria a conjurar antes de entrar em combate corpo a corpo.

Outros caminhos de criação, itens mágicos e fontes de recuperação de pontos não foram investigados. Os arquivos de partidas salvas desta instalação são iguais ao modelo; outra instalação ou um arquivo modificado pode diferir.

## Pesquisa e adaptação

Este documento descreve o original em tempo real. **Não define** quais magias o Mage terá no combate por turnos, nem valores, custos ou ordem de uso.

Ficam para decisão do responsável:

1. Se o Mage usará a lista completa, só as cinco possíveis no nível do piloto ou um conjunto próprio.
2. Se a escolha será sorteada a cada ação, como no original, ou definida por outra regra.

Nenhum cadastro ou implementação está autorizado por esta pesquisa.

## Verificação

O ACD.EXE descompactado usado está em `tmp/warrior/exe-unpacked.bin` do repositório principal. Para reconferir os trechos, a partir da raiz desta branch:

```powershell
node -e "const f=require('fs'),x=f.readFileSync(process.argv[1]),r=JSON.parse(f.readFileSync('doc/evidencias/mage-magias-original.json'));const bad=r.executable.filter(e=>x.subarray(Number(e.at),Number(e.at)+e.hex.length/2).toString('hex')!==e.hex);console.log(r.executable.length+' trechos, '+bad.length+' divergentes')" "D:\RPG Maker MV\Projects\Arena\tmp\warrior\exe-unpacked.bin"
```

A instalação original foi apenas lida. Nenhuma imagem foi gerada e nenhum teste do jogo foi executado. Os testes manuais continuam adiados; isto não é aprovação visual ou funcional.
