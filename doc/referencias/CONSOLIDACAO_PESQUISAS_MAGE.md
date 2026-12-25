# Consolidação das pesquisas do Mage

23/12/2026. Reúne sete pesquisas em uma leitura única, sem investigação nova. Os documentos originais foram incorporados sem alteração e continuam sendo a fonte dos detalhes.

O núcleo de pesquisa descreve o jogo original e **não define regras, valores nem magias do remake**. A seção final registra separadamente a configuração técnica já ativa do projeto; esta revisão não a modifica. O manifesto está em [consolidacao-pesquisas-mage.json](consolidacao-pesquisas-mage.json).

## Resumo

- **Nada foi observado no original.** As conclusões de comportamento são leitura estática do executável.
- **Dúvidas antigas:** 4 respondidas pela leitura do código, 1 resolvida por decisão do projeto, 6 respondidas em parte e 10 abertas.
- **Duas dependências condicionais de fidelidade** permanecem. A antiga falta de extração CHN/LTR foi resolvida como referência, sem autorizar produção artística; nenhuma nova tarefa é criada.
- **Arte do Mage:** conjunto masculino aprovado visualmente, incluindo a queda. Isso não é aprovação funcional.
- **Integração técnica publicada no Git:** `main f33588f`, sincronizada em `develop 000bb24`. Mage somente no debug/RAM; testes manuais e balanceamento continuam pendentes. A consulta anterior ao merge `1519640` é histórica.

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
| [Alinhamento SWORD/CHN/LTR](../SPELLSWORD_ALINHAMENTO_SWORD.md) | [spellsword-sword-alinhamento.json](../evidencias/spellsword-sword-alinhamento.json) | `feature/opcional-hammerfell39-spellsword-alinhamento` | `248cf16` |

**Proveniência:** origem desta consolidação `feature/opcional-referencia-mage-consolidacao`, `d6e87ad60e44b480bf4a0c320e7930b69464f8b2`; revisão em `feature/integracao-documental-mage-consolidacao`, baseada em `origin/develop 000bb247e20ce8992fc95049620b5b569148ab13`. Os sete documentos autorais e seus sete manifestos detalhados permanecem intactos. Leitura estática registrada pelo autor sobre ARENA CD-ROM V1.07: ACD.EXE SHA-256 `40dfed48a66154feeda2dc33b9549570b4392874750101f264e7de25ece98a7d`, derivado descompactado `8999c88aef7a55c7d45b0da7383457b2d81e1824509036a8f9032be80ae981ca`. Esta integração confere consistência documental; não reproduz a leitura do executável nem observa o DOS.

As pesquisas [Mage](../MAGE_HAMMERFELL39_PESQUISA.md), [Estados](../MAGE_ESTADOS_ATAQUE_CONJURACAO.md), [Dano e derrota](../HUMANOS_DANO_DERROTA_ORIGINAL.md), [Couro ou malha](../SPELLSWORD_FAMILIA_LTR_CHN.md) já estavam no develop.

## Conclusões por nível de evidência

**Referências das camadas atualizadas:** [extração SWORD/AXE/MACE/SHIELD](../HUMANOS_EXTRACAO_CAMADAS.md), origem `f5bb37f`, completa/reproduzível:8 arquivos e36 quadros, prefixos01/11. Isso só demonstra recursos existentes. Equipamento individual, camada selecionada e camada efetivamente desenhada dependem de outras evidências; as conclusões estáticas abaixo não mudaram. Em particular, SWORD é genérica e SHIELD existir/ser selecionada não prova que apareça em jogo. Função e sincronização dos quadros continuam fora do alcance da extração. A pesquisa de alinhamento acrescentada abaixo usa leitura do executável para responder à ordem dos índices e à composição, sem medir tempo ou impacto.

Somente frontal; origens, recortes e irregularidades preservados, sem combinar com corpos ou produzir arte/animação. Esta entrega não resolve as pendências de observação no original nem autoriza implementar propostas.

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

