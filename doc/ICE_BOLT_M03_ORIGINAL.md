# Ice Bolt no Lobo da Neve e no Golem de Gelo — original e adaptação

## Revisão de integração — escopo e reprodução

Base da integração: develop `74a6bbf68ea7cd98d4d70aea96e107ae627d83d0`. Origem fixada: `claude/project-thread-0exszr`, **6e3e25b7d3ef59a35f5e849a19b9b2281046cf70**; apenas seus três arquivos foram incorporados por cherry-pick, sem outras pesquisas da branch. O texto datado abaixo é o registro autoral preservado.

Reprodução independente do auxiliar: **28trechos/0divergências**, hashes do ACD.EXE instalado, binário já descompactado e SPELLSG.65 conferidos. Registro12/85bytes/offset0x3FC também comparado por hash e hex; alvo2/elemento1/custo367 relidos. Os quatro PDFs locais têm os hashes registrados pelo autor; foram consultadas somente as páginas indicadas de Monsters, Known Spellbook e Labyrinthian. [Conferência e limites](evidencias/ice-bolt-text0-integracao/revisao.json), [stdout do auxiliar](evidencias/ice-bolt-text0-integracao/reproducao.txt). Não houve extração nova, descompactação, execução do original ou navegador. A menção genérica ao Player’s Guide e a afirmação sobre a cópia local de OpenTESArena foram preservadas como registros do autor; não foram reproduzidas independentemente nesta revisão. Não são usadas como prova de comportamento original.

**O que foi confirmado diretamente:** os bytes/associações cadastrais do Lobo da Neve (1magia/ID12 Ice Bolt) e do Golem de Gelo (0magias/valorFF na tabela), aplicáveis ao ACD.EXE1.07 dos hashes abaixo. **O que continua leitura estática:** caminho de criação/uso, nível bruto+1=5, ausência de desconto de Mana encontrado nesse ramo, condições de lançamento e cálculo de dano. Igualdade dos bytes não valida integralmente essas interpretações nem exclui todos os caminhos/escritas possíveis do executável. Concordância com a wiki também não é observação independente de gameplay. Offsets de campos como `[+366]`, `[+367]` e `[+41A]` na pesquisa são hexadecimais.

**O que permanece atribuição secundária ou hipótese:** wiki descreve o Lobo como nível6; a divergência com5 pela interpretação do lançamento permanece aberta. Identificações dos sinais como invisibilidade/Silence continuam hipóteses. O vínculo estático de ICE.CFA foi posteriormente delimitado na [pesquisa de efeitos](ICE_BOLT_EFEITO_VISUAL_ORIGINAL.md); sua apresentação em execução permanece não observada. A cadência, alcance prático, reação do jogador e comportamento em execução não foram observados. `rand%22` não determina chance por turno. Zero no cadastro do Golem não é uma auditoria universal de qualquer efeito/mecanismo possível em outras versões.

**Correção dos resumos:** Ice Bolt pertence ao cadastro do **Lobo da Neve**, não ao Golem de Gelo desta versão. Guias que mencionam poderes dos golems genericamente e a presença de ICE.CFA não demonstram essa habilidade no Golem de Gelo. O documento antigo do Golem já citava ausência de ataque à distância; os resumos que agrupavam “Ice Bolt e regras do Golem” foram desambiguados, sem inventar uma atribuição categórica anterior inexistente. Hipóteses e registros históricos abaixo são preservados, com esta ressalva vigente.

ICE-F01/02 continuam **backlog futuro**, sem autorização de implementação ou início de MQ03. Não foram alterados o exemplar técnico físico do Lobo/Golem, magias, efeitos, custos, Mana, ações, animações, drops ou IA.


01/01/2027. Branch `claude/project-thread-0exszr`, base `1cf977bdd20606cbafc0553613ac3503f9f3c957` (origin/develop). Entrega somente documental: nenhum dado, mapa, plugin ou imagem do jogo foi alterado.

**Conclusão**

