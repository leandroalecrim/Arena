# Stonekeep — WARDROBE: primeira amostra visual

**Atualização posterior:** o responsável aprovou a imagem e as proporções de `a2314e605bb7aec222f7bc8bee1e6dc13bfde8c2`. Os pixels permanecem intactos; o [protótipo técnico isolado](STONEKEEP_WARDROBE_PROTOTIPO.md) avalia ancoragem, oclusão e base, sem aprovar por associação o contrato físico ou as 14 posições. O texto abaixo preserva o registro histórico da produção e seu estado naquela ocasião.

**Uma candidata aguardando avaliação da imagem e da base física.** Branch `feature/m02-stonekeep-wardrobe-amostra`, base develop `33c879cb15ff7067d4a27d202137baa0ae936efb`, com TABLE1 e TABLE3 já integradas. Nenhum armário foi cadastrado, distribuído ou tornado sólido. A campanha continua com 55/194 adereços representados; esta proposta não acrescenta cobertura funcional.

[Preview identificado como montagem](arte/stonekeep-wardrobe-v01/preview.png) · [comparação de reuso](arte/stonekeep-wardrobe-v01/comparacao.png) · [candidata PNG](../art/candidates/stonekeep-wardrobe-v01/wardrobe-south.png) · [mestre](../art/masters/stonekeep-wardrobe-v01/wardrobe-source.png).

## Referência original e decisão de reuso

WARDROBE.IMG, registro de 7.924 bytes de GLOBAL.BSA, offset 15.393.756, imagem 86×92, cabeçalho (35,4,86,92,0,7912). Os dois primeiros valores são offsets gráficos, não coordenadas MIF. SHA256 do recurso `570d425f3ad328ed04ba4c6604ca0069fef0532a15154c4e3c27760f2f6a9c56`. Registro 48 de STKEEP1.INF e MAP1 0x8030 nas 14 posições. [Fontes, hashes e correspondências](arte/stonekeep-wardrobe-v01/sources.json).

A referência mostra móvel fechado, duas folhas verticais, painéis ornamentados, cornija larga e saliente e base escalonada com apoios baixos. É um flat frontal: não comprova orientação sul na planta, construção das costas, profundidade física, articulação, uso ou conteúdo. Madeira castanha envelhecida é interpretação visual coerente; espécie, entalhe exato, número dos apoios ocultos e ferragens não ficam estabelecidos por esses pixels.

| Candidato consultado | Estado real | Diferença / decisão |
| --- | --- | --- |
| Estante da Guilda, Arena_Winterhold_Guild_V01_D, rect(0,0,96,144) | Ativa na amostra técnica; avaliação visual adiada | Prateleiras abertas com livros/objetos. Não preserva duas portas, painéis e base; reuso rejeitado |
| Trono de Rihad, Arena_Rihad_Interiors_V01_D, rect(0,144,96,144) | Ativo; avaliação visual dos interiores adiada | Assento, espaldar e tecido; outro móvel, não armário. Reuso rejeitado |
| Catálogos de móveis da Guilda/Rihad e objetos M02 | Não foi identificado armário fechado correspondente nos conjuntos consultados | Balcões, mesas e estantes não comprovam equivalência. Não se afirma inspeção visual de todos os pixels de todos os atlas |
| TABLE1/TABLE3 | Imagens e contratos aprovados, integrados; teste manual integrado adiado | Usadas somente como referências de acabamento/câmera, não como candidatos de reuso ou fonte de pixels da nova peça |

**Escolha:** uma nova pintura independente com duas portas fechadas. Uma chamada de `image_gen` nativa, conforme skill `imagegen`; sem desenho procedural substitutivo, variantes ou regeneração. A comparação completa com pixels originais fica somente em `tmp/stonekeep-wardrobe/comparacao-original.png`, ignorada pelo Git. A prancha versionada descreve a referência sem distribuir seus pixels. Nenhum pixel original entrou na pintura ou nos assets ativos.

## Única candidata e contrato proposto

- Canvas **144×144 RGBA**, frente **sul**, uma vista representativa. Sem parede, piso, sombra projetada ou adereços incorporados. Móvel independente, não peça exclusivamente de parede.
- Extensão alfa **105×124**, bbox **(19,18,124,142)**. Apoio inferior visível **y142**, última linha ocupada y141. Margens: 19 px esquerda, 20 direita, 18 acima e 2 abaixo.
- Âncora proposta **(72,144)**, no centro inferior do canvas. Em hipótese de colocação futura: evento visual na coordenada lógica central (x,y), offset (0,0), origem do canvas no mundo `(48×(x−1),48×(y−2))`. Sem mover a posição original.
- **Base física proposta, não aprovada nem implementada:** três células horizontais por uma vertical, `(x−1,y),(x,y),(x+1,y)`, rect local **(0,96,144,48)**. Reserva conservadora explícita do volume do armário independente; não recorte calculado do alfa, não decisão sobre passagem sob o móvel e não herança automática do contrato de TABLE3. Profundidade, folga e circulação exigem protótipo próprio após decisão visual.
- O consumidor ativo aceita frames 96×96/TABLE1 e 144×96/TABLE3; não foi estendido a 144×144. Este PNG não está pronto para cadastro sem validação localizada do consumidor/ancoragem.
- Topo e cornija têm eixos alinhados à grade, sem face lateral diagonal dominante. A profundidade do topo é discreta; câmera/altura relativa precisam de avaliação. O corpo é um pouco mais esguio que o flat original; não foi deformado para forçar a mesma razão largura/altura.
- A leitura de duas folhas, emenda central, molduras e apoio foi conferida em 1:1. Arabescos, marcenaria e definição dos apoios são interpretação artística. Não se atribui raça/região específica à ornamentação, fechadura funcional, equipamento, recipiente ou loot.

