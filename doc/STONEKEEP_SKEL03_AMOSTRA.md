# Stonekeep — primeira amostra de SKEL03.IMG

**Decisão posterior do responsável:** imagem aprovada em `d7c65bb0bf0e357bb9eaaa6edba87337db81525a`. Contrato de ancoragem/transitabilidade e nove colocações continuam em avaliação no [protótipo isolado](STONEKEEP_SKEL03_PROTOTIPO.md). Nenhum pixel foi alterado.

Registro histórico da amostra inicial: **candidata aguardando avaliação visual**; naquele momento imagem, escala, ancoragem, transitabilidade e futuras colocações não estavam aprovadas. Branch `feature/m02-stonekeep-skel03-amostra`, criada de develop `d543449085c291de6ef8005e7c9e4397e0b72050`; main consultada `61fc7ac93f289b91725562e9c8fc5a2063240dcf`.

Uma única pintura nova, uma orientação, fora de `img/`, sem cadastro ou distribuição. A direção continua **ortogonal**. A disposição oblíqua do esqueleto é uma pose dentro do plano horizontal, não câmera isométrica. Nenhuma alteração de motor, arquitetura ou escopo.

## Referência original e comparação de reuso

SKEL03.IMG, flat45 de STKEEP1.INF, MAP1 `0x802d`, imagem original **94×42**. Recurso em GLOBAL.BSA, offset11848531/tamanho3960; SHA-256 `58f890086d4c6a8b90cd64634d5fbadede956af535b55010946337631c56d874`. Cabeçalho `(128,88,94,42,0,3948)`; os dois primeiros valores são offsets gráficos, não coordenadas MIF.

A referência tem **crânio a oeste/esquerda**, tronco à esquerda do centro e corpo oblíquo até os pés a sudeste. Os membros são assimétricos: pernas menos recolhidas e desencontradas, uma mais estendida, outra dobrada para cima; braço próximo à cabeça dobrado para baixo. Esse arranjo difere de SKEL01 mesmo depois de imaginar um espelhamento. Os poucos pixels não determinam cada dedo, articulação oculta ou conexão sobreposta; o detalhamento anatômico pintado é interpretação, sem ser apresentado como dado extraído.

| Referência/candidato de reuso | Estado e decisão |
|---|---|
| SKEL01 ativa, imagem `6ec0336`, contrato `d1bf103`, distribuição `448a113` | Imagem/contrato aprovados; avaliação manual integrada adiada. Crânio no lado oposto e pernas mais recolhidas. **Reuso recusado**: espelhar não reproduz a pose. Mestre usado somente para acabamento/material, sem copiar pixels ou seus fragmentos azul/castanho. |
| Quadro final da derrota do inimigo Esqueleto | Asset ativo de combate; câmera lateral, silhueta baixa, membros sobrepostos. **Reuso recusado**. Aprovação do inimigo não aprova adereço de cenário. |
| Ossos soltos de Arena_M03_Circulation_V01 | Ativos em amostras técnicas; avaliação visual adiada. Não formam o corpo articulado de SKEL03. **Reuso recusado**. |

Escolha: uma nova pintura dark fantasy de ossos secos cinza-marfim, com desgaste e volume coerentes com SKEL01 aprovada. Sem equipamento, roupa, sangue, ferimentos explícitos, elementos mágicos ou props acrescentados. Não é uma variante do inimigo ou um recurso para o futuro sistema de cadáveres.

[Prancha comparativa versionada](arte/stonekeep-skel03-v01/comparacao.png): original descrito, sem incorporar pixels originais ao Git; demais candidatos e amostra em 1:1 e2× nearest. A prancha completa com o original está somente em `tmp/stonekeep-skel03/comparacao-original.png`, ignorada pelo Git. [Fontes, hashes e estados de aprovação](arte/stonekeep-skel03-v01/sources.json).

## Nove ocorrências confirmadas, sem colocação

Inventário existente conferido contra o registro flat45, cache MAP1/FLOR e projeção vigente: `Map015=(3+3×(89−MIF.X),3+3×MIF.Y)`, X espelhado. Consulta somente de identidade/coordenadas, sem investigação de circulação ou encaixe individual.

| MIF | Map015 |
|---|---|
| (38,10) | (156,33) |
| (34,12) | (168,39) |
| (35,18) | (165,57) |
| (12,28) | (234,87) |
| (17,43) | (219,132) |
| (40,54) | (150,165) |
| (25,57) | (195,174) |
| (69,79) | (63,240) |
| (71,87) | (57,264) |

Não foram reservados IDs, criados eventos, alterados contratos ou posicionados objetos. A cobertura ativa permanece **65/194 adereços**; esta candidata não conta como representação entregue na campanha.

## Dimensões e proposta física separada

