# Hammerfell · dungeon 39 — piloto opcional

**Revisão combinada, somente nesta branch:** `review/hammerfell39-visuais-combinados`, base `origin/develop 5664fde03cf5bf9334fd175becf820e4d3b22363`. A matriz abaixo inclui as cinco propostas para avaliação conjunta. **Não foram promovidas a develop/main, publicadas no Pages ou aprovadas visualmente.** As seções de integração inicial e de autoria das amostras preservam o histórico de seus respectivos estados. Testes manuais continuam adiados.

20/12/2026. Branch `feature/opcional-hammerfell-dungeon-39`, origem `60005bb50e265cf75553690e599da500e2b4b25c` (origin/develop). Conteúdo **opcional e isolado**: não é requisito do M02, não está na campanha, no mapa mundial ou na versão pública. Avaliação visual, de navegação e de balanceamento **pendente do responsável**.

## Seleção

| Candidata | Planta no original | Decisão |
| --- | --- | --- |
| Dungeon do mapa mundial, posição 39 | Procedural e determinística: dois blocos 32×32 de RANDOM1.MIF escolhidos por uma semente derivada das coordenadas. Um nível, sem fechadura, gatilho, volume elevado, diagonal ou poço seco | **Escolhida**: menor complexidade e maior reaproveitamento |
| Criptas WCRYPT1–8.MIF | Plantas fixas, mas o lugar na natureza é procedural; 2–9 fechaduras, gatilhos de texto, caixões, estátuas e cerca de cem volumes elevados | Não: mais lacunas de arte e de evidência de altura |
| Torres TOWER1–8.MIF | Plantas fixas de 3–4 níveis, com lugar procedural | Não: vários níveis e material de castelo. Dimensões e materiais conferidos; objetos não inventariados |

Hammerfell tem 14 dungeons sem quest principal no mapa mundial (posições 34–47 de CITYDATA). Todas são procedurais. Semente, blocos e níveis de cada uma estão em [HAMMERFELL_DUNGEON39_SOURCE.json](mapas/HAMMERFELL_DUNGEON39_SOURCE.json), campo `hammerfellWorldDungeons`.

**Nome:** o original deixa o nome vazio em CITYDATA; só uma missão sorteada lhe dá um. "Dungeon 39" é rótulo técnico, não nome original.
**Local:** coordenadas (275,80) do mapa da província, entre Nimbel Moor (291,73) e Elinhir (304,81).
**Composição:** semente `0xF5FFDD7F`; `brush8b` no oeste original e `brush7b` no leste original; escada de subida em MIF (42,10). A posição 44 (275,139) resulta nos mesmos dois blocos: a planta não é exclusiva deste lugar.

## Fontes e grau de certeza

- **Dados originais lidos:** CITYDATA.65, RANDOM1.MIF, RD1.INF, ACD.EXE. Hashes no snapshot. A instalação possui **duas versões de RANDOM1.MIF**: a avulsa difere da contida em GLOBAL.BSA nos dois blocos usados. Foi usada a avulsa, que tem precedência.
- **Interpretação técnica:** escolha dos blocos, perímetro sólido, posição da escada e sorteio de encontros seguem o código do OpenTESArena (MIT). **Não houve observação da dungeon no jogo em DOS.**
- **Conferência da semente:** a mesma fórmula reproduz os nomes dos 16 arquivos MIF das dungeons principais nomeadas (Fang Lair 42068779, Stonekeep 39699021). Isso sustenta a semente, não prova sozinho cada etapa da composição.
- **UESP local (Arena:Hints e Random Quests):** dungeons aleatórias formadas por dois ou quatro blocos, escada em ponto fixo no nordeste do bloco, um ou dois níveis.

Reextrair só é necessário para atualizar o snapshot: `node tools/extract-hammerfell-dungeon39.cjs` (variáveis `ARENA_ORIGINAL` e `ARENA_EXE_UNPACKER`). O gerador usa apenas arquivos versionados.

## Matriz de cobertura

