# Consolidação das pesquisas do Mage

23/12/2026. Reúne sete pesquisas em uma leitura única, sem investigação nova. Os documentos originais foram incorporados sem alteração e continuam sendo a fonte dos detalhes.

Este documento descreve o jogo original. **Não define regras, valores nem magias do remake.** O manifesto está em [consolidacao-pesquisas-mage.json](consolidacao-pesquisas-mage.json).

## Resumo

- **Nada foi observado no original.** As conclusões de comportamento são leitura estática do executável.
- **Dúvidas antigas:** 4 respondidas pela leitura do código, 1 resolvida por decisão do projeto, 6 respondidas em parte e 10 abertas.
- **Só três lacunas** impediriam uma decisão futura, e cada uma depende do que o projeto quiser fazer.
- **Arte do Mage:** conjunto masculino aprovado visualmente, incluindo a queda. Isso não é aprovação funcional.
- **Integração funcional:** iniciada pelo Codex, não concluída.

## Pesquisas reunidas

| Pesquisa | Manifesto | Branch de origem | Commit |
| --- | --- | --- | --- |
| [Arma](../SPELLSWORD_ARMA_ORIGINAL.md) | [spellsword-arma-camadas.json](../evidencias/spellsword-arma-camadas.json) | `feature/opcional-hammerfell39-spellsword-arma` | `97e21e4` |
| [Escudo](../HUMANOS_ESCUDO_ORIGINAL.md) | [humanos-escudo-camadas.json](../evidencias/humanos-escudo-camadas.json) | `feature/opcional-hammerfell39-spellsword-arma` | `97e21e4` |
| [Magias](../MAGE_MAGIAS_ORIGINAL.md) | [mage-magias-original.json](../evidencias/mage-magias-original.json) | `feature/opcional-hammerfell39-mage-magias` | `b64ea7c` |
| [Recuperação](../MAGE_RECUPERACAO_MAGIA_ORIGINAL.md) | [mage-recuperacao-magia.json](../evidencias/mage-recuperacao-magia.json) | `feature/opcional-hammerfell39-mage-recuperacao-magia` | `9467eb2` |
| [Defesas](../MAGE_MAGIAS_DEFENSIVAS_ORIGINAL.md) | [mage-magias-defensivas.json](../evidencias/mage-magias-defensivas.json) | `feature/opcional-hammerfell39-mage-magias-defensivas` | `adb86c5` |
| [Dano mágico](../MAGE_DANO_MAGICO_ORIGINAL.md) | [mage-dano-magico.json](../evidencias/mage-dano-magico.json) | `feature/opcional-hammerfell39-mage-dano-magico` | `e057d53` |
| [Defesas no save](../MAGE_DEFESAS_SAVE_ORIGINAL.md) | [mage-defesas-save.json](../evidencias/mage-defesas-save.json) | `feature/opcional-hammerfell39-mage-defesas-save` | `3249656` |

As pesquisas [Mage](../MAGE_HAMMERFELL39_PESQUISA.md), [Estados](../MAGE_ESTADOS_ATAQUE_CONJURACAO.md), [Dano e derrota](../HUMANOS_DANO_DERROTA_ORIGINAL.md), [Couro ou malha](../SPELLSWORD_FAMILIA_LTR_CHN.md) já estavam no develop.

## Conclusões por nível de evidência