| Campo | Proposta desta amostra |
|---|---|
| Canvas | 96×96 px, RGBA realmente transparente |
| Extensão visual | 80×34 px; bbox alfa `[8,60,88,94]` |
| Orientação | Crânio a oeste; pés a sudeste; uma pose oblíqua no plano horizontal |
| Âncora local proposta | `(48,96)` |
| Apoio visual | Limite inferior y94; última linha ocupada y93, sem sombra/piso incorporados |
| Margens | 8 px em cada lateral, 60 px superiores e2 px inferiores |
| Plano visual proposto | Rect local `(0,48,96,48)`, dois tiles na mesma fileira |
| Proposta física | Adereço plano transitável, **nenhuma célula sólida**; ainda sem implementação ou aprovação |
| Hipótese de montagem futura | Ponto lógico no tile oeste `(x,y)`, offset visual `(+24,0)`, a avaliar em protótipo próprio |

O canvas e a hipótese de alinhamento compatibilizam uma largura par com a grade de48 px. A ocupação visual não é uma base sólida2×1. A proposta transitável é decisão a avaliar por sua própria finalidade e encaixe, **não dedução do alfa, comprovação da física original ou aprovação herdada de SKEL01**. Não houve teste de colisão, interação, save ou travessia nesta entrega visual.

A forma pintada é proporcionalmente exportada: não foi comprimida para reproduzir exatamente a razão94:42 do original. A silhueta escolhida ocupa80×34; articulações/ossos pequenos ficam simplificados na leitura1:1. A correspondência exata de dedos e de membros parcialmente sobrepostos permanece interpretação artística para avaliação.

## Produção e verificações

- [Mestre](../art/masters/stonekeep-skel03-v01/skel03-source.png): 1876×838, gerado em **uma chamada nativa image_gen**, com fundo transparente. O original retornado pelo serviço foi preservado e a cópia selecionada está no projeto.
- [Única candidata](../art/candidates/stonekeep-skel03-v01/skel03-head-west.png): exportação96×96, fora de `img/`.
- [Preview identificado como montagem](arte/stonekeep-skel03-v01/preview.png): piso e personagem ativos, ao lado da peça em escala1:1, com ampliação proporcional2×. Não é adereço funcional em execução nem prova de travessia.
- [Prompt efetivo e papéis das referências](arte/stonekeep-skel03-v01/prompts.json), [manifesto de transformações/hashes](arte/stonekeep-skel03-v01/manifest.json), [verificações](arte/stonekeep-skel03-v01/validacao.json) e [conferência de entrega](arte/stonekeep-skel03-v01/verificacao-entrega.json).
- [Preparador técnico](../tools/prepare-stonekeep-skel03-sample.py): organiza/exporta imagens e pranchas; não desenha ossos ou substitui geração artística por procedimento.

O exportador usa o bbox do mestre com alfa maior que8, acrescido de2 px: `(18,11,1861,802)`. Redimensionamento **uniforme** em alfa pré-multiplicado/Lanczos para80×34, inserção em `(8,60)` no canvas. Sem espelhamento, rotação, recoloração ou remoção de partes do corpo. Os hashes reais do mestre, candidata, referências exatas de entrada e pranchas estão no manifesto/fontes.

Foram conferidos orientação, pose distinta, transparência, margens, apoio, ausência de recortes e legibilidade1:1 sobre piso existente e fundo claro. A comparação de acabamento com SKEL01 é visual, não aprovação do responsável. Não foram executadas reconstruções ou testes de campanha. Nenhum asset ativo ou pixel de SKEL01 foi alterado.

## Armazenamento e preservação

Uma única worktree: `D:\RPG Maker MV\Projects\Arena-worktrees\m02-stonekeep-skel03-amostra`, retida enquanto aguarda avaliação. Reutilizados em somente leitura os caches canônicos `Arena/tmp/original-review` e `Arena/tmp/stonekeep-review` e as extrações existentes em `Arena-worktrees/m02-stonekeep-skel01-amostra/tmp/stonekeep-skel01`. Essa referência anterior é dependência explícita, com hashes; não retirar sua origem sem migrar e validar os consumidores. `ARENA_SKEL_REFERENCE_ROOT` permite indicar outra localização previamente validada, sem duplicar caches por padrão.

`tmp/stonekeep-skel03` contém somente a comparação local com o original e o recorte/ampliação de revisão do inimigo. Saídas ignoradas, identificadas e retidas durante a avaliação. Pixels originais não são versionados; nenhum cache, instalação, perfil ou cópia completa foi duplicado por captura. Nenhuma limpeza geral.

Preservados pixels/contratos/dez ocorrências de SKEL01, TABLE1/TABLE3, DEADBODY coletáveis, mapas, runtime, quests, recompensas e saves. Sem cadastro de SKEL03, colisão, inimigo, animação, interação, loot ou sistema de cadáveres. WARDROBE continua sem distribuição: imagem/transparência aprovadas, nichos físicos pendentes. Demais propostas visuais e seleção mundial separadas; Claude pausado. Pages congelado em `mq02-test-42bd59e`, fonte `42bd59eeae94b13a634d9976557a75d0b357252f`. Sem merge em develop/main, Pages, tag, release ou fechamento de Stonekeep/M02. Testes manuais adiados, sem aprovação presumida. Nenhuma próxima tarefa iniciada.