| Elemento | Situação | Detalhe |
| --- | --- | --- |
| Planta 64×32, um nível | Reconstruído e implementado | 1008 células abertas, todas conectadas; cada célula vira 3×3 tiles. X espelhado, como em Stonekeep |
| 14 portas | Registros dos blocos implementados | 9 DOOR5 giratórias e 5 corrediças com textura de parede; nenhuma trancada na fonte |
| Entrada/saída | Reconstruída e implementada | Único voxel de subida; sai para o título, pois não há destino no mapa mundial |
| 6 braseiros | Registros dos blocos implementados | Base sólida de um tile, contrato já usado em Fang Lair |
| Água | Adaptado | 115 células abertas com a natação atual; desnível e margem originais não representados |
| Paredes e piso | Adaptado | Pedra do M01 e cascalho de Fang Lair, sem arte nova. As duas variações de DWR01 usam um só material |
| Portas DOOR5 | Adaptado | Porta metálica de Fang Lair |
| Portas corrediças | Adaptado | Fechadas mostram a alvenaria; abertas liberam o vão. Sem quadros de deslizamento. A junção com a parede ao norte fica perceptível |
| Encontros | Adaptado | Amostra finita, descrita abaixo |
| 23 células de parede sobre água | Pendente de evidência | Possíveis passagens inferiores, mantidas sólidas. Nenhuma área depende delas. Coordenadas em `pending.coveredWater` |
| Escada STAIRUP | Adaptado; amostra pendente de avaliação manual | [Arco de pedra V01](arte/hammerfell39-stairup-v01/README.md) na face 3×2 da célula da escada; evento, área e diálogo de saída inalterados |
| Coluna NCOLUMN1 (1) | Adaptado; amostra pendente de avaliação manual | [Coluna canelada V01](arte/hammerfell39-column-v01/README.md), só no Map026; posição e base sólida de um tile iguais às do piloto |
| Raízes ROOTS1 (2) | Adaptado; amostra pendente de avaliação manual | [Raízes pendentes V01](arte/hammerfell39-roots1-v01/README.md), só no Map026; passáveis, acima do personagem e translúcidas com ele embaixo |
| Raízes ROOTS2 (2) | Adaptado; amostra pendente de avaliação manual | [Raízes pendentes ROOTS2 V01](arte/hammerfell39-roots2-v01/README.md), só no Map026; passáveis e com transparência compartilhada de ROOTS1 |
| Piso RFLOORC#2 (31 células) | Adaptado; amostra pendente de avaliação manual | [Painel V01](arte/hammerfell39-rfloorc2-v01/README.md) na camada 1 sobre o cascalho, tileset próprio 18; só textura, sem função |
| Spellsword (5 sorteios) e Mage (1) | Pendente de asset | Não substituídos por outra criatura; posições guardadas em `sample.rolls` |
| Tesouros | Não há fonte | Nenhum tesouro fixo nos dois blocos. Nada foi criado |
| Descanso | Não há fonte | Nenhuma plataforma elevada na planta. Nada foi cadastrado |
| Visual, ritmo, legibilidade e dificuldade | Pendente de avaliação manual | Testes do responsável continuam adiados |

## Encontros: amostra, não distribuição canônica

Os blocos selecionados não fornecem essas criaturas como posições fixas. A leitura registrada do ACD.EXE contém os valores 15 e 20 nos campos que a reimplementação associa às tentativas de encontro explorando e descansando; a interpretação do processo usa a tabela 7. Isso não é observação da frequência ou do comportamento no DOS.

O piloto faz **um sorteio para cada um dos dez pontos TARG** dos blocos, com a semente da dungeon e personagem de nível 1. Usar esses pontos como posição do jogador é escolha do piloto; TARG é destino de missão no original. Resultado: dois sorteios de ratos e dois de goblins, dois indivíduos cada, totalizando **8 inimigos**. Seis sorteios humanos ficaram pendentes.

Patrulha, perseguição, agrupamento, combate e loot de inimigos são os existentes. Derrotas e itens obtidos ficam na sessão descartável. Não há respawn.

## Acesso técnico e exploração

1. Título → **Testes / Debug → Campanha e mapas → Hammerfell · dungeon 39 opcional (RAM)**.
2. Setas ou clique movem; Enter abre e fecha portas, parado ao lado do vão.
3. **Esc → Dungeon 39: pontos e RAM** leva a oito pontos, guarda/carrega em RAM e sai.
4. A passagem corrediça do ponto "Passagem corrediça, sul" está na parede à esquerda do personagem.

Salvamento normal bloqueado durante toda a sessão. F5 ou sair descarta tudo.

## Manutenção e verificação

