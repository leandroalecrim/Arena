# Hammerfell · dungeon 39 — piloto opcional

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

- `node tools/build-hammerfell-dungeon39.cjs` gera Map026, ArenaHammerfellDungeon39.json e a entrada de MapInfos. Interrompe se o ID estiver ocupado, se um voxel não for previsto ou se alguma área ficar desconectada.
- `node tools/test-hammerfell-dungeon39.cjs` usa servidor próprio em porta efêmera e contexto Chrome descartável; não toca a porta canônica 8774. `ARENA_TEST_BASE` permite conferir a integração contra seu develop de origem; `ARENA_EVIDENCE_DIR` separa as evidências. [Resultado autoral](evidencias/hammerfell-dungeon39/resultado.json), preservado.

![Visão geral](evidencias/hammerfell-dungeon39/00-visao-geral.png)

## Integração pelo Codex principal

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

**Estado:** integração técnica pelo Git Flow, exclusivamente para inspeção no debug. Não entrou na campanha, no mapa mundial ou nos requisitos do M02. Permanecem as seis ocorrências humanas sem assets, placeholders de coluna/raízes/piso, escada provisória, 23 candidatos de água sob parede e avaliações de fidelidade, navegação, visual e balanceamento. Nenhuma espécie foi substituída, passagem aberta por suposição, arte gerada ou recompensa nova acrescentada. Testes manuais adiados; sem Pages, tag/release ou aprovação de conclusão.

## Amostra da coluna

Branch `feature/opcional-hammerfell39-coluna`, origem `678a5fc2154240b0ceaaa147e98f90be2c8bd2b4`. Substitui só a etiqueta da coluna em MIF (54,29), tile (30,90). As menções anteriores ao placeholder de coluna descrevem o estado na integração do piloto. [Referência, produção e limites](arte/hammerfell39-column-v01/README.md). Raízes, piso com alçapão, escada e inimigos humanos continuam pendentes.

## Amostra das raízes ROOTS1

Branch `feature/opcional-hammerfell39-roots1`, origem `1e962062b0b6ee044592a932c15e7744d693493f`. Substitui só as etiquetas de MIF (2,10) e (15,27), tiles (186,33) e (147,84). Não inclui a amostra da coluna, que segue em branch própria. [Referência, produção e limites](arte/hammerfell39-roots1-v01/README.md).

## Amostra das raízes ROOTS2

Branch `feature/opcional-hammerfell39-roots2`, origem `5664fde03cf5bf9334fd175becf820e4d3b22363`. Substitui só as etiquetas de MIF (55,1) e (62,13), tiles (27,6) e (6,42). Independente das amostras da coluna e de ROOTS1, que seguem em branches próprias. [Referência, produção e limites](arte/hammerfell39-roots2-v01/README.md).

## Amostra do piso RFLOORC#2

Branch `feature/opcional-hammerfell39-piso-rfloorc2`, origem `5664fde03cf5bf9334fd175becf820e4d3b22363`. Reserva o **tileset 18**, cópia do 7 com o slot E próprio, acrescentado como última linha de `data/Tilesets.json`; o Map026 passa a usá-lo. Independente das amostras da coluna, ROOTS1 e ROOTS2. [Referência, produção e limites](arte/hammerfell39-rfloorc2-v01/README.md).

## Amostra da saída STAIRUP

Branch `feature/opcional-hammerfell39-saida-stairup`, origem `5664fde03cf5bf9334fd175becf820e4d3b22363`. Troca só a imagem do evento `Saída · escada` por `!$Arena_Hammerfell39_StairUp_V01`, que é uma folha própria. Não usa o tileset 18 da amostra RFLOORC#2 e é independente das amostras da coluna, ROOTS1 e ROOTS2. [Referência, produção e limites](arte/hammerfell39-stairup-v01/README.md).