A [montagem](arte/stonekeep-wardrobe-v01/preview.png) usa um recorte vazio de captura existente de Stonekeep e a pose sul da Bretã ativa, sem redimensionar o personagem. Ambos têm o apoio visual alinhado em y142; a altura ocupada do personagem é 56 px, a do armário 124 px. A proporção ~2,2× é escolha desta candidata, não medida original do mundo. Mostra 1:1, ampliação nearest 2×, alfa sobre fundo claro e diagrama separado da base sugerida. Não é screenshot de armário funcional, novo mapa, teste de colisão ou prova de encaixe.

## Quatorze referências consultadas — sem colocação

Projeção existente, base zero: `Map015=(3+3×(89−MIFx),3+3×MIFy)`, X espelhado. Inventário, registro INF e cache MAP1/FLOR existentes reutilizados. Nas três células da fileira de apoio sugerida, os dados atuais indicam região 4; isso é uma antecipação dimensional, **não validação de acesso, sobreposição, circulação ou encaixe**. Nenhuma rota foi investigada.

| MIF | Map015 | Estado |
| --- | --- | --- |
| (26,11) | (192,36) | Inventariada; não cadastrada |
| (29,11) | (183,36) | Inventariada; não cadastrada |
| (49,11) | (123,36) | Inventariada; não cadastrada |
| (51,11) | (117,36) | Inventariada; não cadastrada |
| (55,11) | (105,36) | Inventariada; não cadastrada |
| (22,16) | (204,51) | Inventariada; não cadastrada |
| (58,16) | (96,51) | Inventariada; não cadastrada |
| (27,23) | (189,72) | Inventariada; não cadastrada |
| (29,23) | (183,72) | Inventariada; não cadastrada |
| (48,23) | (126,72) | Inventariada; não cadastrada |
| (52,23) | (114,72) | Inventariada; não cadastrada |
| (55,23) | (105,72) | Inventariada; não cadastrada |
| (43,61) | (141,186) | Inventariada; não cadastrada |
| (35,67) | (165,204) | Inventariada; não cadastrada |

Não há variantes laterais/traseira. O flat não determina a frente de cada ocorrência; direções futuras e conflito com paredes/objetos dependerão de tarefa posterior autorizada. Não se alterou geometria para acomodar a candidata.

## Processo, rastreabilidade e verificações

[Prompt efetivo e referências por papel](arte/stonekeep-wardrobe-v01/prompts.json) · [mestre/exportação/transformações/hashes](arte/stonekeep-wardrobe-v01/manifest.json) · [validação focal](arte/stonekeep-wardrobe-v01/validacao.json).

Mestre gerado 1212×1298 RGBA, copiado do resultado nativo para art/masters; cópia padrão do serviço preservada. A ferramenta não expôs modelo ou seed, não foram inventados. A candidata vem do bbox alfa>8 com dois pixels de margem, crop(71,18,1129,1266), redução proporcional para 105×124 com alfa pré-multiplicado/Lanczos e composição em (19,18) no canvas 144×144. Sem rotação, recoloração, distorção por eixo, pintura de código ou inclusão de piso. O mestre contém poeira periférica de alfa mínimo (máximo 1 na borda); o recorte exclui essa periferia sem cortar o desenho significativo. Interior e mestre preservados.

Reprodução: `python tools/prepare-stonekeep-wardrobe-sample.py`, Pillow e caches originais canônicos. A raiz de consulta é resolvida por git-common-dir, ou `ARENA_REFERENCE_ROOT`; `ARENA_ORIGINAL` permite apontar à instalação, somente lida. O código apenas decodifica referência focal com leitor já existente, organiza/exporta a pintura e as pranchas. Não escreve em img/, data/, js/, mapas ou geradores.

Conferidos alfa real, margens, apoio, ausência de recortes significativos, leitura das portas em 1:1, contraste sobre piso/fundo claro, JSON/vínculos/hashes e reprodução estável. A validação técnica não aprova câmera, proporção, acabamento ou base. Sem reconstrução, browser, teste de campanha, interação, save/load ou verificação funcional: nada disso se justifica por esta proposta visual.

## Armazenamento e preservação

Uma única worktree atende a proposta e as 14 referências. **Preservar enquanto aguarda avaliação**, assim como as demais propostas; não executar limpeza geral. Mestre/candidata/pranchas/registros em art/ e doc/ são selecionados e versionados. `tmp/stonekeep-wardrobe` contém referência original focal, comparação completa e inspeção reduzida; somente consulta local, ignorada, retenção até avaliação/decisão explícita. Caches canônicos existentes continuam somente lidos e não duplicados. Não se copiou instalação, mapa completo por caso ou perfil de teste.

TABLE1/TABLE3 e contratos ativos, tochas, barris, bagagens, chave/cinco fechaduras/Forçar, pergaminho, MQ02, mapas, runtime, colisões, encontros, loot e saves permanecem intactos. Nenhum diagnóstico bloqueado reaberto. Branch de proposta somente, sem merge em main/develop ou substituição de asset ativo. Demais propostas visuais e seleção mundial separadas, Claude pausado, testes manuais/M02-BAL adiados sem aprovação presumida. Pages congelado em `mq02-test-42bd59e`, fonte `42bd59eeae94b13a634d9976557a75d0b357252f`. Sem Pages, tag/release, fechamento de Stonekeep/M02 ou início de outra tarefa.
