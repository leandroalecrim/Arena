# Stonekeep — primeira amostra de SKEL01

**Decisão posterior do responsável:** a imagem da amostra `6ec03361059e49d76de9ebedacd00bd1cd46be6c` foi aprovada. A avaliação de ancoragem e transitabilidade está no [protótipo isolado](STONEKEEP_SKEL01_PROTOTIPO.md); o contrato e as dez colocações não estão aprovados. Nenhum pixel foi alterado.

Registro histórico da entrega inicial: **candidata aguardando avaliação visual**; naquele momento imagem, escala, ancoragem e proposta física ainda não estavam aprovadas. Branch `feature/m02-stonekeep-skel01-amostra`, criada de `origin/develop` em `33c879cb15ff7067d4a27d202137baa0ae936efb`. Não há cadastro, distribuição ou alteração da cobertura funcional: permanece 55/194 no inventário residual.

## Referência e decisão de produção

SKEL01.IMG é o flat 44 de STKEEP1, identificado por MAP1 `0x802c`. O recurso original mede 93×48; SHA-256 `46f8c81640e04b5f51cdf3ab3e37bbfd0d8d06ad3d2298a235544e56960ed912`. Foi consultado em GLOBAL.BSA somente para leitura, usando o índice e o leitor existentes. Os dois primeiros campos do cabeçalho são offsets gráficos, não coordenadas MIF.

A disposição distingue a família: crânio a leste/direita, caixa torácica à direita do centro, pernas dobradas de forma assimétrica a oeste e braço estendido abaixo do tronco. Um fragmento azul-acinzentado e uma pequena área castanha junto ao tórax não têm material ou função identificados. Na candidata são remanescentes ambíguos subordinados à ossada; sua pintura é interpretação artística, sem afirmar equipamento, sangue, recompensa ou causa da morte.

| Comparação | Estado e decisão |
|---|---|
| SKEL03.IMG, 94×42, flat 45 | Crânio à esquerda e pernas mais estendidas. Outra variante; não produzida. |
| Ossos do atlas Arena_M03_Circulation_V01 | Ativos em amostras técnicas, avaliação visual adiada. Ossos dispersos, sem a pose articulada de SKEL01: reuso recusado. |
| Último quadro da derrota do inimigo Esqueleto | Asset de combate ativo, com câmera e pose distintas. Aprovação do inimigo não aprova este adereço: reuso recusado. |
| TABLE3 integrada | Referência de acabamento pintado aprovado, não de identidade ou geometria. Nenhum pixel da mesa foi transferido. |

Foi gerada **uma única pintura**, pela ferramenta nativa de imagens, sem variantes. Os papéis das referências e o prompt efetivamente usado estão em [prompts.json](arte/stonekeep-skel01-v01/prompts.json); hashes, recortes e estados de aprovação estão em [sources.json](arte/stonekeep-skel01-v01/sources.json).

A [prancha comparativa](arte/stonekeep-skel01-v01/comparacao.png) versionada descreve as referências originais sem incorporar seus pixels. A comparação visual completa está somente em `tmp/stonekeep-skel01/comparacao-original.png`, ignorado pelo Git, junto às duas extrações focais.

## Contrato proposto, sem consumidor funcional

| Propriedade | Proposta |
|---|---|
| Canvas | 96×96 px, RGBA transparente |
| Extensão alfa | 80×39 px; bbox `[8,55,88,94]` |
| Orientação | Eixo oeste–leste, crânio a leste, pés a oeste |
| Âncora local | `(48,96)` |
| Apoio visual | Limite inferior y94, última linha ocupada y93; ossada deitada, não apoio de personagem em pé |
| Plano físico proposto | Adereço plano transitável, rect local `(0,48,96,48)`, ocupação visual de 2×1 tiles; nenhuma célula sólida |
| Hipótese de montagem futura | Coordenada lógica no tile oeste `(x,y)`, offset visual `(+24,0)` para alinhar largura par à grade de 48 px |