| Tema | Existe nos arquivos | Leitura estática | Fonte |
| --- | --- | --- | --- |
| **Equipamento** | Mage tem lista com cajado, adaga e broquel. Spellsword não tem lista restrita de armas e pode usar três escudos | O broquel do Mage só cabe com a adaga. O Spellsword sorteia de Shortsword a Short Bow. A arma dele só é desenhada no golpe frontal. O escudo pode estar equipado sem aparecer | [Escudo](../HUMANOS_ESCUDO_ORIGINAL.md), [Arma](../SPELLSWORD_ARMA_ORIGINAL.md) |
| **Magias** | Há uma lista fixa de 16 magias para conjuradores humanos | Nenhuma é atribuída na criação; o sorteio ocorre a cada lançamento. No nível bruto 2 e com os pontos iniciais, cabem no máximo cinco | [Magias](../MAGE_MAGIAS_ORIGINAL.md) |
| **Recuperação** | Nenhum registro de magia combina Heal ou Transfer com pontos de magia | Recuperação espontânea não encontrada nos caminhos examinados. Um encontro novo cria outro indivíduo | [Recuperação](../MAGE_RECUPERACAO_MAGIA_ORIGINAL.md) |
| **Shield** | Registro com alvo 0 e parâmetros 15 e 5 | Aplica-se ao próprio Mage, com 15 de base e 5 por nível. Absorve dano de magia até esgotar. No golpe de arma do jogador, a consulta à reserva não foi encontrada | [Defesas](../MAGE_MAGIAS_DEFENSIVAS_ORIGINAL.md) |
| **Spell Shield** | Registro com alvo 0 e chance com parâmetros 50 e 2 | Aplica-se ao próprio Mage, com chance de 50 mais 2 por nível. Pode anular uma magia hostil inteira e termina por contagem de minutos do jogo | [Defesas](../MAGE_MAGIAS_DEFENSIVAS_ORIGINAL.md) |
| **Dano mágico** | Há explosões e projéteis próprios por elemento | Aparece o efeito da magia, sem o sangue do golpe de arma. Interrupção da ação não encontrada | [Dano mágico](../MAGE_DANO_MAGICO_ORIGINAL.md) |
| **Defesas no save** | O save termina com um bloco de 288 bytes | A tabela de tempos tem 576 bytes e só metade é gravada. Shield volta inteiro. Spell Shield só volta completo da 1ª à 3ª vaga; nas demais, volta o sinal sem chance nem contador | [Defesas no save](../MAGE_DEFESAS_SAVE_ORIGINAL.md) |

