# Hammerfell · dungeon 39 — piloto opcional

## Estado operacional — Mage masculino integrado tecnicamente

Esta seção prevalece sobre as contagens históricas abaixo. Integração em `feature/integracao-hammerfell39-mage`, baseada em `origin/develop 2fca833fffcb0307e1255501bbfe9fe36c6330cc`. Implementação funcional no commit `0aaa5df4a7750191afcaaa05ce72778063929db7`. Histórico de arte incorporado pelo merge `1519640`, vindo de `feature/opcional-hammerfell39-mage-queda` em `aa078677dca356eafa11f1e5bf3f6e8f7b23ebc6`. **O responsável aprovou explicitamente a queda nesse commit.** Permanecem as aprovações da espera `40e93c6`, mapa `0eb7f7e`, caminhada `a8ad2fb`, cajado `75115c0`, conjuração `a95c367` e reação `ff04d69`. Os registros originais de candidata são históricos e foram preservados; essa aprovação artística não aprova parâmetros, navegação ou balanceamento.

**Cobertura atual:** nove exemplares ativos (quatro ratos, quatro goblins e um Mage), dez sorteios preservados; cinco ocorrências de Spellsword continuam pendentes. O Mage ocupa a origem já sorteada `hammerfell39.sample.8.1`, MIF **(59,28)**, Map026 **(15,87)**; o ponto de referência do sorteio é MIF(60,27), não sua posição de spawn. Foi acrescentado depois dos oito eventos existentes para preservar seus IDs. Não houve novo sorteio, deslocamento de inimigos, alteração de geometria, porta, água, tesouro, encontro da campanha ou mapa mundial.

**Pesquisa consolidada:** [índice vigente do Mage](referencias/CONSOLIDACAO_PESQUISAS_MAGE.md), catálogo e inventário reunidos de `feature/opcional-referencia-mage-consolidacao` (`d6e87ad`). Revisão somente documental; integração técnica do Mage já publicada no Git em `main f33588f`/`develop 000bb24`. Nenhuma regra original pesquisada substitui os parâmetros abaixo. Testes manuais e balanceamento permanecem pendentes.

### Cadastro e limites provisórios

| Contrato | Configuração ativa somente no piloto |
| --- | --- |
| Banco | Enemy **19**, Troop **20**, nome `Mage`; troop de um membro, compatível com grupos runtime por origem |
| Atributos MV | Vida40, Mana24, ATQ10, DEF5, MAG4, MDF3, AGI8, SOR5; acerto físico90%. Base física do Warrior/Orc técnico existente; Mana24 permite quatro usos da magia existente e MAG4 é escolha técnica mínima para exercitar sua fórmula, sem equivalência numérica ao original |
| Ações | Skill1 `Atacar` (cajado visual, custo0) e skill10 `Dardo de fogo` (Mana6); condições sempre, rating5 para ambas, seleção e restrição de Mana nativas do MV. Sem regeneração, repertório original, resistência, nova IA ou habilidade |
| Recompensas | EXP0, ouro0, tabela técnica vazia derivada do Warrior RAM. Não há configuração de campanha. O fluxo automático mantém recibo por origem, inclusive vazio, sem reconfigurar as recompensas de ratos/goblins |
| Perseguição | Mesmo padrão compartilhado: Manhattan, detecção5, desistência10, velocidade4; patrulha original raio2/região4. Agrupamento preservado: **200ms/4tiles**, caminho local e sem propagação em cadeia |
| Mapa | Folha64×80, apoio76, três quadros por direção S/O/L/N; cópia binária da caminhada aprovada |
| Combate | Célula192×160, apoio152, atlas1152×800. Espera estática aprovada, golpe4, conjuração4, reação4, queda6. Orientação nativa à esquerda, sem espelhamento; demais perfis mantêm sua orientação anterior |
| Sincronização | Golpe: impacto no quadro2/tick24. Conjuração: quadro2/tick22, liberação visual aprovada. `skillMotions` opcional escolhe a apresentação; processamento de ação, Mana, efeito e resultado continua nativo, uma vez |

A reação é apenas apresentação: não adiciona invulnerabilidade nem cancelamento de ações. O gesto próprio de conjuração e as transições de dano/queda são **adaptações deliberadas**, não quadros observados no original. `MAGSPL` não foi encontrado no caminho original examinado; isso não prova impossibilidade. A aparência do cajado em repouso segue a interpretação aprovada. Consultar [pesquisa](MAGE_HAMMERFELL39_PESQUISA.md), [estados](MAGE_ESTADOS_ATAQUE_CONJURACAO.md) e [backlog de humanos](HUMANOS_DANO_DERROTA_ORIGINAL.md).

### Acesso e preservação