- **Lobo da Neve:** o executável cadastra exatamente uma magia, a de número 12, que é **Ice Bolt** em `SPELLSG.65`.
- **Golem de Gelo:** o executável cadastra **zero magias**. A rotina de lançamento termina antes de sortear ou criar projétil. A wiki local concorda: ele não tem ataque à distância.
- Atribuir Ice Bolt ao Golem de Gelo seria criação do projeto, não fidelidade ao original.

O cadastro é dado direto do executável. As condições de uso são leitura estática do código. Nada foi observado no jogo em execução.

## Por que este recorte ainda estava aberto

O [inventário](referencias/INVENTARIO_EXTRACOES_ORIGINAIS.md) e a [consolidação do Mage](referencias/CONSOLIDACAO_PESQUISAS_MAGE.md) cobrem as magias de **humanos**. A [pesquisa de magias do Mage](MAGE_MAGIAS_ORIGINAL.md) registrou que criaturas têm um campo próprio, sem examiná-lo. Os documentos do [Lobo da Neve](LOBO_DA_NEVE_M03.md) e do [Golem de Gelo](GOLEM_DE_GELO_M03.md) usam a wiki para as habilidades.

Foram reaproveitados o registro da magia, o sorteio, o lançamento e a aplicação do dano já documentados para o Mage. É novo aqui o caminho das criaturas.

## Quadro por nível de evidência

| Afirmação | Lobo da Neve | Golem de Gelo | Nível |
| --- | --- | --- | --- |
| Índice e número interno | 4 e 5 | 16 e 17 | Dado e leitura de código |
| Magias cadastradas | 1: Ice Bolt | 0 | Dado, com ponto de uso lido no código |
| Lança magia à distância | Sim, sob condições | Não, por este caminho | Leitura estática |
| Gasta pontos de magia | Nenhum gasto encontrado | Não se aplica | Leitura estática |
| Nível usado na magia | 5 | Não se aplica | Leitura estática; a wiki diz 6 |
| Sinal `0x0008` | Presente | Presente | Dado; "resistência ao frio" é interpretação |
| Cadência percebida pelo jogador | Desconhecida | Não se aplica | Exige observação |

## Evidência direta dos arquivos

Trechos, bytes e hashes em [evidencias.json](evidencias/ice-bolt-m03/evidencias.json). Endereços referem-se ao ACD.EXE descompactado.

| Arquivo | SHA-256 |
| --- | --- |
| `ACD.EXE` (1.07) | `40dfed48a66154feeda2dc33b9549570b4392874750101f264e7de25ece98a7d` |
| `ACD.EXE` descompactado | `8999c88aef7a55c7d45b0da7383457b2d81e1824509036a8f9032be80ae981ca` |
| `SPELLSG.65` | `25f50131451eb406ef7222a1839da9e1ba3326db17370a1ea2cfabd7052db364` |

**Registro de Ice Bolt** (número 12, posição `0x3FC` de `SPELLSG.65`): alvo 2, elemento 1, custo bruto 367, dano base de 5 a 35 e dano por nível de 1 a 5. Os nomes "um alvo à distância" e "frio" vêm da associação com a documentação secundária.

**Tabelas das criaturas de índice 14 a 22:** quantidade em `0x3E7BA`, magia em `0x3E7C4`. Na posição do Golem de Gelo os valores são `00` e `FF`.

**Nível bruto** (`0x3E66A`): 4 para o Lobo da Neve e 14 para o Golem de Gelo.

## Interpretação estática do código

### Cadastro na criação

1. A criação zera o registro, grava o número da criatura em `[+4]` e liga o sinal de criatura (`0x1A656`).
2. Toda criatura começa com quantidade de magias zero em `[+366]` (`0x1A766`).
3. Para o índice 4, o código grava quantidade 1 e magia `0x0C` (`0x1A76C`). Esse é o Lobo da Neve.
4. A partir do índice 14, quantidade e magia vêm das tabelas (`0x1A7BD`). Para o Golem de Gelo, a quantidade continua zero.