- `node tools/build-hammerfell-dungeon39.cjs` gera Map026, ArenaHammerfellDungeon39.json, a entrada de MapInfos e, nesta revisão, o tileset 18 exclusivo. Interrompe se o ID estiver ocupado, se um voxel não for previsto ou se alguma área ficar desconectada. Tileset 7 permanece somente leitura.
- `node tools/test-hammerfell-dungeon39.cjs` usa servidor próprio em porta efêmera e contexto Chrome descartável; não toca a porta canônica 8774. `ARENA_TEST_BASE` permite conferir a integração contra seu develop de origem; `ARENA_EVIDENCE_DIR` separa as evidências. [Resultado autoral](evidencias/hammerfell-dungeon39/resultado.json), preservado.

![Visão geral](evidencias/hammerfell-dungeon39/00-visao-geral.png)

## Integração inicial pelo Codex principal — histórico

| Reserva/arquivo compartilhado | Uso |
| --- | --- |
| **Map026** | Novo. Reconferir se outra branch ocupou o ID; mudar a constante `MAP` do gerador e reconstruir |
| `data/MapInfos.json` | Uma linha acrescentada |
| `js/plugins.js` | Uma entrada no fim, após Arena_FangLavaStudy |
| Tileset 7 | Somente leitura, sem novo tileset. Mudança visual na mina também altera o piloto |
| `areaId optional.hammerfell39` | Só responde no Map026 durante a sessão RAM; ArenaCampaign.json intacto |

O gerador lê modelos de eventos de Map013 e Map015. Se eles mudarem, reconstruir e repetir o teste. Testes antigos que fixam o registro de plugins em um commit podem acusar a nova entrada.

Levar o local à campanha exige decisões próprias: destino e nome no mapa mundial, saída, persistência, encontros, recompensas e assets pendentes.

## Revisão técnica da integração

Branch própria `feature/integracao-hammerfell-dungeon39`, base `origin/develop 1c13726a593377f4f1487afcdbf1e0233234e304`. Remoto autoral confirmado em `e80cc95a3a38c106b913a0a58e5f47a82be75630`; somente essa entrega foi incorporada. Map026 estava livre; não houve renumeração. Os registros anteriores de MapInfos e plugins.js foram preservados em conteúdo, ordem, status e parâmetros, com uma entrada nova em cada arquivo. Os modelos de Map013/Map015 continuam somente leitura.

Os seis hashes dos insumos/entradas arquivados e o slot CITYDATA sem nome em (275,80) foram reconferidos somente em leitura. Semente/composição e interpretação do processo procedural permanecem apoiadas no código da reimplementação e no snapshot autoral; não se repetiu a extração nem houve execução ou observação do DOS. Não apresentar a planta resultante, a escada gerada ou os encontros finitos como distribuição canônica observada.

Revisados os hooks: adaptadores de encontros só respondem pela área técnica no Map026 com a sessão de Continuation ativa; fora dela delegam ao cadastro anterior. Portas/natação são registradas só no ID novo. HUD/marcadores/comando RAM só aparecem na sessão ativa. A entrada reutiliza o DebugHub e respeita `enabled`; não registra destino, viagem, quest ou desbloqueio. A sessão usa a proteção de slots/StorageManager existente em Continuation; saída e F5 descartam seus estados.

[Verificações da integração](evidencias/hammerfell-dungeon39-integracao/resultado.json), [auditoria de escopo](evidencias/hammerfell-dungeon39-integracao/auditoria.json) e [conferência dos insumos](evidencias/hammerfell-dungeon39-integracao/fontes.json). O teste foi ampliado com uma **fixture controlada de campanha no formato atual**, salva e retomada pelo menu antes/depois do piloto, F5/reentrada, RAM após vitórias e perfil com debug desabilitado. Não é save histórico nem pessoal. A primeira tentativa teve [falha de sincronização da automação](evidencias/hammerfell-dungeon39-integracao/falha-sincronizacao.json), corrigida aguardando o foco da lista; nenhum hook do jogo foi alterado para fazer o teste passar. A evidência autoral continua separada.

