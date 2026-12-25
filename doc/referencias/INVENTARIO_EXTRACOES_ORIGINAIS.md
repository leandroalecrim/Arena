# Inventário das extrações existentes do Arena

23/12/2026, atualizado no mesmo dia com as pesquisas do Mage. Lista o que já foi extraído do jogo original, onde está e como refazer. Nada foi extraído de novo.

O manifesto completo, com caminhos registrados, origem, comando e limitações de cada conjunto, está em [inventario-extracoes.json](inventario-extracoes.json). O uso para inimigos humanos está no [catálogo de Mage e Spellsword](CATALOGO_HUMANOS_MAGE_SPELLSWORD.md).

## Resumo

- **55 conjuntos cadastrados:**52 históricos,1 CHN,1 LTR e1 conjunto de camadas humanas. Esta atualização reproduziu somente SWORD/AXE/MACE/SHIELD; não houve nova auditoria geral dos diretórios históricos.
- **Os pixels originais são temporários.** Ficam em pastas `tmp/` ignoradas pelo Git e não chegam a um clone. O que o Git guarda são hashes, manifestos, pesquisas e parte das ferramentas.
- **MAG está completa:**84 quadros. **CHN completa e reproduzível:**14 arquivos/72 quadros originais, nos dois gêneros. A contagem anterior de14 quadros é histórica, preservada no catálogo/Git. **LTR completa e reproduzível:**14 arquivos/72 quadros originais nos dois gêneros; o quadro isolado anterior é referência histórica.
- **Não há captura nem vídeo do Mage ou do Spellsword** em execução no original.

**Camadas humanas completas/reproduzíveis:**8 arquivos/36 quadros dos prefixos01/11, incluindo18 quadros SHIELD. São referências locais, não evidência de equipamento ou desenho, composição de personagens ou produção artística.

## Arquivos originais

Instalação somente leitura em `D:/SteamLibrary/steamapps/common/The Elder Scrolls Arena/ARENA`. O executável traz o texto `ARENA CD-ROM V1.07`.

| Arquivo | Bytes | SHA-256 | Papel |
| --- | ---: | --- | --- |
| `ACD.EXE` | 174.429 | `40dfed48a66154feeda2dc33b9549570b4392874750101f264e7de25ece98a7d` | Executável; versão gravada: ARENA CD-ROM V1.07 |
| `GLOBAL.BSA` | 16.802.136 | `345385c1565d9ca73e2d59d71a422498135485e2d01d4df66355ed804209042d` | Arquivo com 2.441 recursos |
| `PAL.COL` | 776 | `e2ac903f3580024ed5a50b03066786a52d48558f2a326d898693803c9044641a` | Paleta usada nas decodificações |
| `SPELLSG.65` | 10.880 | `25f50131451eb406ef7222a1839da9e1ba3326db17370a1ea2cfabd7052db364` | Registros de magias |
| `SPELLS.LST` | 10.880 | `25f50131451eb406ef7222a1839da9e1ba3326db17370a1ea2cfabd7052db364` | Idêntico a SPELLSG.65 nesta instalação |
| `SPELLMKR.TXT` | 3.942 | `c4b3372a1ef20e394b2a9c4588337fd0d86832117f3b4b55822025188177f648` | Texto da criação de magias |
| `exe-unpacked.bin` | 305.520 | `8999c88aef7a55c7d45b0da7383457b2d81e1824509036a8f9032be80ae981ca` | ACD.EXE descompactado, derivado local em `tmp/warrior` |

No levantamento do autor, os455 hashes de recursos registrados nos33 arquivos `sources*.json` de `doc/arte` foram comparados com essa instalação e conferiram. Esta revisão preserva esse resultado e verifica a consistência dos manifestos, sem repetir a leitura da instalação ou alegar reprodução independente.

## Como ler as tabelas

- **Local:** `tmp/...` e `doc/...` ficam em `D:/RPG Maker MV/Projects/Arena`. Quando há um nome antes de `tmp`, é a worktree; o caminho completo está no JSON.
- **Arquivos:** total da pasta, que pode incluir vídeos e testes do próprio projeto.
- **Ferramenta versionada:** o Git tem o programa que recria as imagens.
- **Script local ignorado pelo Git:** o programa existe só na pasta temporária.
- **Só confere:** há ferramenta versionada para hashes e índices, mas não para recriar as imagens.