As únicas gravações diretas encontradas em `[+366]` estão nessa rotina e na do Jagar Tharn. Um endereço calculado de outra forma não pode ser excluído por completo.

**Contraprova:** a mesma leitura devolve Spell Drain para o Ghost, Fireball para Hell Hound, Wraith e Vampire, Medusa's Gaze para a Medusa e Lightning para o Lich. Tudo compatível com a wiki. O Golem de Ferro também tem zero, e a wiki diz que ele não ataca à distância.

### Condições de lançamento

Para lançar, o Lobo da Neve precisa passar por esta sequência:

1. Não seguir para o golpe de perto. A separação usa uma distância aproximada com limite `0xAA`, entre outros testes (`0x1E13`).
2. Passar pela porta `0x1CEE`, que barra a maioria das criaturas conforme dois sinais do jogador. As exceções são Fire Daemon, Ghost, Wraith, Lich, Vampire e Jagar Tharn, justamente as que a wiki descreve como capazes de ver invisíveis. Por isso, **é provável** que a porta trate da invisibilidade do jogador; o Lobo da Neve não está entre as exceções.
3. Não ter o sinal `0x200` ativo. Pela ordem das rotinas de efeito, é provavelmente Silence.
4. Ter ao menos uma magia cadastrada. **O Golem de Gelo para aqui.**
5. Ter linha de visada.
6. Obter zero em `rand % 22` (`0x1F43`).

Depois disso, o código sorteia uma posição da lista própria da criatura. Como o Lobo da Neve só tem uma, o resultado é sempre Ice Bolt.

`rand % 22` é uma condição por avaliação da rotina. O número de avaliações por segundo não foi medido; **não converter em frequência, intervalo ou chance por turno**.

### Custo

O ramo dos humanos confere e desconta pontos de magia. O das criaturas não lê nem altera esse campo (`0x1F43`). Pela leitura, o Lobo da Neve não tem limite de lançamentos por falta de pontos. O custo 367 existe no registro, mas não foi encontrada cobrança sobre a criatura.

### Nível e dano bruto

O lançamento usa nível bruto + 1 (`0x29E35`), ou seja, **5** para o Lobo da Neve. O dano soma o sorteio base a um único sorteio por nível, multiplicado pelos níveis (`0x2D976`).

| Nível do conjurador | Origem | Dano bruto possível |
| ---: | --- | --- |
| 5 | Leitura do executável | 10 a 60 |
| 6 | Wiki | 11 a 65 |

São limites aritméticos **antes** de Shield (`0x2A93F`), reduções do alvo (`0x2A825`) e testes que podem anular a magia. Não são dano observado nem médias. As reduções aplicadas ao jogador não foram detalhadas.

### Quadro visual

Com o sinal de conjuração ativo, a rotina de quadro da criatura retorna sem trocar o quadro (`0x2137`). Não foi encontrada animação própria de conjuração nesse caminho. O golpe começa no quadro 8 (`0x1ECD`).

## Fonte secundária

Wiki UESP, cópias locais em `doc/wiki/`, não versionadas:

- *Monsters*, PDF 18–19: o Lobo da Neve lança Ice Bolt como conjurador de nível 6, em sucessão rápida.
- *Monsters*, PDF 8–9: o Golem de Gelo não tem ataque à distância; resiste ao frio e é vulnerável ao fogo.
- *The Known Spellbook*, PDF 2: Ice Bolt com custo 367 e dano de 5 a 35, mais 1 a 5 por nível. Igual ao registro original.
- *Labyrinthian*, PDF 2, sobre a Fortress of Ice: só os Lobos da Neve são citados como fonte das magias de gelo.

O *Player's Guide*, citado pela própria página *Monsters*, diz que cada um dos três golems tem seus poderes de magia. O texto é genérico e não nomeia magias.

**OpenTESArena:** a cópia local de `ExeData.cpp` não lê as tabelas de magia das criaturas. Não confirma nem contradiz esta leitura.

## Contradições