As dúvidas abaixo tratam do **original**, inclusive o indivíduo hipotético que corresponde ao sorteio usado como referência pelo piloto. Não confundem as16 magias originais com os dois comandos provisórios do runtime. Este quadro atualiza as lacunas dos relatórios anteriores por referência, sem apagar seus registros datados.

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
| Quais magias o indivíduo original correspondente ao sorteio do piloto lançaria? | O conjunto possível é conhecido; as lançadas por ele, não | [Mage](../MAGE_HAMMERFELL39_PESQUISA.md) | [Magias](../MAGE_MAGIAS_ORIGINAL.md), [Recuperação](../MAGE_RECUPERACAO_MAGIA_ORIGINAL.md) |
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

**Atualização LTR:** [14 arquivos e72 quadros completos e reproduzíveis](../SPELLSWORD_EXTRACAO_LTR.md), origem `22096f2`. A lacuna de referência foi removida da lista vigente, com o registro anterior preservado em `historicoLacunaExtracaoLTR` e no Git. Mantêm-se cinco vistas, ataque/arco frontais, ausência de quadros próprios de dano/queda e a diferença original das mangas femininas. Isso não autoriza variante em couro ou animação do projeto.

**Registro anterior — CHN:** a [extração CHN](../SPELLSWORD_EXTRACAO_CHN.md), origem `aab9461`, foi reproduzida e integrada como referência completa:14 arquivos e72 quadros. A antiga lacuna parcial de CHN foi superada; o registro anterior permanece no manifesto (`historicoLacunaExtracaoCHN`) e no Git. A atualização LTR registrada acima resolve também sua referência parcial; as limitações de observação permanecem.

| Se a decisão for | O que falta | O que resolveria |
| --- | --- | --- |
| Afirmar que um comportamento visível é fiel ao original | Conjuração parada, escudo oculto, defesas e efeitos de magia nunca foram vistos em jogo | Uma sessão controlada no DOS, com roteiro único |
| Reproduzir números ou efeitos originais das magias | Só Shield e Spell Shield foram seguidas até o efeito; faltam as de dano e as outras da lista | Pesquisa das magias que forem escolhidas |

São necessidades condicionais para eventuais decisões futuras, **não tarefas abertas automaticamente nem bloqueios da integração técnica já publicada**. A consolidação não inicia pesquisas ou implementação.

## Decisões que cabem ao responsável

Estes pontos são escolhas futuras condicionais. Não alteram o exemplar técnico já autorizado nem iniciam tarefas nesta revisão:

- Configuração definitiva de repertório e escolha: avaliar em entrega futura. O piloto já usa Atacar e Dardo de fogo como configuração técnica provisória.
- Regra definitiva de recuperação no combate por turnos; o exemplar técnico atual não recebeu regeneração.
- Efeito de Shield contra golpes de arma no remake.
- Pose de reação quando o dano for absorvido ou anulado.
- Aparência do Spellsword: só malha ou também couro.
- Tratamento de corpo sem loot e de itens de quest no reset.

## Estado da integração funcional