- **Observado no original:** nada.
- **Outra implementação:** nos trechos consultados, o OpenTESArena não confirma nem contradiz a escolha de magias, a recuperação, as defesas ou o dano mágico. Ele descreve a mesma divisão do save, mas marca o bloco final como desconhecido.
- **Adaptação do projeto:** gesto de conjuração, reação ao dano, queda e cajado em repouso. O estado de cada asset está no [catálogo](CATALOGO_HUMANOS_MAGE_SPELLSWORD.md#5-adaptações-e-arte-do-projeto).

## Limitações importantes

- **Sem observação no original.** Todas as conclusões de comportamento vêm da leitura do executável. As condições de sorteio não são frequências medidas.
- **"Até cinco magias" é condicional.** Vale para nível bruto 2 e pontos iniciais. Os pontos dependem da raça e da inteligência, desconhecidas no piloto. Alguns indivíduos têm menos opções, e com menos de 66 pontos não lançam nenhuma.
- **"Sem recuperação" tem alcance limitado.** A busca cobriu gravações diretas no campo de pontos. Um acesso por endereço calculado poderia escapar.
- **Gravado não significa funcionando.** Da 4ª à 8ª vaga, o sinal de Spell Shield volta ligado. Com o jogo recém-aberto, a chance e o contador estão em zero e ele termina no minuto seguinte. Na mesma sessão, usa valores que estavam na memória.
- **Ausência encontrada não é prova universal.** Vale para interrupção, escudo visível, uso de MAGSPL e recuperação, sempre nos caminhos examinados.

## Dúvidas antigas

### Respondidas por leitura estática

A resposta encerra a dúvida documental, mas não substitui a observação no jogo.

| Dúvida | Situação atual | Origem | Resposta |
| --- | --- | --- | --- |
| O dano por magia mostra sangue? | Não encontrado; aparece o efeito da própria magia | [Dano e derrota](../HUMANOS_DANO_DERROTA_ORIGINAL.md) | [Dano mágico](../MAGE_DANO_MAGICO_ORIGINAL.md) |
| De onde sai a arma do Spellsword? | Sorteio entre os ids 2 e 16 na criação | [Couro ou malha](../SPELLSWORD_FAMILIA_LTR_CHN.md) | [Arma](../SPELLSWORD_ARMA_ORIGINAL.md) |
| O escudo equipado aparece? | MAG não tem camada; LTR e CHN a preparam, mas o desenho é pulado | [Arma](../SPELLSWORD_ARMA_ORIGINAL.md) | [Escudo](../HUMANOS_ESCUDO_ORIGINAL.md) |
| O Mage recebe magias na criação? | Nenhuma atribuição encontrada; a escolha é feita ao lançar | [Mage](../MAGE_HAMMERFELL39_PESQUISA.md), [Estados](../MAGE_ESTADOS_ATAQUE_CONJURACAO.md) | [Magias](../MAGE_MAGIAS_ORIGINAL.md) |

### Resolvida por decisão do projeto

| Dúvida | Situação atual | Origem | Resposta |
| --- | --- | --- | --- |
| Pose, quadros e referência do gesto de conjuração | Quatro quadros, com MAGSPL só como referência de movimento; aprovação visual dada | [Estados](../MAGE_ESTADOS_ATAQUE_CONJURACAO.md) | [Catálogo](CATALOGO_HUMANOS_MAGE_SPELLSWORD.md#5-adaptações-e-arte-do-projeto) |

### Parcialmente respondidas

| Dúvida | Situação atual | Origem | Resposta |
| --- | --- | --- | --- |
| Quais magias o Mage do piloto lança? | O conjunto possível é conhecido; as lançadas por ele, não | [Mage](../MAGE_HAMMERFELL39_PESQUISA.md) | [Magias](../MAGE_MAGIAS_ORIGINAL.md), [Recuperação](../MAGE_RECUPERACAO_MAGIA_ORIGINAL.md) |
| O Mage recupera pontos? | Não encontrado por tempo, movimento, descanso ou save. Itens mágicos e efeitos do jogador não foram examinados | [Magias](../MAGE_MAGIAS_ORIGINAL.md) | [Recuperação](../MAGE_RECUPERACAO_MAGIA_ORIGINAL.md) |
| As defesas funcionam no inimigo? | São aplicadas e consultadas no código; o que o jogador percebe não foi visto | [Magias](../MAGE_MAGIAS_ORIGINAL.md) | [Defesas](../MAGE_MAGIAS_DEFENSIVAS_ORIGINAL.md) |
| O Spell Shield é preservado no save? | Depende da vaga ocupada; o resultado após carregar não foi observado | [Defesas](../MAGE_MAGIAS_DEFENSIVAS_ORIGINAL.md) | [Defesas no save](../MAGE_DEFESAS_SAVE_ORIGINAL.md) |
| O que acontece ao trocar de cenário? | Há rotina que remove inimigos; o momento da chamada não foi rastreado | [Recuperação](../MAGE_RECUPERACAO_MAGIA_ORIGINAL.md) | [Recuperação](../MAGE_RECUPERACAO_MAGIA_ORIGINAL.md) |
| O dano interrompe a ação? | Não encontrado para perda de vida; dano combinado com paralisia ou silêncio não foi analisado | [Dano mágico](../MAGE_DANO_MAGICO_ORIGINAL.md) | [Dano mágico](../MAGE_DANO_MAGICO_ORIGINAL.md) |

### Abertas

| Dúvida | Situação atual | Origem | Resposta |
| --- | --- | --- | --- |
| MAGSPL era usado em algum caminho? | Nenhum uso encontrado; endereço indireto não pode ser excluído | [Estados](../MAGE_ESTADOS_ATAQUE_CONJURACAO.md) | — |
| Raça, gênero, inteligência, arma, escudo e família de cada indivíduo do piloto | O registro não guarda esses dados | [Magias](../MAGE_MAGIAS_ORIGINAL.md), [Arma](../SPELLSWORD_ARMA_ORIGINAL.md), [Escudo](../HUMANOS_ESCUDO_ORIGINAL.md) | — |
| Vaga ocupada pelo Mage em cada encontro | Depende da ordem de criação e das vagas livres | [Defesas no save](../MAGE_DEFESAS_SAVE_ORIGINAL.md) | — |
| Magias de toque lançadas à distância | Não examinado | [Magias](../MAGE_MAGIAS_ORIGINAL.md) | — |
| Force Wall, Shalidor's Mirror e demais efeitos da lista | Os resultados de Shield e Spell Shield não se estendem a eles | [Defesas](../MAGE_MAGIAS_DEFENSIVAS_ORIGINAL.md) | — |
| Perda ou troca de arma em combate | Não examinado | [Estados](../MAGE_ESTADOS_ATAQUE_CONJURACAO.md), [Arma](../SPELLSWORD_ARMA_ORIGINAL.md) | — |
| Sons do dano mágico e da queda | Sons localizados só por número ou não investigados | [Dano mágico](../MAGE_DANO_MAGICO_ORIGINAL.md), [Dano e derrota](../HUMANOS_DANO_DERROTA_ORIGINAL.md) | — |
| Condições da desistência do humano | Não foram seguidas; sem indício de que valham para o piloto | [Dano e derrota](../HUMANOS_DANO_DERROTA_ORIGINAL.md) | — |
| Intenção dos desvios encontrados | Não se sabe se o corte da tabela, o salto do escudo e o Shield ignorado por armas são propositais | [Defesas no save](../MAGE_DEFESAS_SAVE_ORIGINAL.md), [Escudo](../HUMANOS_ESCUDO_ORIGINAL.md), [Defesas](../MAGE_MAGIAS_DEFENSIVAS_ORIGINAL.md) | — |
| Confirmação no jogo original | Nenhum comportamento de Mage ou Spellsword foi observado no DOS | [Mage](../MAGE_HAMMERFELL39_PESQUISA.md), [Couro ou malha](../SPELLSWORD_FAMILIA_LTR_CHN.md) | — |

A maioria das dúvidas abertas não precisa virar tarefa.

## Lacunas que impediriam uma decisão

| Se a decisão for | O que falta | O que resolveria |
| --- | --- | --- |
| Produzir o Spellsword em couro ou animar a versão em malha | LTR tem 1 quadro decodificado de 72, e CHN tem 14 de 72 | Extração focal de LTR e CHN |
| Afirmar que um comportamento visível é fiel ao original | Conjuração parada, escudo oculto, defesas e efeitos de magia nunca foram vistos em jogo | Uma sessão controlada no DOS, com roteiro único |
| Reproduzir números ou efeitos originais das magias | Só Shield e Spell Shield foram seguidas até o efeito; faltam as de dano e as outras da lista | Pesquisa das magias que forem escolhidas |

Nenhuma dessas pesquisas foi iniciada. Fora desses casos, não identifiquei lacuna de pesquisa que impeça decidir a adaptação.

## Decisões que cabem ao responsável

Estes pontos dependem de escolha, não de mais pesquisa:

- Regra de escolha: lista completa, as cinco possíveis no nível do piloto ou conjunto próprio.
- Recuperação de pontos do Mage no combate por turnos.
- Efeito de Shield contra golpes de arma no remake.
- Pose de reação quando o dano for absorvido ou anulado.
- Aparência do Spellsword: só malha ou também couro.
- Tratamento de corpo sem loot e de itens de quest no reset.

## Estado da integração funcional

Consulta de 23/12/2026: a branch `feature/integracao-hammerfell39-mage` do Codex existe só localmente, no commit `1519640`. Ele reúne os assets aprovados, sem cadastro nem mudança de runtime. O estado pode avançar depois desta data; confira a entrega do Codex antes de considerá-la concluída.