**Estado na integração inicial:** integração técnica pelo Git Flow, exclusivamente para inspeção no debug. Não entrou na campanha, no mapa mundial ou nos requisitos do M02. Naquela revisão permaneciam as seis ocorrências humanas sem assets, placeholders de coluna/raízes/piso e escada provisória. Nesta branch de avaliação, as cinco propostas abaixo substituem esses marcadores visuais; os seis sorteios humanos sem assets, os 23 candidatos de água sob parede e as avaliações de fidelidade, navegação, visual e balanceamento continuam pendentes. Nenhuma espécie foi substituída, passagem aberta por suposição ou recompensa nova acrescentada.

## Amostra da coluna — escopo autoral

Branch `feature/opcional-hammerfell39-coluna`, origem `678a5fc2154240b0ceaaa147e98f90be2c8bd2b4`. Substitui só a etiqueta da coluna em MIF (54,29), tile (30,90). As menções anteriores ao placeholder de coluna descrevem o estado na integração do piloto. [Referência, produção e limites](arte/hammerfell39-column-v01/README.md). Raízes, piso com alçapão, escada e inimigos humanos continuam pendentes.

## Amostra das raízes ROOTS1 — escopo autoral

Branch `feature/opcional-hammerfell39-roots1`, origem `1e962062b0b6ee044592a932c15e7744d693493f`. Substitui só as etiquetas de MIF (2,10) e (15,27), tiles (186,33) e (147,84). Não inclui a amostra da coluna, que segue em branch própria. [Referência, produção e limites](arte/hammerfell39-roots1-v01/README.md).

## Amostra das raízes ROOTS2 — escopo autoral

Branch `feature/opcional-hammerfell39-roots2`, origem `5664fde03cf5bf9334fd175becf820e4d3b22363`. Substitui só as etiquetas de MIF (55,1) e (62,13), tiles (27,6) e (6,42). Independente das amostras da coluna e de ROOTS1, que seguem em branches próprias. [Referência, produção e limites](arte/hammerfell39-roots2-v01/README.md).

## Amostra do piso RFLOORC#2 — escopo autoral

Branch `feature/opcional-hammerfell39-piso-rfloorc2`, origem `5664fde03cf5bf9334fd175becf820e4d3b22363`. Reserva o **tileset 18**, cópia do 7 com o slot E próprio, acrescentado como última linha de `data/Tilesets.json`; o Map026 passa a usá-lo. Independente das amostras da coluna, ROOTS1 e ROOTS2. [Referência, produção e limites](arte/hammerfell39-rfloorc2-v01/README.md).

## Amostra da saída STAIRUP — escopo autoral

Branch `feature/opcional-hammerfell39-saida-stairup`, origem `5664fde03cf5bf9334fd175becf820e4d3b22363`. Troca só a imagem do evento `Saída · escada` por `!$Arena_Hammerfell39_StairUp_V01`, que é uma folha própria. Não usa o tileset 18 da amostra RFLOORC#2 e é independente das amostras da coluna, ROOTS1 e ROOTS2. [Referência, produção e limites](arte/hammerfell39-stairup-v01/README.md).

## Revisão técnica conjunta — branch de avaliação

As cinco referências remotas foram conferidas antes da combinação; todas correspondiam aos commits solicitados. Worktrees autorais estavam limpas e foram preservadas. Somente esta branch de revisão recebe os cinco merges; **develop/main permanecem nas revisões anteriores**. A integração técnica inicial do piloto não significa aprovação das propostas visuais.

[Auditoria de escopo e preservação](evidencias/hammerfell39-visuais-combinados/auditoria.json): SHAs completos, worktrees autorais, arquivos de runtime e referências protegidas. Remotos reconferidos ao concluir: develop `5664fde`, main `b404c51`, cinco fontes sem alteração.

| Branch autoral | Commit incorporado | Ocorrências conferidas, MIF → MV base zero |
| --- | --- | --- |
| `feature/opcional-hammerfell39-coluna` | `3c5ea8c` | NCOLUMN1 (54,29) → (30,90) |
| `feature/opcional-hammerfell39-roots1` | `671baaa` | ROOTS1 (2,10) → (186,33); (15,27) → (147,84) |
| `feature/opcional-hammerfell39-roots2` | `66c2587` | ROOTS2 (55,1) → (27,6); (62,13) → (6,42) |
| `feature/opcional-hammerfell39-piso-rfloorc2` | `b388ec8` | 31 células FLOR 8, incluindo (26,25), (58,11) e (7,26) |
| `feature/opcional-hammerfell39-saida-stairup` | `d133ad1` | Escada (42,10); imagem/evento central (66,34), interação desde (65–67,35), chegada (66,36) |