**Estado vigente, conferido no Git e nos dados versionados:** integração técnica em `main f33588faa7e7562a846979a227bc4e8acad8cad2`, com sincronização em `develop 000bb247e20ce8992fc95049620b5b569148ab13`. Feature publicada `feature/integracao-hammerfell39-mage` em `fd1fe0c911b2e4c0ec4f285b67dd0ee6cf23f664`; implementação `0aaa5df4a7750191afcaaa05ce72778063929db7`. Esta revisão documental não muda a versão jogável nem publica novamente no Pages. Fonte operacional: [piloto](../HAMMERFELL_DUNGEON39_PILOTO.md#estado-operacional--mage-masculino-integrado-tecnicamente).

| Item do projeto | Configuração técnica vigente |
| --- | --- |
| Cadastro/origem | Enemy19, Troop20; `hammerfell39.sample.8.1`; MIF(59,28), Map026(15,87). O id original24 não é o Enemy19 do runtime |
| Atributos provisórios | Vida40, Mana24, ATQ10, DEF5, MAG4, MDF3, AGI8, SOR5; acerto90%. Base física Warrior/Orc técnico; Mana24 permite quatro usos e MAG4 é escolha técnica |
| Ações provisórias | Skill1 `Atacar`, cajado visual, custo0; skill10 `Dardo de fogo`, Mana6. Ambas com condição sempre/rating5; seleção, restrição e custo nativos. O id10 do projeto não é o id10 da lista original |
| Limite de fidelidade | Não é conversão da lista de16, de seus sorteios/custos ou dos números originais. Shield, Spell Shield, recuperação especial e nova IA não foram implementados |
| Recompensas/fluxo | EXP0, ouro0, tabela técnica vazia; recibos por origem e coleta automática. Sem configuração de campanha para o Mage |
| Acesso | Título → Testes / Debug → Campanha e mapas → Hammerfell · dungeon39 opcional (RAM). Sessão descartável, salvar/carregar somente em RAM, slots normais bloqueados; sem campanha ou mapa mundial |
| Aprovação e pendências | Sete entregas visuais aprovadas, incluindo a queda `aa07867`. Integração verificada automaticamente em fixtures controladas; teste manual funcional e balanceamento adiados |

**Adaptações futuras preservadas:** [backlog HUM-F](../HUMANOS_DANO_DERROTA_ORIGINAL.md). Corpo próprio no mapa, loot no corpo, coleta parcial, persistência e reset especial não foram implementados. O tratamento de corpo originalmente sem loot e a preservação de itens de quest no reset continuam sem decisão. Não estender automaticamente o gesto do Mage ao Spellsword. Spellsword v02 e `review/hammerfell39-visuais-combinados` continuam separados.

**Consulta histórica preservada:** em23/12/2026, a consolidação autoral consultou a branch local em `1519640`, que naquele ponto só reunia os assets. Essa fotografia foi superada pelos commits acima e não descreve o estado atual. A mesma distinção consta nos manifestos JSON.

## Verificação desta integração documental

Foram conferidos escopo do diff, estrutura JSON, links internos, referências fixadas no Git, coerência entre os três índices e a configuração técnica existente. Não houve nova leitura da instalação, extração, teste funcional ou acesso a saves. As contagens locais e os455 hashes do inventário são resultados registrados pelo autor, sem nova medição. Evidência focal em [revisao-consolidacao-mage.json](../evidencias/revisao-consolidacao-mage.json). As limitações de observação, extração e interpretação permanecem; M02 e balanceamento não foram encerrados.

## Atualização documental — alinhamento SWORD/CHN/LTR

Origem `248cf16c623e165d14689d842e6df37dd8429ea8`; revisão em `feature/integracao-spellsword-alinhamento-docs`, base `origin/develop 6402a26f39ff3b7881f2f2db6e516eda17445425`. O índice passa de sete para **oito pesquisas reunidas**; relatórios e manifestos anteriores preservados. [Relatório](../SPELLSWORD_ALINHAMENTO_SWORD.md) e [verificação](../evidencias/revisao-alinhamento-spellsword.json).

Pela interpretação estática registrada, corpo e espada usam o mesmo índice, e SWORD é desenhada depois do corpo. `dx=Xs-Xc+4` e `dy=(Ys+Hs)-(Yc+Hc)+14` separam centros/bases antes da projeção; o caminho é igual em CHN/LTR. No masculino os deslocamentos coincidem; no feminino a diferença vem dos cabeçalhos. Foram conferidos hashes das fontes,16 trechos registrados,6 recursos e4 linhas aritméticas, sem nova desmontagem, composição ou execução. Essa conferência não converte os significados atribuídos ao código em observação de gameplay. A afirmação sobre o OpenTESArena em `db340fcd…` continua registrada pelo autor, sem reprodução independente nesta revisão.

Aparência no DOS, motivo dos ajustes, efeito do deslocamento feminino, duração/impacto, escala efetiva e uso de espelhamento permanecem sem confirmação visual. Não estender a AXE/MACE/SHIELD ou à câmera lateral do projeto. Nenhuma nova tarefa ou adaptação é criada por essa limitação. Mage continua apenas no debug/RAM; corpos/loot futuros, Spellsword v02 e demais propostas visuais permanecem separados. Testes manuais e M02-BAL adiados; Pages permanece congelado em `mq02-test-42bd59e`.