As ferramentas versionadas de verificação **regravam arquivos em `doc/`**. Rode-as somente em worktree própria.

## Inimigos humanos

| Local | Arquivos | Conteúdo | Reprodução | Manifesto |
| --- | ---: | --- | --- | --- |
| `tmp/warrior` | 88 | exe-unpacked.bin (305.520 bytes, base de toda a leitura de código) e quadros PLT do Warrior; quadros de vídeo do projeto | script local ignorado pelo Git | [warrior-v01/sources.json](../arte/warrior-v01/sources.json) |
| `mage-pesquisa: tmp/mage-amostra` | 113 | 84 quadros MAG (18 arquivos, dois gêneros); SWORD, AXE e MACE nos dois gêneros; pranchas consulta-identidade, consulta-masculina, consulta-feminina, front, weapons, m-*, f-* | ferramenta versionada | [mage-v01/sources.json](../arte/mage-v01/sources.json) |
| `tmp/spellsword-chn` na worktree corrente | 72 | CHN completa:60 quadros de caminhada,6 ataque e6 arco; sem retoque, arma separada ou temporização | ferramenta versionada `python tools/extract-spellsword-chn.py` | [extração CHN](../evidencias/spellsword-chn-extracao.json) e [revisão técnica](../evidencias/revisao-extracao-chn.json) |
| `tmp/spellsword-ltr` na worktree corrente | 72 | LTR completa:60 caminhada,6 ataque e6 arco; diferença original das mangas femininas mantida; sem retoques | ferramenta versionada `python tools/extract-spellsword-ltr.py` | [extração LTR](../evidencias/spellsword-ltr-extracao.json) e [revisão técnica](../evidencias/revisao-extracao-ltr.json) |
| `tmp/humanos-camadas` na worktree corrente | 36 | SWORD6, AXE6, MACE6 e SHIELD18; frontal, origens e recortes preservados; sem composição | ferramenta versionada `python tools/extract-human-layers.py` | [extração das camadas](../evidencias/humanos-camadas-extracao.json) e [revisão técnica](../evidencias/revisao-extracao-camadas-humanas.json) |
| `tmp/spellsword-amostra` | 14 | 11 quadros: 01CHNATT 0–2, 01SWORD 0–2 e o quadro 0 de 01 a 05CHNWLK. A prancha ref/consulta-CHN.png acrescenta 01CHNWLK 2, 11, 13 e 15CHNWLK 0, 11CHNATT 1, 01CHNBOW 0, 01AXE 1, 01MACE 1 e um único quadro LTR (01LTRWLK 0). Dois patches da branch da amostra | sem script localizado | [spellsword-v01/sources.json](https://github.com/tjsp-lalecrim/Arena/blob/17f5a1bac5c9a7349ed0747064cae477f42458e9/doc/arte/spellsword-v01/sources.json) |
| `spellsword-v02: tmp` | 4 | Quatro montagens usadas como entrada da geração da v02: original-identity, battle-style, map-camera e battle-export-review | sem script localizado | [spellsword-v02/generation.json](https://github.com/tjsp-lalecrim/Arena/blob/c653c9d63dc43d55e3611b937e3ecf05e2c1f27e/doc/arte/spellsword-v02/generation.json) |
| `mage-amostra-v01: tmp` | 3 | acabamento-ativo.png e map-camera.png, entradas de estilo e câmera | sem script localizado | [mage-v01/generation.json](https://github.com/tjsp-lalecrim/Arena/blob/a8ad2fb497c1f01eb08e776db93b9128866e9cf5/doc/arte/mage-v01/generation.json)<br>[mage-v01/map-generation.json](https://github.com/tjsp-lalecrim/Arena/blob/a8ad2fb497c1f01eb08e776db93b9128866e9cf5/doc/arte/mage-v01/map-generation.json) |
| `mage-caminhada-v01: tmp` | 1 | camera-layout.png; cópia versionada em walk-camera-reference.png | sem script localizado | [mage-v01/walk-generation.json](https://github.com/tjsp-lalecrim/Arena/blob/a8ad2fb497c1f01eb08e776db93b9128866e9cf5/doc/arte/mage-v01/walk-generation.json) |
| `mage-ataque-cajado-v01: tmp` | 4 | MAGSTF-consulta.png, com os três quadros masculinos do ataque com cajado; entradas de acabamento e contato | sem script localizado | [mage-v01/staff-attack-generation.json](https://github.com/tjsp-lalecrim/Arena/blob/aa078677dca356eafa11f1e5bf3f6e8f7b23ebc6/doc/arte/mage-v01/staff-attack-generation.json)<br>[mage-v01/staff-attack-original-check.json](https://github.com/tjsp-lalecrim/Arena/blob/aa078677dca356eafa11f1e5bf3f6e8f7b23ebc6/doc/arte/mage-v01/staff-attack-original-check.json) |
| `mage-conjuracao-v01: tmp` | 4 | MAGSPL-consulta.png, com os três quadros masculinos; entradas de apoio e pega | sem script localizado | [mage-v01/cast-generation.json](https://github.com/tjsp-lalecrim/Arena/blob/aa078677dca356eafa11f1e5bf3f6e8f7b23ebc6/doc/arte/mage-v01/cast-generation.json)<br>[mage-v01/cast-original-check.json](https://github.com/tjsp-lalecrim/Arena/blob/aa078677dca356eafa11f1e5bf3f6e8f7b23ebc6/doc/arte/mage-v01/cast-original-check.json) |
| `mage-dano-v01: tmp` | 4 | Entradas de continuidade da reação ao dano | sem script localizado | [mage-v01/hurt-generation.json](https://github.com/tjsp-lalecrim/Arena/blob/aa078677dca356eafa11f1e5bf3f6e8f7b23ebc6/doc/arte/mage-v01/hurt-generation.json) |
| `mage-queda-v01: tmp` | 5 | Entradas de continuidade e guia técnica do cajado | sem script localizado | [mage-v01/fall-generation.json](https://github.com/tjsp-lalecrim/Arena/blob/aa078677dca356eafa11f1e5bf3f6e8f7b23ebc6/doc/arte/mage-v01/fall-generation.json) |

As sete pastas de referência de geração pertencem às worktrees visuais do Codex e são somente leitura.

## Leitores e índices comuns

| Local | Arquivos | Conteúdo | Reprodução | Manifesto |
| --- | ---: | --- | --- | --- |
| `tmp/original-review` | 151 | index.json com nome, posição e tamanho das 2.441 entradas do GLOBAL.BSA; decode-consult.py (RLE, CFA, DFA, IMG, SET); decode-map.py (MIF); rato, texturas e textos do início | script local ignorado pelo Git | [m01-14/fontes-e-topologia.json](../evidencias/m01-14/fontes-e-topologia.json) |
| `tmp/stonekeep-review` | 72 | read-exe-tables.py e ExeUnpacker.cpp (descompactação do ACD.EXE); camadas decodificadas de 16 MIF; texturas de Stonekeep; acdExeStrings.txt | script local ignorado pelo Git | [ref05-dados-originais/README.md](../evidencias/ref05-dados-originais/README.md) |
| `tmp/rihad-review` | 25 | inspect.py (leitor de BSA, INF e MIF reutilizado por outras pastas); 13 INF e um IMG extraídos | script local ignorado pelo Git | [m02-tilesets/sources-rihad.json](../arte/m02-tilesets/sources-rihad.json) |
| `tmp/ogre-review` | 202 | ArenaAnimUtils.cpp e ArenaEntityUtils.cpp; quadros PAT1, 3, 5 e 6 do Minotauro; vídeos do projeto | sem script localizado | [minotaur-v01/sources.json](../arte/minotaur-v01/sources.json) |

## Criaturas

| Local | Arquivos | Conteúdo | Reprodução | Manifesto |
| --- | ---: | --- | --- | --- |
| `tmp/assets-m02-m03` | 54 | SWOLF01–06, quadro 0, e prancha; quadros de vídeo do projeto | script local ignorado pelo Git | [snow-wolf-v01/sources.json](../arte/snow-wolf-v01/sources.json) |
| `tmp/ghost` | 17 | GHOST1–6, folhas decodificadas | sem script localizado | [ghost-v01/sources.json](../arte/ghost-v01/sources.json) |
| `tmp/ghoul-review` | 138 | GHOUL1, 3 e 6; vídeos do projeto | sem script localizado | [ghoul-v01/sources.json](../arte/ghoul-v01/sources.json) |
| `tmp/hell-hound` | 9 | HOUND1–6 | sem script localizado | [hell-hound-v01/sources.json](../arte/hell-hound-v01/sources.json) |
| `tmp/ice-golem` | 56 | ICE e ICE1–6, quadro 0, e pranchas | script local ignorado pelo Git | [ice-golem-v01/sources.json](../arte/ice-golem-v01/sources.json) |
| `tmp/iron-golem` | 148 | IRON1–6 e ICE1–6, quadros completos | script local ignorado pelo Git | [iron-golem-v01/sources.json](../arte/iron-golem-v01/sources.json) |
| `tmp/lizard-walk-review` | 51 | LIZARD1–5, quadro 0; vídeos do projeto | sem script localizado | [lizard-walk-v01/sources.json](../arte/lizard-walk-v01/sources.json) |
| `tmp/orc-review` | 124 | ORC1, 3 e 6; vídeos do projeto | sem script localizado | [orc-v01/sources.json](../arte/orc-v01/sources.json) |
| `tmp/orc-walk-review` | 50 | ORC1–5, quadro 0; vídeos do projeto | sem script localizado | [orc-walk-v01/sources.json](../arte/orc-walk-v01/sources.json) |
| `tmp/spider-review` | 225 | SPIDER1–6; vídeos do projeto | sem script localizado | [spider-v01/sources.json](../arte/spider-v01/sources.json) |
| `tmp/troll` | 104 | TROLL1–6, quadros completos | script local ignorado pelo Git | [troll-v01/sources.json](../arte/troll-v01/sources.json) |
| `tmp/wolf-review` | 139 | WOLF01, 03 e 06; vídeos do projeto | sem script localizado | [wolf-v01/sources.json](../arte/wolf-v01/sources.json) |
| `tmp/wolf-walk-review` | 148 | Prancha original-angles.png; vídeos do projeto | sem script localizado | [wolf-walk-v01/sources.json](../arte/wolf-walk-v01/sources.json) |
| `tmp/wraith` | 156 | WRAITH1–6 e GHOST1–6, quadros completos | script local ignorado pelo Git | [wraith-v01/sources.json](../arte/wraith-v01/sources.json) |
| `tmp/zombie` | 148 | ZOMBIE1–6 e GHOUL1–6, quadros completos | script local ignorado pelo Git | [zombie-v01/sources.json](../arte/zombie-v01/sources.json) |

## Cenários e objetos

| Local | Arquivos | Conteúdo | Reprodução | Manifesto |
| --- | ---: | --- | --- | --- |
| `tmp/fang-review` | 16 | FANG1 decodificado, camadas e recortes da wiki | sem script localizado | [fang-entry-v01/sources.json](../arte/fang-entry-v01/sources.json) |
| `tmp/fang-lava` | 10 | Seis texturas de lava | sem script localizado | [fang-lava-v01/sources.json](../arte/fang-lava-v01/sources.json) |
| `tmp/fang-final-props` | 32 | 24 IMG e DFA decodificados, inclui DEADBODY.IMG.png | ferramenta versionada só confere; imagens sem script localizado | [fang-props-v02/sources.json](../arte/fang-props-v02/sources.json) |
| `tmp/m02-objects` | 38 | Portas, pisos, portões, INF e camadas MIF | script local ignorado pelo Git | [m02-dungeon-objects-v01/sources.json](../arte/m02-dungeon-objects-v01/sources.json) |
| `tmp/m02-scenery` | 17 | Cactos, poços, palmeiras, painéis, chave e fragmento | sem script localizado | [m02-scenery-v01/sources.json](../arte/m02-scenery-v01/sources.json) |
| `tmp/fortress-materials` | 89 | 62 texturas e comparação | ferramenta versionada só confere; imagens sem script localizado | [fortress-ice-v01/sources.json](../arte/fortress-ice-v01/sources.json) |
| `tmp/fortress-fittings` | 4 | Pranchas de portas e ornamentos | sem script localizado | [fortress-fittings-v01/sources.json](../arte/fortress-fittings-v01/sources.json) |
| `tmp/labyrinthian-materials` | 80 | 64 texturas e comparação | ferramenta versionada só confere; imagens sem script localizado | [labyrinthian-v01/sources.json](../arte/labyrinthian-v01/sources.json) |
| `tmp/m03-circulation` | 2 | Prancha de referência | ferramenta versionada | [m03-circulation-v01/sources.json](../arte/m03-circulation-v01/sources.json) |
| `tmp/m03-small-assets` | 20 | Vela, fragmentos, chave, tabuleta e janela | ferramenta versionada só confere; imagens sem script localizado | [m03-small-assets-v01/sources.json](../arte/m03-small-assets-v01/sources.json) |
| `tmp/stonekeep-reuse` | 12 | Sete INF em texto | script local ignorado pelo Git | Não localizado |
| `tmp/winterhold-exterior` | 118 | 105 texturas e INF | ferramenta versionada só confere; imagens sem script localizado | [winterhold-exterior-v01/sources.json](../arte/winterhold-exterior-v01/sources.json) |
| `tmp/winterhold-guild` | 22 | Mobiliário e WIZZ1.DFA, personagem da guilda | ferramenta versionada só confere; imagens sem script localizado | [winterhold-guild-v01/sources.json](../arte/winterhold-guild-v01/sources.json) |
| `tmp/winterhold-npcs` | 29 | Guarda e cidadãos GUARD, MLGEN e FMGEN | ferramenta versionada | [winterhold-npcs-v01/sources.json](../arte/winterhold-npcs-v01/sources.json) |
| `tmp/rihad-interiors` | 4 | PALACE2.MIF e TAVERN4.MIF em JSON | sem script localizado | Não localizado |
| `tmp/world-map` | 26 | Mapas de província decodificados | script local ignorado pelo Git | Não localizado |
| `tmp/title-review` | 11 | Título e menu originais, máscaras do logotipo | sem script localizado | Não localizado |

## Cópias do jogo

| Local | Arquivos | Conteúdo | Reprodução | Manifesto |
| --- | ---: | --- | --- | --- |
| `tmp/swimming-review` | 503 | Cópia do jogo e do emulador, configuração e textos. A pasta captures está vazia | sem script localizado | [aprovacao-natacao/fontes-e-condicoes.json](../evidencias/m01-14/aprovacao-natacao/fontes-e-condicoes.json) |
| `tmp/fang-lava-study` | 487 | original-sandbox com cópia do jogo e textos de consulta de Fang Lair | ferramenta versionada só confere; imagens sem script localizado | Não localizado |

Nenhuma das duas cópias produziu captura do jogo em execução.

## Documentação secundária e capturas

| Local | Arquivos | Conteúdo | Reprodução | Manifesto |
| --- | ---: | --- | --- | --- |
| `doc/wiki` | 84 | Classes p.3, 12–13 e 15; Monsters p.26–27; Base Weapons; Base Shields; The Known Spellbook | reposição manual pelo índice | [doc/FONTES_LOCAIS.md](../FONTES_LOCAIS.md) |
| `doc/prints` | 70 | Capturas do original: Imperial Dungeons, rato, Ria Silmane e seis de Stonekeep. O restante é interface de outros jogos ou revisão do projeto | reposição manual pelo índice | [doc/FONTES_LOCAIS.md](../FONTES_LOCAIS.md)<br>[arte/REVISAO_IDENTIDADE_R02.md](../arte/REVISAO_IDENTIDADE_R02.md)<br>[arte/STONEKEEP_REFERENCIAS_M02_04.md](../arte/STONEKEEP_REFERENCIAS_M02_04.md) |
| `tmp/research` | 15 | Monsters, Races, Base Armor, Base Weapons, The Known Spellbook e outros | reposição manual pelo índice | [doc/FONTES_LOCAIS.md](../FONTES_LOCAIS.md) |
| `tmp/m01-20-equip-fontes` | 8 | Manual, Player Guide, Codex Scientia, armas, armaduras e itens | reposição manual pelo índice | [doc/FONTES_LOCAIS.md](../FONTES_LOCAIS.md) |

## Pesquisas relacionadas a Mage e Spellsword

As [quatro camadas humanas](../HUMANOS_EXTRACAO_CAMADAS.md) foram integradas como referência reproduzível, origem `feature/opcional-referencia-humanos-extracao-camadas` em `f5bb37f`. Existir, equipar, selecionar e desenhar são etapas diferentes; nenhuma proposta visual foi incorporada.

LTR foi concluída como **referência original reproduzível** em [SPELLSWORD_EXTRACAO_LTR.md](../SPELLSWORD_EXTRACAO_LTR.md), origem `feature/opcional-referencia-spellsword-extracao-ltr` em `22096f2`. Isso não autoriza variante em couro nem animações do projeto.

CHN foi concluída como **referência original** em [SPELLSWORD_EXTRACAO_CHN.md](../SPELLSWORD_EXTRACAO_CHN.md), origem `feature/opcional-referencia-spellsword-extracao-chn` em `aab9461`; não é entrega artística ou funcional do Spellsword.

| Tema | Documento | Manifesto | Origem |
| --- | --- | --- | --- |
| Mage: identidade, família e fontes | [MAGE_HAMMERFELL39_PESQUISA.md](../MAGE_HAMMERFELL39_PESQUISA.md) | [sources.json](../arte/mage-v01/sources.json) | develop |
| Mage: ataque e conjuração | [MAGE_ESTADOS_ATAQUE_CONJURACAO.md](../MAGE_ESTADOS_ATAQUE_CONJURACAO.md) | [mage-estados-ataque.json](../evidencias/mage-estados-ataque.json) | develop |
| Humanos: dano e derrota | [HUMANOS_DANO_DERROTA_ORIGINAL.md](../HUMANOS_DANO_DERROTA_ORIGINAL.md) | [humanos-dano-derrota.json](../evidencias/humanos-dano-derrota.json) | develop |
| Spellsword: couro ou malha | [SPELLSWORD_FAMILIA_LTR_CHN.md](../SPELLSWORD_FAMILIA_LTR_CHN.md) | [spellsword-familia-ltr-chn.json](../evidencias/spellsword-familia-ltr-chn.json) | develop |
| Spellsword: arma | [SPELLSWORD_ARMA_ORIGINAL.md](../SPELLSWORD_ARMA_ORIGINAL.md) | [spellsword-arma-camadas.json](../evidencias/spellsword-arma-camadas.json) | Integrada documentalmente nesta consolidação, `97e21e4` |
| Mage e Spellsword: escudo | [HUMANOS_ESCUDO_ORIGINAL.md](../HUMANOS_ESCUDO_ORIGINAL.md) | [humanos-escudo-camadas.json](../evidencias/humanos-escudo-camadas.json) | Integrada documentalmente nesta consolidação, `97e21e4` |
| Mage: magias | [MAGE_MAGIAS_ORIGINAL.md](../MAGE_MAGIAS_ORIGINAL.md) | [mage-magias-original.json](../evidencias/mage-magias-original.json) | Integrada documentalmente nesta consolidação, `b64ea7c` |
| Spellsword: amostra v01 e conferência inicial | [SPELLSWORD_HAMMERFELL39_AMOSTRA.md](https://github.com/tjsp-lalecrim/Arena/blob/17f5a1bac5c9a7349ed0747064cae477f42458e9/doc/SPELLSWORD_HAMMERFELL39_AMOSTRA.md) | [familia-por-armadura.json](https://github.com/tjsp-lalecrim/Arena/blob/17f5a1bac5c9a7349ed0747064cae477f42458e9/doc/arte/spellsword-v02/familia-por-armadura.json) | Outra branch, `17f5a1b` |
| Spellsword: produção da v02 | [SPELLSWORD_HAMMERFELL39_AMOSTRA.md](https://github.com/tjsp-lalecrim/Arena/blob/c653c9d63dc43d55e3611b937e3ecf05e2c1f27e/doc/SPELLSWORD_HAMMERFELL39_AMOSTRA.md) | [exports.json](https://github.com/tjsp-lalecrim/Arena/blob/c653c9d63dc43d55e3611b937e3ecf05e2c1f27e/doc/arte/spellsword-v02/exports.json) | Outra branch, `c653c9d` |
| Mage: recuperação de pontos de magia | [MAGE_RECUPERACAO_MAGIA_ORIGINAL.md](../MAGE_RECUPERACAO_MAGIA_ORIGINAL.md) | [mage-recuperacao-magia.json](../evidencias/mage-recuperacao-magia.json) | Integrada documentalmente nesta consolidação, `9467eb2` |
| Mage: Shield e Spell Shield | [MAGE_MAGIAS_DEFENSIVAS_ORIGINAL.md](../MAGE_MAGIAS_DEFENSIVAS_ORIGINAL.md) | [mage-magias-defensivas.json](../evidencias/mage-magias-defensivas.json) | Integrada documentalmente nesta consolidação, `adb86c5` |
| Mage: dano mágico e interrupção | [MAGE_DANO_MAGICO_ORIGINAL.md](../MAGE_DANO_MAGICO_ORIGINAL.md) | [mage-dano-magico.json](../evidencias/mage-dano-magico.json) | Integrada documentalmente nesta consolidação, `e057d53` |
| Mage: defesas ao salvar e carregar | [MAGE_DEFESAS_SAVE_ORIGINAL.md](../MAGE_DEFESAS_SAVE_ORIGINAL.md) | [mage-defesas-save.json](../evidencias/mage-defesas-save.json) | Integrada documentalmente nesta consolidação, `3249656` |
| Mage: produção das poses e animações | [MAGE_HAMMERFELL39_PESQUISA.md](https://github.com/tjsp-lalecrim/Arena/blob/aa078677dca356eafa11f1e5bf3f6e8f7b23ebc6/doc/MAGE_HAMMERFELL39_PESQUISA.md) | [fall-exports.json](https://github.com/tjsp-lalecrim/Arena/blob/aa078677dca356eafa11f1e5bf3f6e8f7b23ebc6/doc/arte/mage-v01/fall-exports.json) | Arte já integrada tecnicamente em `f33588f`; origem `aa07867` |
| Encontros do piloto | [HAMMERFELL_DUNGEON39_PILOTO.md](../HAMMERFELL_DUNGEON39_PILOTO.md) | [HAMMERFELL_DUNGEON39_SOURCE.json](../mapas/HAMMERFELL_DUNGEON39_SOURCE.json) | develop |
| Tabelas de criaturas e descompactação | [README.md](../evidencias/ref05-dados-originais/README.md) | [tabelas.json](../evidencias/ref05-dados-originais/tabelas.json) | develop |

As sete pesquisas reunidas são integradas documentalmente preservando seus commits de origem. A arte do Mage já pertence a develop/main desde a integração técnica `f33588f`/`000bb24`; os links de produção continuam fixados nas entregas autorais. As duas entradas do Spellsword seguem em branches separadas, com links por commit, sem importar candidatos. A leitura conjunta está na [consolidação do Mage](CONSOLIDACAO_PESQUISAS_MAGE.md).

## Ferramentas para consulta de humanos

| Ferramenta | Função | Depende de | Observação |
| --- | --- | --- | --- |
| [`extract-human-layers.py`](../../tools/extract-human-layers.py) | Extrai SWORD/AXE/MACE/SHIELD 01/11, sem combinar corpos | GLOBAL.BSA, PAL.COL, índice/proteções CHN e leitor MAG; Pillow | Padrão `tmp/humanos-camadas`;8 arquivos/36 quadros, não animação |
| [`extract-spellsword-ltr.py`](../../tools/extract-spellsword-ltr.py) | Extrai LTR completa para consulta local | GLOBAL.BSA, PAL.COL, extrator CHN/leitor MAG versionados; Pillow | Padrão `tmp/spellsword-ltr`; mesmos bloqueios de saída, sem decodificador duplicado |
| [`extract-spellsword-chn.py`](../../tools/extract-spellsword-chn.py) | Extrai CHN completa para consulta local | GLOBAL.BSA, PAL.COL, leitor MAG versionado; Pillow | Padrão `tmp/spellsword-chn`; compara o manifesto e recusa links/arquivos não regulares antes de gravar |
| [`check-mage-hammerfell39-sources.py`](../../tools/check-mage-hammerfell39-sources.py) | Confere hashes e bytes do Mage e decodifica a família MAG | ACD.EXE descompactado, GLOBAL.BSA, PAL.COL; Pillow | Grava quadros e pranchas em tmp/mage-amostra. Não foi executada neste inventário |
| [`check-ref05-creature-loot-source.cjs`](../../tools/check-ref05-creature-loot-source.cjs) | Descompacta o ACD.EXE em memória e confere tabelas de criaturas | ACD.EXE e ExeUnpacker.cpp | Executada neste inventário, sem arquivo de saída: hash descompactado confere |
| [`extract-hammerfell-dungeon39.cjs`](../../tools/extract-hammerfell-dungeon39.cjs) | Extrai a dungeon procedural 39 e seus encontros | Instalação e ExeUnpacker.cpp | Regrava doc/mapas/HAMMERFELL_DUNGEON39_SOURCE.json. Não foi executada |
| [`check-winterhold-npc-sources.py`](../../tools/check-winterhold-npc-sources.py) | Decodifica guarda e cidadãos | Leitores locais em tmp | Referência de método; não cobre inimigos |

## Lacunas e proveniência pendente

Os encaminhamentos abaixo são possibilidades condicionais, não tarefas iniciadas ou autorizadas por esta consolidação. As dúvidas e extrações parciais permanecem como limitações até que um escopo futuro precise resolvê-las.

| Lacuna | Situação | Encaminhamento |
| --- | --- | --- |
| LTR:limitação parcial resolvida | Extração original completa72/72 e reproduzível; cinco vistas, ataque/arco frontais; mangas femininas diferentes entre estados | Não autoriza produzir ou aprovar variante em couro/animações; história parcial preservada |
| CHN:limitação parcial resolvida | Extração original completa72/72 e reproduzível; três vistas não existem e ataque/arco só são frontais | Não autoriza produzir/aprovar animações; ferramenta/manifesto preservam referência e história |
| SHIELD:limitação de extração resolvida |18 quadros nos dois gêneros, como parte das quatro camadas completas/reproduzíveis; origem e irregularidades preservadas | Não comprova exibição nem função/sincronização dos quadros; história anterior preservada |
| Sem observação própria no DOS | Nenhuma captura ou vídeo do Mage ou do Spellsword em execução | Sessão controlada em DOSBox, com cópia do jogo |
| Extrações dependem de uma máquina | Todas as decodificações estão em pastas ignoradas pelo Git | Manter hashes e comandos versionados; não versionar os pixels |
| Leitores básicos não versionados | decode-consult.py, decode-map.py, inspect.py, read-exe-tables.py e ExeUnpacker.cpp só existem em tmp | Decidir em tarefa própria se devem virar ferramenta versionada |
| Duas versões do OpenTESArena | As cópias locais são da árvore 4f11a858; as pesquisas de humanos citam o commit db340fcd | Citar sempre a versão consultada; não há cópia local de db340fcd localizada |

## Método e limites

**Levantamento histórico de23/12/2026:** foram lidos pastas, manifestos, branches e cabeçalhos dos arquivos originais. Naquela tarefa, o único programa do projeto executado foi `check-ref05-creature-loot-source.cjs`, que não grava saída. As capturas de terceiros fora do grupo de Stonekeep não foram abertas; sua descrição vem dos registros versionados.

**Atualização CHN posterior:** a ferramenta versionada foi executada nesta integração para reproduzir e conferir exclusivamente CHN. O resultado vigente é14 arquivos/72 quadros em `tmp/spellsword-chn/`; os testes de proteção usaram somente fixtures descartáveis próprias. Não houve novo levantamento dos demais diretórios, teste de jogo ou produção artística.

**Atualização LTR posterior:** `tools/extract-spellsword-ltr.py` foi executado somente para referências em `tmp/`, sem executar os fluxos de gravação do CHN ou Mage. Fontes somente lidas, nenhuma imagem produzida para o jogo ou pixel original versionado. Limites em [SPELLSWORD_EXTRACAO_LTR.md](../SPELLSWORD_EXTRACAO_LTR.md).

**Atualização das camadas humanas:** somente8 CFA/36 quadros frontais foram reproduzidos nesta etapa. Fontes apenas lidas; pixels somente em `tmp/`, sem composição com corpos. Equipamento, seleção e desenho continuam questões distintas das pesquisas originais; não houve teste do jogo nem produção/aprovação de arte.

## Pesquisa de alinhamento SWORD/CHN/LTR integrada

[Relatório](../SPELLSWORD_ALINHAMENTO_SWORD.md) · [manifesto](../evidencias/spellsword-sword-alinhamento.json) · [revisão focal](../evidencias/revisao-alinhamento-spellsword.json), origem `248cf16`. Trata do uso inferido de seis recursos existentes, não de uma nova extração: **55 conjuntos e contagens de quadros preservados**. Hashes das fontes,16 trechos de bytes,índice/cabeçalhos dos6 CFA e4 cálculos conferidos somente para leitura. Nenhum pixel foi decodificado, composto ou versionado nesta revisão. O significado das rotinas continua interpretação estática do autor, sem observação visual do DOS ou autorização para animar/alterar o Spellsword v02.