| Tema | Fonte A | Fonte B | Situação |
| --- | --- | --- | --- |
| Nível do Lobo da Neve | Wiki: 6 | Lançamento: nível bruto 4 + 1 = 5 | A criação também grava 6 em `[+5]`. O Hell Hound repete o padrão: 6 na wiki e em `[+5]`, mas 9 pela conta do lançamento. O Ghost também: 5 e 10. **Hipótese:** a wiki usa `[+5]`. Não foi encontrado uso desse valor como nível de magia |
| Magia do Golem de Gelo | *Player's Guide*: golems têm poderes de magia | Executável: zero; wiki: sem ataque à distância | Prevalece zero para esta versão. O Golem de Pedra tem Lightning, o que pode explicar o texto geral (hipótese) |
| Sucessão rápida | Wiki | Código: `rand % 22` por avaliação | Não se contradizem, mas a cadência real segue desconhecida |

## Lacunas

1. Nenhuma observação no DOS: cadência, alcance útil e reação do jogador são desconhecidos.
2. O significado dos dois sinais do jogador na porta `0x1CEE` e do sinal `0x200` é provável, não comprovado.
3. As reduções por atributo, Resist Cold e os testes de salvamento do jogador não foram seguidos.
4. **Histórico da lacuna original (6e3e25b):** `ICE.CFA`, sem dígito, aparece na lista `fire.cfa`, `ice.cfa`, `acid.cfa`, `shock.cfa`, `magic.cfa` (`0x43749`), a mesma ordem dos cinco elementos de magia. Não é o padrão da criatura, `ice@.cfa`. É provável que seja um efeito genérico de frio, mas o uso não foi pesquisado. O arquivo **não** prova magia do golem. **Atualização documental posterior (34d215e):** a [cadeia estática de efeitos](ICE_BOLT_EFEITO_VISUAL_ORIGINAL.md) vincula FX_ID ao projétil e EXP_ID ao impacto; ICE.CFA é carregado no ramo examinado do jogador, não no do Lobo da Neve. ICE@ continua recurso do Golem. A lacuna de vínculo foi delimitada; aparência/tempo/comportamento em execução não foram observados. Não há implementação autorizada por essa conclusão.
5. Vale para o ACD.EXE 1.07 desta instalação. A versão em disquete não foi conferida.

## Backlog futuro — adaptação, sem implementação

Sugestões separadas dos fatos. Nenhuma está aprovada ou autorizada.

| Item | Proposta | Ponto de decisão do responsável |
| --- | --- | --- |
| ICE-F01 | Dar ao Lobo da Neve uma ação Ice Bolt, individual e de frio, ao lado do ataque físico | Dano, ritmo, aviso ao jogador e uso ou não de Mana. Nenhum número original converte diretamente para turnos |
| ICE-F02 | Manter o Golem de Gelo apenas com ataque físico | Se o projeto quiser uma magia nele, registrar como criação própria |

Cuidados para ICE-F01: a ausência de custo no original depende do tempo real e de distância, que não existem no combate por turnos. Usar Ice Bolt sem nenhum limite poderia torná-lo dominante; isso é avaliação de projeto, não fato do original.

## Reprodução

Somente leitura, a partir da raiz desta branch:

```powershell
node tools/check-ice-bolt-m03-original.cjs "D:\RPG Maker MV\Projects\Arena\tmp\warrior\exe-unpacked.bin" "D:\SteamLibrary\steamapps\common\The Elder Scrolls Arena\ARENA\SPELLSG.65"
```

O auxiliar confere os hashes, compara os 28 trechos byte a byte, relê as tabelas e recalcula os limites de dano. Ele comprova os bytes, não a interpretação. A descompactação do executável é reproduzida em memória por `tools/check-ref05-creature-loot-source.cjs`, que confere o mesmo hash.

Resultado em 01/01/2027: 28 trechos conferidos, nenhum divergente. Nenhum teste do jogo foi executado. Os testes manuais continuam adiados; isto não é aprovação visual ou funcional.