**Título → Testes / Debug → Campanha e mapas → Hammerfell · dungeon 39 opcional (RAM).** Pela entrada normal, o Mage fica no setor sudoeste da planta adaptada; o ponto existente `Coluna, sudoeste` também permite inspeção, seguindo para oeste até Map026(15,87). Não foi criado outro laboratório/acesso. Só o hub habilitado permite iniciar; o perfil público sem debug não oferece entrada. Não há viagem, marcador, quest ou ligação com a campanha/mapa mundial.

Salvar/carregar somente em RAM; slots normais bloqueados. Título, reinício ou descarte eliminam ganhos/estados técnicos. **Corpo persistente no mapa, loot no corpo, coleta parcial e reset especial continuam no backlog futuro**, com as dúvidas já registradas; a queda termina na pose de combate e o fluxo ativo continua removendo o evento e concedendo loot automático.

Spellsword v02 e `review/hammerfell39-visuais-combinados` permanecem separados. Coluna, ROOTS1/2, RFLOORC#2 e STAIRUP não foram importados. Continuam os placeholders, as23 passagens aquáticas não comprovadas e as avaliações manuais adiadas. Não houve geração/regeneração de arte. Nenhuma publicação no Pages, tag ou release nesta entrega; M02 permanece aberto.

### Reconstrução e evidências

`python tools/build-mage-runtime.py` organiza apenas pixels aprovados; o medidor compartilhado `tools/build-contact-formation-bounds.py` respeita `facing=left`, preservando a medição anterior dos demais inimigos; depois `node tools/build-hammerfell-dungeon39.cjs` reconstrói configuração e mapa. [Manifesto de exportação](arte/mage-v01/runtime-exports.json): hashes de fontes/saídas, linhas, âncoras e ponto de liberação. Não executar os exportadores históricos de geração para reconstruir o runtime.

[Auditoria de escopo e propostas preservadas](evidencias/hammerfell39-mage-integracao/auditoria.json). Verificações focais: [isolamento e circulação](evidencias/hammerfell39-mage-integracao/isolamento/resultado.json), [Mage individual/grupo](evidencias/hammerfell39-mage-integracao/funcional/resultado.json). Usam servidor efêmero, perfil descartável e fixtures controladas atuais; não são saves históricos, saves pessoais ou avaliação manual. Ações forçadas nativas e RNG fixo servem para medir custo/efeito, não para validar variedade ou balanceamento. O teste do piloto retoma uma campanha controlada antes/depois, verifica14 portas pelos dois lados,9065/9072 tiles (sete bases sólidas), RAM, descarte e ocultação pública. O teste focal verifica12 quadros, sincronização, reação/queda, grupo misto e recibos. [Reconstruções combinadas e identidade de pixels](evidencias/hammerfell39-mage-integracao/reconstrucao.json) também conferem o medidor compartilhado. As [tentativas de automação](evidencias/hammerfell39-mage-integracao/funcional/tentativas-automacao.json) registram correções da fixture/orquestração, sem ajustar o jogo para passar. Validador de movimentos e testes do timeline são verificações adicionais do contrato; nenhuma suíte completa é declarada aprovada.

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
| Escada STAIRUP | Pendente de asset | Usa provisoriamente a escada de madeira de Fang Lair, que diverge do arco de pedra |
| Coluna NCOLUMN1 (1) e raízes ROOTS1/2 (4) | Pendente de asset | Etiqueta "sem arte" no lugar exato; coluna bloqueia, raízes não |
| Piso com alçapão RFLOORC#2 (31 células) | Pendente de asset | Trecho de piso mais claro como marcador; desenho do alçapão ausente e sem função inferida |
| Spellsword (5 sorteios) e Mage (1) | Pendente de asset | Não substituídos por outra criatura; posições guardadas em `sample.rolls` |
| Tesouros | Não há fonte | Nenhum tesouro fixo nos dois blocos. Nada foi criado |
| Descanso | Não há fonte | Nenhuma plataforma elevada na planta. Nada foi cadastrado |
| Visual, ritmo, legibilidade e dificuldade | Pendente de avaliação manual | Testes do responsável continuam adiados |

## Encontros: amostra, não distribuição canônica

**Pesquisa documental integrada, sem alteração do piloto:** [Mage/MAG](MAGE_HAMMERFELL39_PESQUISA.md), [ataque e conjuração](MAGE_ESTADOS_ATAQUE_CONJURACAO.md), [dano/derrota dos humanos e backlog futuro](HUMANOS_DANO_DERROTA_ORIGINAL.md), [Spellsword LTR/CHN](SPELLSWORD_FAMILIA_LTR_CHN.md). Os seis sorteios humanos continuam pendentes de assets funcionais, sem substituição ou cadastro. Spellsword v02 (`c653c9d`, candidata) e a combinação de coluna/raízes/piso/STAIRUP (`84c7507`) permanecem **em branches separadas**, sem merge ou aprovação visual. Os registros de pendências abaixo descrevem o runtime ativo; amostras visuais externas não as concluem.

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