**Resolução dos conflitos:** o cadastro `FLATS` do gerador mantém coluna e ambos os tipos de raízes em uma única tabela. A sobreposição de ROOTS2 reutiliza os metadados `overhead` de ROOTS1 (mesmo X, Y−2 até Y; opacidade 150, retornando a 255 fora da faixa). Foi mantido **um único hook** de `Sprite_Character.updateOther`, ativo apenas no Map026 em sessão RAM e apenas para objetos com esses metadados. A tabela paralela de ROOTS2 deixou de ser necessária. Nenhum desenho foi alterado.

Os conflitos em Map026 e na configuração foram resolvidos **pela reconstrução com o gerador combinado**, e não mesclando manualmente arrays do mapa. As linhas de cobertura e seções autorais deste documento foram reunidas sem descartar os cinco históricos. Os comentários sobre propostas separadas nas seções autorais descrevem aquele momento; a matriz e esta seção descrevem a revisão atual.

**Reserva e arquivos compartilhados:** tileset **18** estava livre na base (registros 0–17). É cópia do 7 com o atlas RFLOORC#2 no slot E; os nove tiles de overlay têm flag 0, sem estrela, bloqueio ou dano. Cascalho na camada 0 e overlay na 1; camadas 2–5, regiões, água e colisões não mudaram. O registro 7 e todos os anteriores permanecem iguais. Só Map026 usa o 18. `data/MapInfos.json` e `js/plugins.js` permanecem iguais à base, sem entrada nova ou duplicação de plugin.

O delta de runtime fica restrito a `data/Map026.json`, `data/ArenaHammerfellDungeon39.json`, `data/Tilesets.json`, ao hook no módulo `js/plugins/Arena_HammerfellDungeon39.js` e às cinco exportações de imagem do piloto. Compartilhados de autoria: `tools/build-hammerfell-dungeon39.cjs`, `tools/test-hammerfell-dungeon39.cjs` (compatibilidade de comparação e nome de captura das propostas) e este documento. Há ainda os cinco conjuntos autorais de mestre, exportador, referências, evidências e testes. Fontes originais e snapshot da composição não foram reextraídos ou modificados. Não houve observação nova em DOS.

### Verificações desta combinação

Chrome **159.0.8154.110**, Windows, contextos descartáveis, servidores próprios em portas efêmeras. Nenhum save pessoal ou armazenamento de outra origem foi lido. As fixtures de campanha são construídas **no formato atual**, não saves históricos reais. Vitórias representativas do teste existente são controladas por HP zero; não avaliam dificuldade ou balanceamento.

- [Verificação conjunta das propostas](evidencias/hammerfell39-visuais-combinados/resultado.json): delta integral comparado à base, dois rebuilds byte a byte, cinco mestres/exportações idênticos aos commits autorais, ausência das etiquetas, colisão da coluna, quatro raízes passáveis nos dois eixos e transparência entrando/saindo da faixa. A inatividade do hook fora de RAM foi conferida por controle isolado do guard.
- [Teste existente do piloto sobre o resultado combinado](evidencias/hammerfell39-visuais-combinados/piloto/resultado.json): 9.065/9.072 tiles alcançáveis, sete bases sólidas; nenhuma aresta transitável em sentido único; 14 portas abrindo/fechando pelos dois lados; água e objetos; contatos de rato/goblin; RAM antes/depois de vitória; bloqueio de saves normais; cancelamento/saída/F5/reentrada; descarte dos ganhos e retomada da campanha isolada com bytes persistentes iguais. Perfil com debug desabilitado não oferece o piloto. Sem erros de página ou recursos faltantes.
- STAIRUP conserva os três tiles lógicos, diálogo, cancelamento e confirmação para o título. Não abre caminho para a campanha.

Os cinco testes autorais de proposta isolada e suas evidências foram preservados. Não foram reapresentados como testes conjuntos: suas expectativas de diff pressupõem a ausência das outras propostas (ROOTS2 isolado esperava opacidade 255). O teste conjunto acrescenta o contrato combinado, sem enfraquecer os controles históricos. Não se repetiu toda a campanha nem a avaliação visual do responsável.

Para reproduzir, na worktree da revisão, com Node/Playwright/Chrome disponíveis:

