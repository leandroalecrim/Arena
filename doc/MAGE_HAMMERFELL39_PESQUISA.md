# Hammerfell · dungeon 39 — pesquisa do inimigo Mage

**Consolidação documental vigente:** [sete pesquisas, catálogo e inventário](referencias/CONSOLIDACAO_PESQUISAS_MAGE.md) atualizam as dúvidas históricas sobre arma/escudo, repertório, recuperação, defesas, dano mágico e save. Resultados estáticos registrados pelo autor, sem observação de gameplay no original; não são regras do piloto. Mage tecnicamente integrado em `main f33588f`/`develop 000bb24`, somente debug/RAM; teste manual e balanceamento pendentes. Corpos/loot e reset permanecem no backlog futuro.

**Atualização posterior — integração técnica:** queda `aa07867` aprovada explicitamente pelo responsável, completando as sete aprovações. Assets anteriores intactos; Mage disponível exclusivamente no piloto RAM (Enemy19/Troop20). Estado, parâmetros, testes e limites em [HAMMERFELL_DUNGEON39_PILOTO.md](HAMMERFELL_DUNGEON39_PILOTO.md#estado-operacional--mage-masculino-integrado-tecnicamente). Os estados de candidata e escopos das entregas abaixo são registros históricos, sem reescrita de geração/exportação. Avaliação manual funcional e balanceamento seguem adiados.

22/12/2026. Pesquisa autoral da branch `feature/opcional-hammerfell39-mage-pesquisa`, continuação de `claude/project-thread-ro3702` (preservada em `7ec8aa6`), origem `5664fde03cf5bf9334fd175becf820e4d3b22363` (origin/develop). **A pesquisa e sua integração foram documentais**; a amostra visual produzida depois, em branch própria, está registrada abaixo e não altera suas conclusões. Na entrega autoral, o Mage ainda constava como "pendente de asset" funcional; esse estado histórico foi superado pela integração técnica registrada acima. Testes manuais seguem adiados; a pesquisa não constitui aprovação visual ou funcional. As aprovações posteriores das duas poses estáticas estão delimitadas no estado seguinte.

**Estado visual registrado na entrega da queda (histórico):** espera/identidade `40e93c6`, mapa `0eb7f7e`, caminhada `a8ad2fb`, ataque `75115c0`, conjuração `a95c367` e reação ao dano `ff04d69` **aprovados explicitamente pelo responsável**. A aprovação da reação veio no pedido de queda. Todos os assets, pranchas, prévias, exportadores e manifestos anteriores permanecem intactos, com ressalvas e estados históricos de candidata. A [queda](#queda--candidata-isolada) é **candidata aguardando avaliação visual**, fora de `img/`, sem cadastro. Aprovações posteriores são registradas sem reescrever o histórico. [Espera](#primeira-amostra-visual--somente-espera), [mapa](#pose-de-mapa-ao-sul--combate-aprovado-preservado), [caminhada](#caminhada-candidata--quatro-direções), [ataque](#ataque-com-cajado--candidata-isolada), [conjuração](#conjuração--candidata-isolada) e [reação histórica](#reação-ao-dano--candidata-isolada).

**Conclusão:** o Mage do piloto usa a família de sprites **MAG** (manto e capuz). A conclusão vem dos dados e da leitura estática do código do ACD.EXE, não só do OpenTESArena. Não houve observação no jogo original. A [ficha-base](arte/mage-v01/FICHA_BASE.md) e os [prompts](arte/mage-v01/prompts.json) estão prontos para uma primeira amostra de combate.

**Consolidação documental anterior:** esta pesquisa e os complementos de [ataque/conjuração](MAGE_ESTADOS_ATAQUE_CONJURACAO.md), [dano/derrota](HUMANOS_DANO_DERROTA_ORIGINAL.md) e [LTR/CHN](SPELLSWORD_FAMILIA_LTR_CHN.md) foram reunidos sem implementar adaptações. Os registros são resultados do autor sobre o ACD.EXE descompactado de hash `8999c88aef7a55c7d45b0da7383457b2d81e1824509036a8f9032be80ae981ca`; aquela revisão conferiu consistência entre documentos/anexos, sem reproduzir a leitura do executável nem observar gameplay. A associação MAG, a escolha de ataque por arma e a ligação do corpo pelos INF são interpretações estáticas sustentadas pelos dados registrados, não observações em DOS. A preparação da amostra não autorizava geração naquela etapa; a produção abaixo recebeu autorização própria.

## Divisão de responsabilidades

| Quem | Faz |
| --- | --- |
| Codex | Produção de imagens, variantes, animações e integração |
| Claude | Lógica, pesquisa e documentação em tarefas isoladas |
| Responsável | Aprovação visual, validação manual e decisões de escopo |

Divisão consolidada na [diretiva operacional](DESENVOLVIMENTO_E_VERSIONAMENTO.md#divisão-de-responsabilidades--diretriz-confirmada). As decisões dadas diretamente ao Claude foram confirmadas pelo responsável como suas; são direcionamento válido, não autorização de implementar nesta integração documental.

Imagem gerada **não pode ser substituída por desenho procedural**. Foi esse o motivo da reprovação da v01 do Spellsword.

## Ocorrência no piloto

Em `data/ArenaHammerfellDungeon39.json`, é o registro com `index: 8`, situado na posição 7 do array `sample.rolls` (o array conta de 0; o campo `index`, de 1): id 24, "Mage (humano)", **um indivíduo, nível 2** (valor bruto da tabela), referência MIF (60,27), posição sorteada (59,28), estado "pendente de asset". É a única ocorrência entre os dez sorteios.

A linha 4 da tabela de encontros do executável contém os mesmos valores (1, 24, 2). A posição e o sorteio pertencem à **amostra do piloto** (`canonical: false`): o original não fixa um Mage neste lugar. O sorteio não foi refeito nesta pesquisa.

## Evidências dos arquivos originais

Valores lidos diretamente. Endereços, bytes e hashes em [sources.json](arte/mage-v01/sources.json), tipo "dado".

| Ponto | Valor no ACD.EXE |
| --- | --- |
| Linha 4 da tabela de encontros: 1, 24, 2 | `0x36CCA` |
| Primeira classe da lista: Mage | `0x3E462` |
| Byte da classe: `0x20` | `0x3E450` |
| Armadura permitida: valor 3 | `0x36404` |
| Armas permitidas: `01 00`; nomes 0 Staff e 1 Dagger | `0x363A9`, `0x3DC04` |
| Escudos permitidos: `07` | `0x363F6` |
| Famílias: `plt chn ltr una mag mnk bar` | `0x4239A` |
| Modelos de nome, incluindo `0@magswd`, `0@magstf` e `0@magspl` | `0x423B6`, `0x423DD` |

O conteúdo do GLOBAL.BSA, também lido diretamente, está em [Família de sprites MAG](#família-de-sprites-mag).

## Interpretação estática do código

Leitura das instruções do ACD.EXE, sem executá-lo. O significado de cada rotina é interpretação técnica; os bytes lidos estão em [sources.json](arte/mage-v01/sources.json), tipo "código".

| Ponto | Rotina |
| --- | --- |
| Id 24 = classe 0 = Mage, porque o id do humano é a classe mais 24 | `0x1A430`, `0x1A56D` |
| Valor 3 significa sem armadura; o gerador de armadura do inimigo pula a classe | `0x19097`, `0x252B3` |
| Sem conjunto de armadura e com o sinal de conjurador `0x20`, a família é 4, `mag` | `0x26D19` |
| Arma e escudo não são camadas separadas em MAG | `0x26DA1`, `0x26D73` |
| Ataque com adaga usa `MAGSWD`; com cajado, `MAGSTF` | `0x26DFD` |
| Gênero feminino quando `rand % 100 < 25`. É a condição do código, não uma frequência observada | `0x152A5` |
| O arquivo feminino troca o primeiro caractere por `1` | `0x26E43` |
| Raça sorteada entre oito, sem efeito no nome do arquivo de sprite | `0x1522E`, `0x26E43` |

## Família de sprites MAG

GLOBAL.BSA contém exatamente 18 arquivos, 84 quadros. O prefixo é gênero (0 masculino, 1 feminino) seguido da direção.

| Recurso visual (não comportamento observado em jogo) | Arquivos | Quadros | Conteúdo decodificado registrado pelo autor |
| --- | --- | --- | --- |
| Caminhada | `01–05MAGWLK`, `11–15MAGWLK` | 6 por direção | Frente, diagonal frontal, perfil, diagonal traseira e costas. **Mãos vazias** em todos |
| Ataque sem arma | `01MAGATT`, `11MAGATT` | 3 | Gesto de braços |
| Ataque com lâmina | `01MAGSWD`, `11MAGSWD` | 3 | Lâmina curta e fina, desenhada no próprio quadro |
| Ataque com cajado | `01MAGSTF`, `11MAGSTF` | 3 | Vara longa, reta, escura, sem ponteira ou gema |
| Recurso denominado SPL, uso em jogo não encontrado | `01MAGSPL`, `11MAGSPL` | 3 | Brilho verde nas mãos, depois explosão amarela e laranja; presença do arquivo não comprova sua execução |

Não há em MAG arquivo de espera, dano, morte, arco ou ataque visto de outras direções.

### Vestuário por variante

| Item | Masculina (0MAG) | Feminina (1MAG) |
| --- | --- | --- |
| Cabeça | Capuz azul-petróleo; cabelo branco ao redor do rosto | Sem capuz; cabelo branco longo e liso |
| Rosto | Homem idoso, barba branca curta e cheia, bigode | Adulta, sem idade definida |
| Corpo | Manto vermelho-escuro até os pés, mangas largas com ponta caída | Vestido vermelho-escuro longo, decote profundo, mangas justas |
| Sobreposição | Capa azul-petróleo longa, presa ao capuz; faixas azuis cruzadas em V no peito e duas tiras verticais até a barra | Sem capa |
| Cintura | Faixa escura e estreita | Cinto preto com fivela dourada quadrada |
| Adornos | Nenhum legível | Pequenas marcas douradas nas mangas e no quadril |
| Pés | Calçado marrom-avermelhado, visível só na passada | Calçado escuro |

## Comportamento de outra implementação

Consulta ao OpenTESArena, commit `db340fcd27dd`.

- **Escolha da família:** o OpenTESArena usa a armadura **permitida** à classe. A leitura do executável indica a armadura **equipada**. Para o Mage o resultado é o mesmo, porque ele não recebe armadura.
- **Espera:** usa o quadro 0 da caminhada.
- **Morte:** usa `DEADBODY.IMG`, corpo único para todos os humanos. **Atualização pelo complemento:** a ligação no original foi localizada pelo `*ITEM 2` dos INF e pelo caminho DS:C936, não por uma ocorrência do nome no executável. A limitação anterior de vínculo não localizado fica preservada no histórico `5d7a847`; deixou de ser a conclusão vigente. [Dados e leitura estática](HUMANOS_DANO_DERROTA_ORIGINAL.md#como-dsc936-chega-a-deadbodyimg).
- **Direções restantes:** espelhamento das cinco existentes.
- **Sorteio da arma:** uniforme entre as permitidas, o que daria metade cajado e metade adaga. O executável contém a lista; a probabilidade não foi reconferida passo a passo.

Da wiki local: humanos inimigos podem ter qualquer raça e aparecem sempre como humanos de pele clara (`Arena_Monsters`, p.26); cajado, adaga, broquel e nenhuma armadura para o Mage (`Arena_Classes`, p.3 e p.12–13).

## Sem observação no jogo original e dúvidas

Nenhum ponto deste documento foi observado em uma partida no DOS.

1. **Quando o original usa `MAGSPL`.** [Complemento vigente](MAGE_ESTADOS_ATAQUE_CONJURACAO.md): nenhum uso encontrado no caminho analisado. A arma escolhe `MAGSWD` (adaga), `MAGSTF` (cajado) ou o genérico `MAGATT` (sem arma); a conjuração foi interpretada no quadro 0 com efeito separado. Isso não prova impossibilidade de outro uso de `MAGSPL`; endereçamento indireto e ausência de observação em DOS continuam como limites.
2. Aparência, frequência das variantes e comportamento de um Mage inimigo em jogo.
3. Quais magias este Mage de nível 2 lança. Fora do escopo.
4. Pequenas marcas na gola masculina: podem ser fecho ou ruído de compressão.
5. Se a variante feminina será produzida. É possibilidade futura, dependente de decisão do responsável.

## Achado sobre o Spellsword

A [conferência LTR/CHN](SPELLSWORD_FAMILIA_LTR_CHN.md) atualiza a identificação inicial: a rotina `0x26D19` usa armadura **equipada**; couro é o ponto de partida e malha é uma variante possível, sem exclusividade CHN. No caminho do piloto, o valor bruto 2 leva à condição `rand % 100 <= 20`, não à hipótese antiga de nível 1. As estimativas 11–21%/79–89% foram superadas pela descrição dessa condição, sem medir frequência no jogo. A v02 permanece intacta, fora do runtime e aguardando avaliação visual; nenhuma LTR foi produzida ou autorizada nesta tarefa.

## Reaproveitamento

Nenhum asset ativo representa este inimigo. Thelen Kaarn é um NPC individual, de roupa verde-azulada e chapéu, com identidade própria: não reutilizar nem aproximar o Mage dele. Os demais NPCs de Winterhold também não são referência deste inimigo.

## Amostra proposta

**Uma única imagem inicial:** Mage masculino (0MAG), espera de combate voltada à esquerda, com cajado. A pose de mapa está preparada, mas só deve ser gerada depois da avaliação da primeira.

- **Variante feminina:** possibilidade futura, dependente de decisão do responsável. Não está autorizada nem planejada.
- Masculino: escolhido pela silhueta da referência. A condição registrada é `rand % 100 < 25` para feminino; não foi medida a frequência real de nenhuma variante. A escolha da amostra é interpretação artística.
- Cajado: arma permitida e desenhada na própria família. Mostrá-lo em repouso é interpretação, pois a caminhada original tem mãos vazias.
- Formato, critérios e referências por papel: [ficha-base](arte/mage-v01/FICHA_BASE.md). Prompts: [prompts.json](arte/mage-v01/prompts.json).

## Primeira amostra visual — somente espera

**Registro da primeira entrega `40e93c6`: era candidata; foi aprovada explicitamente depois pelo responsável, incluindo esta pose e sua identidade visual.** Essa aprovação não cobre animações, cadastro, balanceamento ou a pose de mapa seguinte. Produção isolada em `feature/opcional-hammerfell39-mage-amostra`, worktree `D:\RPG Maker MV\Projects\Arena-worktrees\mage-amostra-v01`, baseada no develop remoto **`2fca833fffcb0307e1255501bbfe9fe36c6330cc`**. As pesquisas `5d7a847`/`f4d8ec5` já fazem parte dessa base. Spellsword v02, revisão combinada e outras propostas não foram incorporados ou usados como referência. Os arquivos/manifestações da entrega inicial, incluindo rótulos de candidata na prancha, são preservados como histórico anterior à aprovação.

### Processo e referências

Foi feita **uma chamada à ferramenta integrada `image_gen`**, com transparência solicitada, para exatamente um Mage masculino em espera voltada à esquerda. Modelo e seed não são expostos pela ferramenta. Não se usou desenho procedural, alternativa CLI, espelhamento para corrigir pose ou geração de outras vistas.

- **Identidade original:** `consulta-identidade.png` e `consulta-masculina.png`, já decodificadas pelo Claude em `tmp/mage-amostra/` de sua worktree de pesquisa. Foram inspecionadas sem modificar essa worktree. A prancha de identidade foi fornecida ao gerador: caminhada para a roupa/rosto e `01MAGSTF` somente para o cajado simples, sem copiar sua pose de ataque. Pixels originais e pranchas de consulta permanecem fora do repositório distribuível. Não houve nova observação no DOS nem execução do verificador original.
- **Acabamento:** recortes das exportações ativas de Orc e Warrior, montados somente em `tmp/` e fornecidos como referência de pintura/volume. **Combate do Orc aprovado; avaliação visual do Warrior adiada.** Armadura, escudo, anatomia, cores e identidade deles não foram transferidos ao Mage. Thelen Kaarn não foi fornecido nem imitado.
- **Continuidade:** [ficha-base](arte/mage-v01/FICHA_BASE.md) fixada antes da geração. Mostrar o cajado na mão direita anatômica durante a espera é interpretação documentada, pois a caminhada original tem mãos vazias. Rosto individual, acabamento e câmera lateral também são adaptações. Nenhuma raça ou identidade regional foi atribuída.

Os [prompts preparados](arte/mage-v01/prompts.json) foram preservados como preparação; [generation.json](arte/mage-v01/generation.json) registra o texto efetivamente enviado, ordem/papel das imagens, estados de aprovação, hashes e resultado da ferramenta. A pose de mapa preparada **não foi executada**.

| Arquivo | Entrega |
| --- | --- |
| `art/masters/mage-v01/battle-source.png` | Mestre gerado 1183×1329, RGBA, copiado sem alteração do resultado da ferramenta |
| `art/candidates/mage-v01/Arena_Combat_mage_idle_v01.png` | Uma célula estática 192×160, fora de `img/`; corpo 88 px, apoio y=152; caixa ocupada (62,64)–(123,152) |
| `doc/arte/mage-v01/prancha-combate-1x1-2x.png` | Montagem 1000×816: candidato junto ao jogador sobre fundo existente em 1:1, candidato ampliado e mesmo recorte 2× proporcional |
| `tools/export-mage-amostra.py` | Exportador técnico dessa única pose; não desenha o personagem nem altera arquivos do jogo |

**Escala pelo corpo:** janela de medida no mestre X≥400, excluindo o cajado à esquerda e mantendo o topo do capuz e a linha dos pés/barra. Extremos Y=12–1304, altura 1292; escala uniforme 88/1292. O cajado começa abaixo do topo do capuz e não alonga a altura usada. O recorte alfa >16 da figura inteira, incluindo cajado, recebe a mesma redução LANCZOS; pivô do corpo e apoio alinhados à célula, sem comprimir, recolorir, repintar ou cortar. [Transformações e hashes](arte/mage-v01/exports.json).

### Prancha de inspeção

![Montagem de espera do Mage, 1:1 e 2×](arte/mage-v01/prancha-combate-1x1-2x.png)

**É uma montagem, não um inimigo funcional em execução.** Usa um recorte da captura existente `doc/evidencias/hammerfell-dungeon39/12-combate-goblin.png`, preservando o jogador e o fundo do projeto, sem o goblin ou a janela de mensagem. Repetir a mesma pose em 2× serve apenas à inspeção; não constitui alternativa ou animação. Rótulos não fazem parte do mestre/candidato.

### Conferência e limites

Alfa real, margens, dimensões, apoio e redução proporcional conferidos; duas reexportações estáveis. Mestre idêntico ao resultado da ferramenta. A inspeção visual conferiu cabeça/tronco voltados à esquerda, barba dentro do capuz, mão direita fechada no cajado simples, mão esquerda relaxada, peso da roupa e separação de azul/vermelho/faixas. Não há piso, moldura, texto ou sombra projetada incorporados ao personagem.

Em 88 px, dedos, olhos e trama do tecido se fundem. **O cajado fino e escuro tem contraste limitado sobre o piso marrom da prancha em 1:1**; esse aspecto e a leitura dos tecidos ficam para avaliação, sem regenerar alternativas nesta entrega. Uma pose estática não demonstra continuidade animada ou funcionamento em batalha. [Verificação focal](arte/mage-v01/verificacao.json).

Nenhum runtime, mapa, encontro, rolagem, parâmetro, recompensa, quest ou save foi alterado. Não houve teste de jogo ou uso de saves pessoais: não existe cadastro funcional do Mage. Conjuração, reação, queda, corpo e loot seguem no backlog futuro, intocado. Sem merge em develop/main, Pages, tag ou release. Testes manuais continuam adiados.

Reprodução da exportação, com o mestre existente e Pillow: `python tools/export-mage-amostra.py`. Parar nesta única amostra; mapa, variante feminina, alternativas e animações dependem de avaliação e tarefa posterior.

## Pose de mapa ao sul — combate aprovado preservado

Continuação na mesma branch e worktree, a partir do remoto confirmado `40e93c609c6adb236abe4e55856239f02fa27c10`, sem rebase, merge ou incorporação de outras propostas. A aprovação da espera e da identidade foi registrada separadamente da avaliação do mapa. Mestre, candidato, prancha, manifestos e exportador do combate foram preservados byte a byte.

Foi feita **uma única chamada a `image_gen` para o mapa**. Referência principal: mestre de combate aprovado. Referências auxiliares: recorte ao sul do Warrior ativo **somente para câmera/escala, com avaliação visual adiada**, e consulta original masculina MAG somente para identidade. Spellsword e Thelen Kaarn não foram fornecidos. [Prompt efetivo, papéis e hashes](arte/mage-v01/map-generation.json). Manteve-se o homem idoso, barba, capuz/capa azul-petróleo, manto vermelho, faixas em V e tiras frontais, cinto, calçado e cajado simples. A mão direita anatômica aparece à esquerda da imagem; a outra permanece relaxada. Não se geraram outras direções ou ações.

- Mestre: `art/masters/mage-v01/map-source.png`, **1122×1402 RGBA**, copiado sem alteração do resultado da ferramenta.
- Candidato: `art/candidates/mage-v01/$Arena_mage_south_v01.png`, **64×80**, corpo de **52 px**, apoio **y=76**, caixa ocupada (12,24)–(45,76). É uma célula estática, não uma folha de caminhada ou recurso funcional.
- Escala proporcional pelo corpo em janela X≥400 que exclui o cajado: topo Y31, apoio Y1338, fator 52/1307. Toda a figura recebe o mesmo fator e o pivô do corpo; nenhuma deformação, reflexão ou repintura. O cajado não reduz a altura do corpo. [Transformações e hashes](arte/mage-v01/map-exports.json).
- Reprodução técnica: `python tools/export-mage-map-amostra.py`, somente exportação e montagem a partir do mestre existente. O exportador de combate não foi alterado nem executado nesta etapa.

![Montagem do mapa ao sul, 1:1 e ampliação proporcional](arte/mage-v01/prancha-mapa-1x1-2x.png)

Prancha identificada como **montagem**, sobre recorte de `11-encontro-goblin.png`, com jogador existente à esquerda e candidato à direita, 1:1 e mesmo contexto 2×; pose isolada 3×. O goblin acima do jogador foi coberto por piso vizinho somente na montagem. Nenhum evento, mapa ou piso do jogo foi alterado.

Conferidos alfa, margens, apoio, câmera superior com topo do capuz/ombros visível, continuidade de identidade e pega do cajado. Duas reexportações estáveis e ampliações proporcionais, sem cortes; [verificação](arte/mage-v01/map-verificacao.json). Na escala de 52 px, rosto, dedos e trama se fundem e o cajado fino ainda tem contraste limitado sobre o cascalho. Câmera, continuidade aparente e legibilidade permanecem para avaliação do responsável; não equivalem à aprovação de animação ou gameplay.

**Estado histórico da entrega `0eb7f7e`: mapa candidato; aprovado explicitamente depois pelo responsável no pedido de caminhada.** Os rótulos da prancha e registros daquela entrega ficam intactos como histórico. A autorização seguinte cobre somente caminhada candidata, registrada abaixo. Testes manuais continuam adiados. Runtime, saves e backlog de conjuração/dano/queda/corpos/loot intactos. Sem merge em develop/main, Pages, tag ou release.

## Caminhada candidata — quatro direções

Entrega isolada em `feature/opcional-hammerfell39-mage-caminhada`, worktree `D:\RPG Maker MV\Projects\Arena-worktrees\mage-caminhada-v01`, baseada em **`0eb7f7e4300033609ee0944932a33d7586fa74f6`** da amostra aprovada. A branch/worktree da amostra e as outras propostas permanecem separadas. **Combate aprovado em `40e93c6`; mapa ao sul aprovado pelo responsável neste pedido; caminhada ainda candidata.** A verificação técnica não é aprovação visual ou manual.

### Produção e continuidade

Foram realizadas **sete chamadas à ferramenta integrada `image_gen`**: sul inicial, correção de pé oposto, oeste, leste, norte, tentativa de corrigir alfa sul e nova fonte sul limpa. Quatro mestres selecionados; três tentativas sul arquivadas apenas como histórico, sem exportação. Modelo/seed não expostos. [Prompts e referências](arte/mage-v01/walk-generation.json), [ordem e textos efetivos das chamadas](arte/mage-v01/walk-calls.json). A edição e a nova geração foram limitadas aos quadros de caminhada não aprovados; nenhuma pose estática foi regenerada.

Referência principal: **mestre de mapa aprovado**; mestre de combate aprovado somente para identidade/material. A folha ativa do Warrior foi anexada numa prancha de câmera/formato, **com avaliação visual adiada**, sem importar sua roupa, equipamento ou rosto. Não houve nova consulta do executável, observação no DOS nem incorporação de Spellsword, Thelen ou revisão visual combinada. A identidade original MAG continua fundamentada na pesquisa acima. O cajado na caminhada, diferente das mãos vazias do original, é adaptação já explicitada na ficha.

Oeste e leste foram **gerados separadamente**, com o cajado na mão direita anatômica, respeitando o braço distante no oeste e próximo no leste. Sul: cajado à esquerda da imagem; norte: à direita. Costas sem rosto, barba ou faixas frontais. Há alteração de pernas, calçados, barra e dobras entre os contatos e a passagem; não se usou uma imagem rígida transladada para simular movimento. A capa longa oculta parte das pernas, e detalhes da pega/cajado ficam pouco definidos em 52 px; avaliação visual continua necessária.

### Arquivos e contrato efetivo

| Arquivo | Conteúdo |
| --- | --- |
| `art/masters/mage-v01/walk/{south,west,east,north}-source.png` | Quatro mestres selecionados, copiados sem alteração dos resultados da ferramenta |
| `art/masters/mage-v01/walk/south-source-v01.png`, `-v02.png`, `-v03.png` | Tentativas sul históricas não exportadas |
| `art/candidates/mage-v01/$Arena_mage_walk_v01.png` | Folha candidata **192×320**, 3×4 células **64×80**; linhas sul/oeste/leste/norte |
| `doc/arte/mage-v01/prancha-caminhada-1x1-3x.png` | Montagem identificada: todos os quadros em **1:1** e **3×** sobre piso existente, com a pose sul aprovada separada |
| `doc/arte/mage-v01/walk-preview/{south,west,east,north}.gif` | Quatro prévias externas; célula 1:1 e ampliação proporcional 3×; sem runtime |
| `tools/export-mage-walk-amostra.py` | Organização, recorte por alfa, escala proporcional, montagem e GIF; não desenha nem altera poses |

Conferido em `Sprite_Character.patternWidth/patternHeight/characterPatternY` de `js/rpg_sprites.js`: prefixo `$` significa uma folha com três colunas e quatro linhas; direção `(direction-2)/2`. `Game_CharacterBase.pattern/updatePattern` de `js/rpg_objects.js` dá ciclo **0→1→2→1** e padrão parado **1**. As prévias têm **200 ms por padrão**, ciclo de **800 ms**, equivalente à contagem nativa em movimento com velocidade 3 a 60 fps; isso é cadência demonstrativa, não configuração funcional do Mage.

O **padrão 1 do sul preserva os pixels RGBA exatos** de `$Arena_mage_south_v01.png`. Os demais quadros recebem um único fator proporcional por mestre/linha, calculado pelo corpo (capuz até calçado), com cajado dentro desse intervalo vertical; não há normalização de escala independente por quadro. Apoio **y=76** em todos; altura ocupada **52 px**, exceto a passagem norte de **51 px**, variação de pose de um pixel sem reescala individual. Pivô medido no capuz para não seguir a oscilação da capa. Alfa real e margens preservados, sem piso ou sombra incorporados. [Transformações, caixas e hashes](arte/mage-v01/walk-exports.json).

### Prancha e prévias

![Montagem da caminhada candidata, 1:1 e 3×](arte/mage-v01/prancha-caminhada-1x1-3x.png)

[Sul](arte/mage-v01/walk-preview/south.gif) · [Oeste](arte/mage-v01/walk-preview/west.gif) · [Leste](arte/mage-v01/walk-preview/east.gif) · [Norte](arte/mage-v01/walk-preview/north.gif).

São **montagens e prévias de arquivos**, não inimigo cadastrado ou laboratório funcional. O cascalho vem de um recorte da captura existente `11-encontro-goblin.png` e não integra a folha transparente. A paleta dos GIFs é compartilhada por direção para evitar oscilações de quantização; nenhuma interpolação, reflexão ou desenho procedural.

### Verificação e limites

Inspecionados mestres e prancha: identidade, quatro orientações, alternância dos passos, mão/cajado e sobreposição coerentes entre os lados, margens, apoio e leitura na escala final. Conferidos 12 quadros distintos, sul central idêntico ao aprovado, alfa, sequência/duração dos quatro GIFs e **duas exportações estáveis**. [Registro focal](arte/mage-v01/walk-verificacao.json). A medição não comprova sozinha anatomia, fluidez ou ausência de deslizamento em deslocamento real.

O verificador offline `python tools/check-mage-walk-amostra.py` reproduz a exportação e compara hashes, contratos, GIFs, vínculos e preservação dos arquivos. Na preparação da checagem, a comparação literal de um JSON com o blob Git acusou CRLF de checkout, e um vínculo para o próprio registro foi verificado antes de sua criação. Corrigida a ordem e aplicada a normalização textual do Git; PNGs continuam comparados byte a byte. Não eram falhas do jogo nem justificaram alteração da arte aprovada. Resultado final: **14 arquivos estáticos protegidos e 517 arquivos de runtime preservados**; 44 vínculos locais conferidos. Nenhuma suíte funcional foi executada.

Na escala final, cajado fino/escuro e mãos têm contraste limitado sobre o cascalho; os três padrões e a capa longa limitam a leitura das pernas, especialmente nos perfis. As prévias são ciclos no lugar, sem movimento no mapa. Não se afirma validação de caminhada funcional, contato, colisão, combate ou saves: não há cadastro e esses sistemas não foram alterados. **Caminhada candidata aguardando avaliação visual.** Testes manuais adiados; corpos, loot, conjuração e outras ações permanecem no backlog futuro, sem implementação. Nenhum runtime, mapa, encontro, parâmetro ou save mudou. Sem merge em develop/main, Pages, tag ou release; somente esta branch de produção é publicada. Parar nesta tarefa.

Reprodução, com Pillow/numpy: `python tools/export-mage-walk-amostra.py`. Reutiliza os mestres existentes e o exportador não chama geração nem escreve em `img/`.

## Ataque com cajado — candidata isolada

Branch `feature/opcional-hammerfell39-mage-ataque-cajado`, worktree `D:\RPG Maker MV\Projects\Arena-worktrees\mage-ataque-cajado-v01`, baseada no remoto **`a8ad2fb497c1f01eb08e776db93b9128866e9cf5`**. Aprovação da caminhada registrada separadamente no estado vigente acima. Nenhuma imagem, prévia ou manifesto anterior foi regenerado; a branch da caminhada permanece preservada. Nenhuma outra proposta foi incorporada.

### Fontes e adaptação

Reutilizada a [pesquisa de estados](MAGE_ESTADOS_ATAQUE_CONJURACAO.md): `MAGSTF` é associado ao cajado pela leitura estática, `MAGSWD` à adaga; não se transportou o ataque genérico do OpenTESArena. A associação é pesquisa registrada, **não observação em DOS**. A consulta visual delimitada ao `01MAGSTF.CFA` masculino conferiu três quadros **166×110**, poses frontais com duas mãos, preparação e orientação transversal/diagonal do cajado. Sua câmera e pixels não foram copiados para o asset lateral.

O recurso específico e a paleta foram relidos da instalação, com o decoder existente, comparando hashes e os três quadros já extraídos. [Registro dessa conferência](arte/mage-v01/staff-attack-original-check.json). Não se leu novamente o executável nem se executou o original. A coreografia lateral de quatro fases, a transição desde a espera com cajado e os tempos de apresentação são **adaptações**. A pesquisa de armas/escudos mantém o broquel apenas com adaga; nenhum escudo foi desenhado.

Referências fornecidas: **mestre de combate aprovado como autoridade principal de identidade, proporções, câmera e pintura**; prancha original MAGSTF apenas para movimento (ignorada, não distribuível); Orc ativo aprovado apenas para acabamento/volume, sem copiar equipamento/anatomia. Spellsword, Thelen, outras propostas e câmera de mapa não foram usados. [Prompt efetivo e papéis/hashes](arte/mage-v01/staff-attack-generation.json).

### Produção e exportação

**Quatro chamadas a `image_gen`**, modelo/seed não expostos. Primeira fonte de quatro fases, correção de proporções/cajado, tentativa de estender a extremidade no contato (excessiva, não exportada), e correção isolada do contato. Selecionados quadros 0/1/3 de `source-v02.png` e o contato de `contact-source.png`. As tentativas `source-v01.png` e `source-v03.png` ficam somente como histórico. [Chamadas, prompts, resultados e hashes](arte/mage-v01/staff-attack-calls.json). Código apenas recorta componentes, registra densidade e exporta; não pinta, interpola, espelha ou fabrica posições da arma.

| Arquivo | Entrega |
| --- | --- |
| `art/masters/mage-v01/staff-attack/source-v02.png` | Mestre selecionado para preparação, aceleração e retorno |
| `art/masters/mage-v01/staff-attack/contact-source.png` | Mestre da correção isolada do contato |
| `art/candidates/mage-v01/Arena_Combat_mage_staff_attack_v01.png` | Faixa candidata **768×160**, quatro células **192×160**, apoio **y=152** |
| `doc/arte/mage-v01/prancha-ataque-cajado-1x1-2x.png` | Montagem identificada, sequência com espera aprovada em 1:1 e quadros ampliados 2× |
| `doc/arte/mage-v01/staff-attack-preview.gif` e `staff-attack-preview.png` | Prévia externa em GIF e APNG, 1:1/2×, com jogador e cenário existentes |
| `doc/arte/mage-v01/staff-attack-motion.json` | Retângulos e tempos demonstrativos, fora do runtime; perfil parcial, sem cadastro |
| `tools/export-mage-staff-attack.py` | Exportação técnica reproduzível, sem geração ou escrita em `img/` |

Conferidos `Arena_BattleMotion.js`, `MV_MotionTimeline.js` e perfil ativo do Warrior: células 192×160, apoio 152 e quadros por retângulo explícito. O consumidor não exige universalmente quatro fases; esta candidata usa quatro por compatibilidade com aquele exemplo. Ritmo **12/12/10/14 atualizações**, total **48** (800 ms a 60 fps), contato demonstrativo no índice **2**. Isso **não muda ações, dano, custos ou o instante de impacto de qualquer inimigo ativo**. O GIF arredonda a 10 ms (200/200/170/230); o APNG usa 200/200/167/233 ms. Espera aprovada preservada por 400 ms em cada extremo.

Densidade comum da fonte selecionada: **88/525**, medida pelo corpo em retorno, sem reduzir o personagem pelo cajado elevado. O contato corrigido veio em outra resolução: seus 969 px de corpo foram registrados aos **511 px da pose correspondente na fonte-base**, aplicando depois a mesma densidade. Essa diferença de resolução não foi tratada como mudança de tamanho do personagem. Pivôs dos pés alinhados ao x=96 e apoio y=152; leve flexão reduz a altura aparente no golpe. Sem deformação, reflexão, troca de cor ou reescala para caber na largura. [Transformações, caixas, medidas e hashes](arte/mage-v01/staff-attack-exports.json).

### Inspeção e limites

![Montagem do ataque com cajado, 1:1 e 2×](arte/mage-v01/prancha-ataque-cajado-1x1-2x.png)

[Prévia GIF](arte/mage-v01/staff-attack-preview.gif) · [Prévia APNG](arte/mage-v01/staff-attack-preview.png). **São montagens externas, não batalha funcional.** O cenário/jogador vêm da captura existente `12-combate-goblin.png`; a folha conserva alfa real, sem chão, sombras ou interface incorporados. A espera dos extremos usa os pixels exatos do candidato aprovado, sem regeneração.

Conferidos cabeça/corpo à esquerda, identidade, duas mãos e pega no cajado, arco de preparação/contato/retorno, margens, apoio e encaixe com a espera. Não há membro ou equipamento adicional. O eixo aparente do cajado, medido aproximadamente pelos extremos pintados, varia **74–81 px**: é variação residual do desenho da candidata, a avaliar, sem alegar preservação milimétrica da arma nem esconder a diferença por reescala do corpo. A mão e a madeira perdem detalhe em 1:1. Pequenas mudanças da barra/capa e do apoio lateral dos sapatos também devem ser avaliadas no ciclo; a linha vertical de apoio permanece estável.

Verificação focal: contratos, alfa/caixas, quatro quadros distintos, sequência e durações de GIF/APNG, linha do tempo pura, duas exportações estáveis, preservação dos assets/manifestos anteriores e comparação do runtime. [Resultados](arte/mage-v01/staff-attack-verificacao.json). Isso não comprova dano, contato, colisões, saves ou combate: nada foi cadastrado e nenhum laboratório funcional foi criado. **Ataque com cajado candidato aguardando avaliação visual.** Testes manuais continuam adiados. Sem adaga, conjuração, reação, queda, corpos, loot ou variante. Sem merge em develop/main, Pages, tag ou release; somente a branch desta animação é publicada. Parar após esta entrega.

Reprodução: `python tools/export-mage-staff-attack.py` com Pillow/numpy, usando os mestres existentes.

## Conjuração — candidata isolada

Branch `feature/opcional-hammerfell39-mage-conjuracao`, worktree `D:\RPG Maker MV\Projects\Arena-worktrees\mage-conjuracao-v01`, baseada no remoto **`75115c069f3ca87c0b896949b7440cf98a0ee2f3`**. O responsável aprovou esse ataque ao pedir a conjuração. Aprovação registrada acima, sem mudar seus mestres, candidatos, pranchas, prévias, manifestos, scripts ou a variação residual do cajado descrita na entrega anterior. As demais branches/worktrees e propostas visuais continuam separadas.

### Referência e adaptação

O [estudo de estados](MAGE_ESTADOS_ATAQUE_CONJURACAO.md) não encontrou uso de `MAGSPL` no caminho original examinado; isso não prova impossibilidade de outro uso. O gesto próprio é **adaptação deliberada do responsável**, agora autorizada somente como animação candidata. Não se estende ao Spellsword, não define magias, custos, dano ou inteligência e não altera o runtime. O registro documental antigo de direção sem produção permanece como histórico daquela etapa.

Consulta delimitada a **`01MAGSPL.CFA`**, masculino, três quadros **82×117**: mãos preparadas, braços estendidos e efeitos junto às palmas. Reutilizados os quadros extraídos; recurso e paleta relidos em modo somente leitura na instalação com o decoder existente, conferindo hashes e igualdade dos três quadros. [Registro](arte/mage-v01/cast-original-check.json). Não se leu novamente o executável nem se observou ou executou o DOS. A existência e a aparência do recurso não demonstram seu uso no jogo.

Referência principal de identidade, proporções, câmera e pintura: **mestre de combate aprovado**. MAGSPL serviu somente ao gesto; sua câmera frontal, brilho verde/amarelo, explosão e pixels não foram incorporados. Terceira referência: prancha técnica da própria espera aprovada em 1:1/4×, apenas para apoio, escala e pega. Nenhum outro personagem, proposta visual ou estudo de magias foi incorporado. [Prompt efetivo, referências e hashes](arte/mage-v01/cast-generation.json).

### Produção e contrato

**Uma chamada à ferramenta integrada `image_gen`** para uma única sequência lateral de quatro fases: preparação, concentração, palma de liberação e retorno. Modelo/seed não expostos. O mestre foi copiado sem alteração do arquivo da ferramenta. Cajado simples na mão direita anatômica, próximo da posição de repouso; mão esquerda livre faz o gesto à frente do braço/arma quando se sobrepõe. Pés apoiados, movimento restrito dos tecidos, cabeça/corpo à esquerda. Não há magia desenhada nos quadros. Não se regenerou nenhum asset aprovado.

| Arquivo | Conteúdo |
| --- | --- |
| `art/masters/mage-v01/cast/source.png` | Mestre gerado, quatro figuras em 2×2, **1374×1145 RGBA** |
| `art/candidates/mage-v01/Arena_Combat_mage_cast_v01.png` | Folha candidata **768×160**, quatro células **192×160**, apoio **y=152** |
| `doc/arte/mage-v01/prancha-conjuracao-1x1-2x.png` | Montagem identificada em 1:1/2×, com espera aprovada antes/depois e jogador/cenário existentes |
| `doc/arte/mage-v01/cast-preview.gif` e `cast-preview.png` | Prévia animada externa, GIF/APNG, sem laboratório ou runtime |
| `doc/arte/mage-v01/cast-motion.json` | Retângulos, tempos e ponto visual proposto; perfil parcial externo, sem cadastro |
| `tools/export-mage-cast.py` | Exportador técnico dos quadros já pintados, sem geração ou escrita em `img/` |

Conferidos `Arena_BattleMotion.js` e `MV_MotionTimeline.js`: quadros por retângulos e durações inteiras, sem quantidade universal obrigatória. Mantido o contrato do Mage **192×160/apoio152/corpo~88px**. Os tempos **10/12/10/12 atualizações** são escolha de apresentação da candidata, não timing original. Total **44**, cerca de **733 ms a60fps**. GIF arredonda a170/200/170/200ms; APNG a167/200/167/200ms; espera aprovada por400ms em cada extremo.

**Liberação visual proposta:** índice **2**, atualização **22** (~367ms após iniciar o gesto), centro aproximado da palma esquerda **(69,83)** na célula. Metadado separado, sem marcador desenhado no personagem. `impact:null`: nenhuma pausa de impacto ou lançamento, callback, efeito ou habilidade foi implementado. A posição é uma proposta para futura integração, sujeita à avaliação.

Um único fator de densidade **88/539** para todo o mestre, sem normalização individual de corpo/cajado. Altura ocupada **87/87/88/88 px**; variação de um pixel na fonte, apoio sempre152. Eixo do par de sapatos registrado à referência aprovada, sem seguir a mão livre ou a capa para centralizar cada recorte. Cajado com eixo aparente aproximado de **76–77 px**, sem a variação maior do ataque já aprovado. Posição dos tecidos e pequenos deslocamentos laterais devem ser avaliados no ciclo; não se afirma imobilidade pixel a pixel. [Recortes, pivôs, transformações e hashes](arte/mage-v01/cast-exports.json).

### Prancha, prévias e verificações

![Montagem da conjuração candidata em 1:1 e 2×](arte/mage-v01/prancha-conjuracao-1x1-2x.png)

[GIF](arte/mage-v01/cast-preview.gif) · [APNG](arte/mage-v01/cast-preview.png). **São montagens, não execução do Mage no jogo.** Jogador/fundo vêm da captura existente `12-combate-goblin.png`; a folha conserva alfa real sem chão, sombra, interface ou efeito. A espera dos extremos usa os pixels exatos do arquivo aprovado.

Inspecionados mestre e prancha: identidade, orientação, anatomia, mão direita fechada no cajado, mão esquerda preparando/abrindo/recolhendo, sobreposição do antebraço próximo, margens, apoio e retorno à espera. A palma foi conferida também sobre fundo neutro: os resíduos de cor visíveis fora do recorte na prévia bruta não sobrevivem à composição por alfa. Não houve pintura ou limpeza procedural. Dedos, rosto e madeira perdem detalhe em88px; a leitura e a fluidez continuam para avaliação visual do responsável.

Verificações focais de alfa/caixas/quatro quadros distintos, GIF/APNG, ponto visual dentro da palma, linha do tempo pura, exportação estável e preservação dos arquivos anteriores/runtime. [Resultado](arte/mage-v01/cast-verificacao.json). Nenhum teste de jogo, save pessoal ou laboratório funcional. **Conjuração candidata aguardando avaliação visual.** Testes manuais adiados. Sem repertório/custos/dano/IA, reação, queda, variante, corpos, loot, mapas ou parâmetros. Sem merge em develop/main, Pages, tag ou release; somente a branch desta animação é publicada. Parar após esta tarefa.

Reprodução: `python tools/export-mage-cast.py` com Pillow/numpy, usando o mestre existente.

## Reação ao dano — candidata isolada

Branch `feature/opcional-hammerfell39-mage-dano`, worktree `D:\RPG Maker MV\Projects\Arena-worktrees\mage-dano-v01`, baseada na entrega remota aprovada **`a95c3673550be0c00c20300090a16ce9f9a968c9`**. A aprovação da conjuração foi registrada separadamente no estado vigente; seus arquivos e rótulos históricos não foram reescritos. Nenhuma outra branch/proposta foi incorporada, nem se regenerou asset aprovado.

### Direção e referências

A [pesquisa de dano/derrota](HUMANOS_DANO_DERROTA_ORIGINAL.md) registra que as famílias examinadas MAG/LTR/CHN não fornecem quadros próprios de reação. O autor interpretou o caminho estático como manutenção do quadro corrente com um efeito separado. Isso não é observação reproduzida em DOS nesta entrega. **A reação articulada é adaptação deliberada do responsável (HUM-F02), não reprodução literal do original.** A tarefa cobre só a animação genérica do Mage; não implementa queda, corpo, loot, interrupção ou invulnerabilidade.

Referência principal: **mestre da espera aprovada de `40e93c6`**, para identidade, proporções, câmera e pintura. Auxiliares: prancha técnica da própria espera 1:1/4× para apoio/pega e recorte da pose de retorno da conjuração aprovada **somente para continuidade de roupa/corpo/cajado**, sem copiar o gesto de conjuração. Nenhum recurso de dano original inexistente foi simulado como fonte, nem outro personagem/proposta usado. Não houve nova leitura do executável ou recursos originais nem observação no jogo. [Prompt efetivo, referências, recortes, hashes e resultado](arte/mage-v01/hurt-generation.json).

### Produção e arquivos

**Uma chamada a `image_gen`**, modelo/seed não expostos. Quatro fases à esquerda: início do impacto, pico moderado do recuo, recuperação e retorno. O impacto frontal é pressuposto vindo da esquerda; nenhum atacante, projétil, sangue, número, clarão ou efeito elemental foi desenhado. Cabeça e tronco recuam acima da base, sem caminhar ou cair. Mão direita permanece fechada no mesmo cajado simples; esquerda vazia se recolhe próximo ao tronco e relaxa. Não há perda da arma ou alteração de equipamento.

| Arquivo | Conteúdo |
| --- | --- |
| `art/masters/mage-v01/hurt/source.png` | Mestre gerado **1176×1337 RGBA**, quatro fases em2×2, copiado sem alteração da ferramenta |
| `art/candidates/mage-v01/Arena_Combat_mage_hurt_v01.png` | Folha candidata **768×160**, quatro células **192×160**, apoio **y=152** |
| `doc/arte/mage-v01/prancha-dano-1x1-2x.png` | Montagem identificada, todos os quadros em1:1 e ampliação2×, espera aprovada antes/depois |
| `doc/arte/mage-v01/hurt-preview.gif` e `hurt-preview.png` | Prévias externas GIF/APNG, com jogador/fundo existentes; não são combate funcional |
| `doc/arte/mage-v01/hurt-motion.json` | Retângulos e tempos demonstrativos, perfil parcial externo; sem cadastro ou regra de dano |
| `tools/export-mage-hurt.py` | Recorte e exportação dos desenhos gerados; não pinta nem altera arquivos ativos |

Conferidos `Arena_BattleMotion.js`, `MV_MotionTimeline.js` e exemplo `hurt` do Warrior: retângulos explícitos, célula192×160, apoio152. A linha do tempo não obriga quantidade universal de quadros. Esta candidata usa quatro com **5/7/8/10 atualizações**, total **30** (~500ms a60fps); são tempos de apresentação da adaptação, não valores originais ou alterações no combate. `impact:null`, sem evento de dano, pausa de ação ou invulnerabilidade implementados. GIF usa80/120/130/170ms e APNG83/117/133/167ms; a espera aprovada permanece400ms em cada extremo.

Um único fator de densidade **88/609** para o mestre inteiro; corpo ocupado87/87/88/88px, sem reescala individual para caber no cajado. Eixos fixos do par de sapatos por coluna do mestre são registrados à base da espera; apoio vertical152. O recuo é desenhado nas articulações, não por transladar ou inclinar uma figura rígida. A prévia mantém a mesma posição do canvas em todas as fases e retorna aos pixels exatos da espera. Mudanças pequenas de contorno, barra, apoio lateral e expressão entre poses continuam próprias da candidata, não uma promessa de imobilidade pixel a pixel.

Eixo aparente do cajado medido aproximadamente em **77–78px**. A haste acompanha a mão direita, com pequena mudança de ângulo durante o recuo; não desaparece, se duplica ou acumula deslocamento. Alfa e pega foram também inspecionados sobre fundo neutro, sem os resíduos de cor ocultos da prévia bruta. [Transformações, caixas e hashes](arte/mage-v01/hurt-exports.json). Código só isolou por alfa, reduziu proporcionalmente e montou/exportou; sem pintura, efeitos, reflexão ou interpolação de poses.

### Prancha, prévias e verificação

![Montagem da reação ao dano candidata, 1:1 e2×](arte/mage-v01/prancha-dano-1x1-2x.png)

[GIF](arte/mage-v01/hurt-preview.gif) · [APNG](arte/mage-v01/hurt-preview.png). **Montagens externas, não execução do Mage no jogo.** O jogador/fundo vêm de `12-combate-goblin.png`; não há chão, sombra, interface ou efeitos incorporados à folha transparente. A espera aprovada foi reutilizada sem modificação nos extremos.

Inspecionados mestre e prancha: identidade, anatomia, orientação à esquerda, recuo e recuperação, mãos/cajado, apoio e margens. Detalhes do rosto e dos dedos se fundem em88px; a leitura da expressão, intensidade do recuo e fluidez ainda dependem da avaliação visual. A checagem técnica não demonstra funcionamento de dano ou resultado de combate.

Verificações focais de alfa/caixas, quatro quadros distintos, sequência/duração GIF/APNG, linha do tempo pura, exportação estável e preservação dos assets/manifestos/runtime. [Resultado](arte/mage-v01/hurt-verificacao.json). Nenhum teste de jogo, perfil/save pessoal ou laboratório funcional. **Reação ao dano candidata aguardando avaliação visual.** Testes manuais adiados; sem regras de dano, interrupção, invulnerabilidade, queda, corpos ou loot. Sem merge em develop/main, Pages, tag ou release; somente a branch desta animação é publicada. Parar após esta tarefa.

Reprodução: `python tools/export-mage-hurt.py` com Pillow/numpy, usando o mestre existente.

## Queda — candidata isolada

Branch `feature/opcional-hammerfell39-mage-queda`, worktree `D:\RPG Maker MV\Projects\Arena-worktrees\mage-queda-v01`, baseada no remoto aprovado **`ff04d69ebddfd2d8143fb4383388cfb84c8c8ce2`**. Aprovação da reação registrada no estado vigente acima, sem reescrever seus manifestos ou regenerar imagens. Nenhuma outra branch/proposta foi incorporada.

### Direção e referência

A [pesquisa de humanos](HUMANOS_DANO_DERROTA_ORIGINAL.md) registra ausência de quadros próprios dessa transição nas famílias examinadas. **A queda articulada é adaptação deliberada do projeto (parcela visual de HUM-F02)**, não reprodução literal ou observação do original. Não houve nova leitura do executável, recursos originais ou execução no DOS nesta produção. A pose final pertence ao combate; não se produziu sprite de corpo para mapa, colisão, persistência, remoção, respawn ou loot.

Referência principal: **mestre de espera aprovado** para identidade, proporções, câmera e pintura. Auxiliares: a mesma espera em prancha técnica1:1/4× para apoio/pega/densidade, e recorte do retorno da reação aprovada apenas para continuidade de corpo/roupa/cajado. Sem referência fictícia de queda original, outro personagem ou proposta pendente. [Prompt efetivo, papéis e hashes](arte/mage-v01/fall-generation.json).

### Produção e continuidade

**Três chamadas a `image_gen`**, modelo/seed não expostos. Primeira fonte3×2 mostrou o cajado encurtando durante a descida. A correção reorganizou as seis poses em2×3, mas conservou o problema intermediário. Foi então fornecida uma **guia técnica de eixos/extremidades**, sobre a fonte não aprovada, para a ferramenta pintar o cajado completo. A guia não é arte final; nenhuma haste foi desenhada, rotacionada ou substituída por código na folha candidata. [Chamadas, prompts, fontes e geometria da guia](arte/mage-v01/fall-calls.json) e [guia técnica arquivada, não distribuível como asset](arte/mage-v01/fall-staff-guide.png).

Selecionados: primeira fase de `source-v02.png`, cuja haste já estava inteira, e fases1–5 de `source.png`, corrigidas. `source-v01.png` fica só como histórico não exportado. Os três arquivos gerados foram copiados byte a byte da ferramenta, sem repintura por código. Os quadros mostram perda de sustentação, descida, mão esquerda apoiando, contato lateral, acomodação e pose imóvel. O corpo se articula sob a roupa; não é uma figura rígida girada ou reduzida. Cajado segue ligado à direita; a haste muda de ângulo até repousar à frente/junto do corpo, sem soltura. Não há sangue, ferimento explícito, clarão, partícula ou magia.

| Arquivo | Conteúdo |
| --- | --- |
| `art/masters/mage-v01/fall/source-v02.png` | Mestre selecionado para a primeira fase |
| `art/masters/mage-v01/fall/source.png` | Mestre corrigido, **1024×1536 RGBA**, fases1–5 selecionadas |
| `art/candidates/mage-v01/Arena_Combat_mage_fall_v01.png` | Folha candidata **1152×160**, seis células **192×160**, apoio **y=152** |
| `doc/arte/mage-v01/prancha-queda-1x1-2x.png` | Montagem identificada em1:1 e2×; sequência e pose final no contexto existente |
| `doc/arte/mage-v01/fall-preview.gif` e `fall-preview.png` | GIF/APNG externos, reprodução única e pose final mantida por3s |
| `doc/arte/mage-v01/fall-motion.json` | Retângulos/tempos parciais externos, sem cadastro ou regras de derrota |
| `tools/export-mage-fall.py` | Organiza recortes pintados e exporta; sem síntese de poses/cajado ou escrita em `img/` |

### Escala, chão e enquadramento

Conferidos `Arena_BattleMotion.js`, `MV_MotionTimeline.js`, âncoras/apoio e perfis ativos: retângulos explícitos e larguras maiores já suportadas (exemplos224/256px). O consumidor mantém a última amostra de um movimento não repetido; o caminho `defeat` existente não volta à espera. **Nenhum desses comportamentos foi alterado nem ativado para Mage.** O perfil desta entrega é somente um artefato visual parcial.

Um único fator **88/498**, calculado no corpo ereto da primeira fase, vale para todas as poses. **Não** se normalizou a altura de cada figura ajoelhada/deitada a88px. Os eixos horizontais dos painéis preservam a trajetória desenhada, em vez de centralizar cada silhueta; o contato mais baixo é registrado ao apoio152. O envelope final **X42–134** cabe no padrão192, sem recorte, compressão ou redução do personagem. Logo o suporte de célula mais larga não precisou ser usado. A figura deitada ocupa aproximadamente a extensão compatível com a altura ereta, com pernas/tecidos acomodados, e não uma miniatura. [Recortes, escala, posições, medidas e hashes](arte/mage-v01/fall-exports.json).

O cajado corrigido tem eixo aparente aproximado de **74–78px** entre as poses. É variação residual do desenho, não alegação de invariância física exata. A leitura da pega, a aparente mudança do segmento segurado durante a descida, as sobreposições à roupa e o contato final com o chão ainda exigem avaliação visual. A haste continua visível, ligada à direita e sem a contração abrupta das fontes rejeitadas. Não se escondeu diferença por reescala ou haste procedural.

Tempos candidatos **8/10/10/10/12/36 atualizações**, total86; as primeiras cinco fases somam50 (~833ms a60fps), seguidas de pose final. Não são timing original nem regra de derrota. `impact:null`, `loop:false`; a amostra pura permanece no índice5 após terminar. Na prévia, a espera aprovada inicial dura400ms e o final **3000ms**, ampliando a inspeção em relação aos36ticks do artefato de timing. O GIF não tem extensão de repetição e o APNG toca uma vez (`loop=1`); ambos terminam no último quadro, **sem retorno automático à espera**. Reabrir o arquivo para rever. Nenhum corpo separado para mapa foi exportado.

### Prancha e verificação

![Montagem da queda candidata em1:1 e2×](arte/mage-v01/prancha-queda-1x1-2x.png)

[GIF](arte/mage-v01/fall-preview.gif) · [APNG](arte/mage-v01/fall-preview.png). **Montagens externas, não derrota em execução.** Jogador/fundo vêm da captura existente `12-combate-goblin.png`; a folha possui transparência real, sem piso/sombra/interface/guias incorporados. A espera inicial conserva os pixels aprovados.

Inspecionados fonte e prancha: anatomia, identidade, mãos/cajado, descida articulada, chão, margens, continuidade e imobilidade final. Detalhes de rosto/dedos/haste se fundem na escala final; intensidade/fluidez da queda, pega e acomodação permanecem para avaliação do responsável. As verificações focais de alfa/caixas/seis quadros distintos, enquadramento, GIF/APNG sem repetição, retenção do último quadro, linha do tempo pura, exportação estável e preservação dos arquivos anteriores/runtime estão no [resultado](arte/mage-v01/fall-verificacao.json).

**Queda candidata aguardando avaliação visual.** Testes manuais adiados. Sem teste de jogo, saves pessoais ou laboratório funcional. Sem implementação de derrota, remoção, respawn, corpos, loot ou variantes. Sem merge em develop/main, Pages, tag ou release; somente a branch desta animação é publicada. Parar após esta entrega.

Reprodução: `python tools/export-mage-fall.py`, com Pillow/numpy e os mestres existentes.

## Reprodução e verificação da pesquisa — histórico documental

`python tools/check-mage-hammerfell39-sources.py --exe <ACD.EXE descompactado>` reconfere hashes, bytes e a lista de arquivos MAG, e recria as pranchas de consulta em `tmp/mage-amostra/`. O ACD.EXE descompactado usado está em `tmp/warrior/exe-unpacked.bin` do repositório principal. Requer Pillow e a instalação original, que é apenas lida.

Na autoria foram registrados como conferidos vínculos dos documentos, JSON, bytes e hashes. Nesta integração, conferiram-se documentos e consistência dos anexos; não se repetiu a leitura dos insumos originais. Nenhum teste do jogo foi executado, porque nada do jogo mudou.

## Integração autoral — histórico e consolidação

Na entrega autoral, só arquivos novos: este documento, `doc/arte/mage-v01/` e o verificador em `tools/`. A integração acrescenta os complementos e consolida a divisão operacional e o [backlog futuro](HUMANOS_DANO_DERROTA_ORIGINAL.md#backlog-futuro-das-adaptações--sem-marco-atribuído), preservando a pesquisa original em seu histórico. O verificador foi revisado como ferramenta de pesquisa; **não foi executado**, pois também recria pranchas de consulta, fora desta entrega. Dados, mapas, assets ativos, parâmetros, recompensas, coleta e saves não mudaram. Testes manuais, M02-BAL e fechamento do M02 continuam pendentes.