A transitabilidade é uma **proposta de adaptação**, não comprovação da colisão original nem dedução pelo alfa. Não foi implementada ou herdada de TABLE1. O consumidor ativo de TABLE1/TABLE3 permanece inalterado e SKEL01 não foi registrado. A escala escolhida não constitui medida do mundo original.

## Inventário confirmado, sem distribuição

Projeção vigente: `Map015 = (3 + 3×(89−MIF.X), 3 + 3×MIF.Y)`, com X espelhado. As dez posições foram conferidas no inventário e no cache das camadas originais. Esta entrega não avalia rotas nem o encaixe individual.

| MIF | Map015 |
|---|---|
| (12,6) | (234,21) |
| (39,18) | (153,57) |
| (6,22) | (252,69) |
| (21,30) | (207,93) |
| (20,33) | (210,102) |
| (26,43) | (192,132) |
| (15,49) | (225,150) |
| (21,51) | (207,156) |
| (70,85) | (60,258) |
| (68,87) | (66,264) |

## Arquivos e reprodução

- [Mestre gerado](../art/masters/stonekeep-skel01-v01/skel01-source.png), 1731×909, preservado sem pintura procedural.
- [Única candidata](../art/candidates/stonekeep-skel01-v01/skel01-head-east.png), fora de `img/`.
- [Preview identificado como montagem](arte/stonekeep-skel01-v01/preview.png), com piso e personagem ativos, em 1:1 e ampliação proporcional 2×. Não é execução do jogo ou demonstração de travessia.
- [Manifesto de hashes e transformações](arte/stonekeep-skel01-v01/manifest.json) e [verificações focais](arte/stonekeep-skel01-v01/validacao.json).
- [Preparador reproduzível](../tools/prepare-stonekeep-skel01-sample.py): reutiliza caches canônicos sem copiá-los. Requer Python/Pillow, originais e caches indicados; `ARENA_REFERENCE_ROOT` e `ARENA_ORIGINAL` permitem indicar suas localizações.

O exportador recorta o bbox de alfa maior que 8 com margem de 2 px e aplica escala uniforme em alfa pré-multiplicado/Lanczos para 80×39. Insere em `(8,55)`; não espelha, gira, recolore ou desenha ossos por código. O mestre original retornado pelo serviço continua preservado, além da cópia rastreável em `art/masters/`.

Foram conferidos alfa real, margens transparentes, ausência de cortes, orientação e leitura 1:1. Detalhes pequenos de dedos/juntas são simplificados nessa escala; a identificação dos fragmentos permanece incerta. Não houve reconstrução, teste de campanha, novo inimigo, animação, interação ou concessão. DEADBODY vinculados aos tesouros e o backlog de corpos/loot não foram alterados.

## Aprovações separadas e preservação

A aprovação da transparência localizada WARDROBE v02 foi registrada **separadamente**, no commit documental `d6cd4369bfb8e5bf19213b59db097a71d4b5166c`, sobre a proposta `feature/m02-stonekeep-wardrobe-oclusao-v02`, preservando `96b9f30a2678effcd4195cc4b051446b9e611226` no histórico. Imagem/proporções e transparência v02 aprovadas; contrato físico dos nichos pendente. Não há autorização para distribuição ou integração do adaptador técnico. Essa branch não foi incorporada aqui e suas investigações não foram repetidas.

Uma única worktree nova atende à proposta SKEL01 e será retida enquanto aguarda avaliação. Saídas temporárias estão identificadas em `tmp/stonekeep-skel01`: duas referências originais, ampliações e comparação local, além dos recortes locais de revisão. São ignoradas pelo Git, não entram no pacote e ficam retidas durante a avaliação; não houve limpeza geral nem duplicação de caches por captura.

TABLE1, TABLE3, demais objetos, mapas, contratos ativos, eventos, recompensas e saves permanecem intactos. Demais propostas visuais e seleção do mapa mundial continuam separadas. Pages permanece congelado em `mq02-test-42bd59e`, fonte `42bd59eeae94b13a634d9976557a75d0b357252f`. Sem merge em develop/main, publicação no Pages, tag, release ou declaração de conclusão de Stonekeep/M02. Testes manuais continuam adiados, sem aprovação presumida.