```powershell
$env:ARENA_PLAYWRIGHT = 'C:/Users/hplea/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright'
node tools/test-hammerfell39-visual-review.cjs
$env:ARENA_TEST_BASE = '5664fde03cf5bf9334fd175becf820e4d3b22363'
$env:ARENA_EVIDENCE_DIR = 'doc/evidencias/hammerfell39-visuais-combinados/piloto'
node tools/test-hammerfell-dungeon39.cjs
```

### Prévia local e roteiro para avaliação futura

Worktree: `D:\RPG Maker MV\Projects\Arena-worktrees\hammerfell39-visuais-combinados`. Usar ali `tools\arena-local.cmd start`, abrir **http://127.0.0.1:8774/**; `status` identifica pasta/PID e `stop` encerra somente essa instância. Não substituir um serviço de outra worktree na mesma porta. Procedimento, no-store e distinção de origens em [EXECUCAO_LOCAL.md](EXECUCAO_LOCAL.md). O diagnóstico automatizado usa outras portas efêmeras explicitamente isoladas. Nenhuma publicação no Pages foi solicitada ou executada.

1. Título → **Testes / Debug → Campanha e mapas → Hammerfell · dungeon 39 opcional (RAM)**. Na chegada, aproximar-se da escada; conferir o arco e a sobreposição na base. Enter abre o diálogo; Esc cancela e mantém a exploração.
2. **Esc → Dungeon 39: pontos e RAM → Coluna, sudoeste**. A coluna está três tiles a oeste do ponto. Dar a volta pela base e observar o personagem ao norte e ao sul.
3. Usar os pontos existentes e a [visão geral](evidencias/hammerfell39-visuais-combinados/piloto/00-visao-geral.png) para alcançar as raízes: **Canal oeste** para ROOTS2 em (27,6) e (6,42); **Ala nordeste** para ROOTS1 em (186,33); **Extremo sudeste** para ROOTS1 em (147,84). As coordenadas localizam os objetos, não indicam um trajeto em linha reta através das paredes. Passar embaixo e ao lado para comparar transparência e contato com paredes. Não foram acrescentados pontos técnicos.
4. Inspecionar o piso: painel em (114,78), MIF (26,25), na região a leste de **Passagem corrediça, sul**; outro em (171,81), MIF (7,26), na região de **Extremo sudeste**. O exemplar com braseiro em (18,36), MIF (58,11), fica na região de **Canal oeste** e conserva sua base sólida. O painel não abre e não concede itens.
5. Guardar em RAM, deslocar-se e carregar em RAM; sair pelo diálogo da escada ou pelo comando de retorno ao título. Nova entrada recria a sessão, sem ganhos anteriores. O menu normal de salvar permanece bloqueado.

As coordenadas são referências de inspeção, não novos destinos na campanha ou no mapa mundial. Capturas em escala 816×624:

![Escada e chegada](evidencias/hammerfell39-visuais-combinados/02-stairup.png)
![Coluna, personagem ao norte](evidencias/hammerfell39-visuais-combinados/04-coluna-norte.png)
![ROOTS1 translúcido](evidencias/hammerfell39-visuais-combinados/03-raiz-1-translucida.png)
![ROOTS2 translúcido](evidencias/hammerfell39-visuais-combinados/03-raiz-2-translucida.png)
![Piso do piloto](evidencias/hammerfell39-visuais-combinados/05-piso-1.png)

### Decisões visuais ainda pendentes

**Nenhuma das cinco propostas está aprovada.** Permanecem para orientação do responsável: coluna encobrindo o personagem ao norte; raízes com pouco contraste, apoio em teto invisível e contato com paredes; contraste do RFLOORC#2; contraste do arco STAIRUP e sobreposição na base da saída. São decisões visuais preservadas, sem variantes ou retoques nesta revisão. A única adaptação de combinação foi habilitar em ROOTS2 o mecanismo técnico já existente de ROOTS1.

Permanecem também os seis sorteios humanos sem assets, as 23 paredes sobre água sem passagem comprovada e as avaliações de fidelidade, navegação e balanceamento. O piloto continua opcional, exclusivamente no debug e em RAM; não integra os requisitos de fechamento do M02. Sem merge em develop/main, Pages, tag ou release. Aguardar orientação antes de ampliar a aplicação.
