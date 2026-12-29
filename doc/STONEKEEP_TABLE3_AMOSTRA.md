# Stonekeep — TABLE3: primeira amostra visual

**Atualização posterior à amostra:** o responsável aprovou a imagem de `8a808481998227d85b3487c8d21c13049c77cfe3`. Pixels e mestres preservados. A base física 3×1 não foi aprovada por associação; está em [protótipo técnico isolado](STONEKEEP_TABLE3_PROTOTIPO.md). O texto de produção abaixo é o registro histórico da primeira entrega, incluindo seu estado de avaliação naquela ocasião.

**Uma candidata aguardando avaliação visual.** Branch `feature/m02-stonekeep-table3-amostra`, base develop `3dd1621ad7574705bbaa979f5f827217baa8e761`, com a distribuição de TABLE1 já integrada. Sem cadastro, distribuição ou mudança de colisão. As cinco TABLE3 continuam sem representação na campanha; a cobertura permanece 50/194 adereços. Esta proposta não é conteúdo entregue no runtime.

## Referência e comparação de reuso

Consulta somente de leitura de TABLE3.IMG em GLOBAL.BSA, reutilizando o índice e a função de imagem/paleta já existentes. Imagem original **84×42**, cabeçalho de 12 bytes, flags 0, 3528 índices de paleta; SHA256 `ac2dcdab5853d36b2749c3c88cf55f24c2c58167cd485fd9729346e4b05cdd27`. Os offsets gráficos do cabeçalho (60,30) não são coordenadas MIF. STKEEP1.INF, no cache já decodificado, vincula o flat 47 a TABLE3 e o 46 a TABLE1. Hashes de recurso, arquivo/paleta/leitor/cache no [manifesto](arte/stonekeep-table3-v01/manifest.json).

A referência mostra tampo retangular alongado castanho-avermelhado, bordo espesso, pedestal central abaulado e base com pés radiais. Madeira é a interpretação visual coerente; espécie, marcenaria, número dos apoios ocultos e entalhe exato não são fatos estabelecidos. A fonte é um flat frontal: não determina uma orientação leste–oeste no mapa.

| Candidato de reuso | Estado real | Diferença e decisão |
| --- | --- | --- |
| TABLE1 aprovada, `!Arena_Stonekeep_Table1_V01`, 96×96 | Imagem/contrato aprovados e 32 ocorrências integradas | Tampo utilitário e pernas simples; não tem o pedestal característico. Usada apenas como referência de acabamento/câmera, pixels preservados |
| Mesa da pousada, atlas Rihad D, rect(96,0,96,96) | Ativa; avaliação visual dos interiores adiada | Redonda, aro e caneca; silhueta e apoios diferentes. Reuso inadequado |
| Mesa da Guilda, atlas Winterhold D, rect(0,192,96,96) | Ativa na amostra técnica; avaliação visual adiada | Mesmos pixels da mesa de Rihad, igualdade conferida; não é outra alternativa |
| Balcão de Rihad, rect(192,0,144,48) | Recorte ativo; extensão opaca menor que o canvas | Peça de atendimento com adereço, sem pedestal; não equivale à mesa |

**Escolha:** uma nova pintura de mesa com pedestal central, sem deformar TABLE1 ou converter a mesa redonda. A [prancha comparativa](arte/stonekeep-table3-v01/comparacao.png) apresenta os candidatos em 1:1/2×, com a referência original descrita em texto. A comparação completa, com pixels originais, fica somente em `tmp/stonekeep-table3/comparacao-original.png`, ignorada pelo Git. Pode ser reproduzida pelo exportador; nenhum pixel original é distribuído ou copiado para a pintura.

## Única candidata e dimensões propostas

- [PNG candidato transparente](../art/candidates/stonekeep-table3-v01/table3-ew.png): canvas **144×96 px**, extensão alfa **112×50 px**, bbox(16,44,128,94). Eixo longo leste–oeste, frente sul, tampo alinhado aos eixos da grade, sem losango/isometria. Uma orientação representativa, não direção comprovada pelo flat.
- Âncora proposta do canvas **(72,96)**, limite inferior do apoio visível **y94**. A pintura é escalada proporcionalmente, sem deformação independente dos eixos, recoloração ou redesenho procedural.
- A largura 112 px, comparada aos 92 px da TABLE1, aproxima a relação 84:69 das imagens originais. Isso é critério artístico de escala relativa, **não comprovação de dimensões em unidades do mundo**. A altura/visibilidade do pedestal e a relação entre tampo, apoios e personagem ainda dependem da avaliação visual.
- **Base física proposta, não aprovada nem implementada:** três tiles horizontais por um vertical, rect local(0,48,144,48). É uma máscara conservadora que reserva o espaço da mesa, não dedução do alfa ou declaração de que os pés ocupam todo esse retângulo. O pedestal sozinho é mais estreito; a base/circulação deverão ser avaliadas em protótipo antes de qualquer distribuição.
- Hipótese de futura colocação: coordenada lógica no tile central (x,y), células (x−1,y), (x,y), (x+1,y), offset visual zero. Não transportar o tile oeste/offset de TABLE1 para esta peça por associação. O consumidor atual de frame único aceita 96×96; **não foi ampliado para 144×96 nesta entrega**. Uma integração futura exigirá contrato explícito e validação localizada, após aprovação da imagem.
- Sem piso, parede, sombra projetada, caneca ou outros adereços incorporados. Os pés radiais/cruz e o volume pintado do torneado são interpretação artística das partes pouco definidas/ocultas. Nenhuma função, recipiente, loot ou interação foi inferida.

[Preview identificado como montagem](arte/stonekeep-table3-v01/preview.png): recorte de piso de uma captura nativa existente, com personagem ativo, em 1:1 e ampliação proporcional 2×. Inclui fundo claro para alfa e desenho separado da base proposta. Não é screenshot de TABLE3 funcional, novo mapa ou teste de colisão.

## Cinco posições consultadas, sem cadastro

Projeção vigente `MV=(3+3*(89−X),3+3Y)`, X original espelhado. Os registros foram comparados ao inventário/cache MAP1/FLOR já extraído; o hash do MIF instalado foi registrado. Nenhum volume bloqueado, rota distante ou emulador foi reaberto.

| MIF | Map015 | MAP1 / FLOR | Restrição imediata observada nos dados atuais |
| --- | --- | --- | --- |
| (46,13) | (132,42) | 0x802f / 0x300 | Parede a dois tiles a oeste; três colunas centrais de piso seco |
| (72,21) | (54,66) | 0x802f / 0x600 | Parede a dois tiles a leste; três colunas centrais de piso seco |
| (23,37) | (201,114) | 0x802f / 0x200 | Parede a dois tiles a leste; três colunas centrais de piso seco |
| (32,50) | (174,153) | 0x802f / 0x200 | Parede a dois tiles a leste; três colunas centrais de piso seco |
| (43,65) | (141,198) | 0x802f / 0x200 | Parede a dois tiles a oeste; três colunas centrais de piso seco |

Não há evento no recorte imediato de 5×3 consultado. Isso antecipa o limite lateral, **não aprova circulação, contorno, oclusão ou encaixe nas cinco ocorrências**. Nenhum objeto foi colocado, deslocado ou convertido em piso.

## Produção, rastreabilidade e verificações

Geração pela ferramenta nativa `image_gen`, conforme a skill `imagegen` e a direção de arte. [Prompts efetivos](arte/stonekeep-table3-v01/prompts.json), sem modelo/seed inventados: a ferramenta não os expôs. Duas chamadas da mesma amostra: produção inicial e um refino técnico da convergência do tampo/margens transparentes. O mestre inicial é histórico de processo, não outra candidata. O refino pode reinterpretar detalhes; não se alega preservação pixel a pixel entre os mestres.

[Mestre de exportação](../art/masters/stonekeep-table3-v01/table3-source.png), 1774×887 RGBA com alfa real; [inicial preservado](../art/masters/stonekeep-table3-v01/table3-initial-source.png). Recorte técnico (90,103,1683,810), bbox alfa>8 mais dois pixels; redução proporcional para 112×50 com alfa pré-multiplicado/Lanczos; composição em (16,44) no canvas transparente. O código organiza/exporta a pintura e as pranchas; não desenha a mesa.

Reprodução: `python tools/prepare-stonekeep-table3-sample.py`, com Pillow e os caches de consulta existentes. `ARENA_REFERENCE_ROOT` permite apontar à raiz desses caches; `ARENA_ORIGINAL` à pasta ARENA instalada, somente lida. Originais/derivados comparativos ficam em tmp/, mestres/candidata em art/, registros/pranchas em doc/arte/. O exportador não escreve em img/, data/, js/ ou geradores ativos.

[Validação focal](arte/stonekeep-table3-v01/validacao.json): transparência, margens, apoio, hashes/vínculos, reprodução estável e isolamento. Inspeção técnica das pranchas confirma a leitura do pedestal, ausência de recortes/sombra de piso e contraste sobre piso/fundo claro. Não equivale à aprovação visual do responsável. Não se executaram reconstruções, testes de campanha, interação, colisão, circulação ou save/load: a entrega não altera o jogo.

## Estado e preservação

Uma candidata pendente, cinco ocorrências ainda não cadastradas. TABLE1 e seu contrato/pixels permanecem intactos, assim como mapas/runtime, 180 encontros, 70 portas, 22 tesouros, seis refúgios, sete tochas, oito barris, três bagagens, chave/cinco fechaduras/Forçar, pergaminho e MQ02. Sem mudança em Fang Lair, recompensas, persistência ou saves.

Branch de proposta somente; não integrar em develop/main nem substituir assets ativos. Demais propostas visuais e seleção do mapa mundial seguem separadas, Claude pausado. Testes manuais e M02-BAL adiados, sem aprovação presumida. Pages congelado em `mq02-test-42bd59e`, fonte `42bd59eeae94b13a634d9976557a75d0b357252f`. Sem Pages, tag/release, fechamento de Stonekeep/M02 ou início de outra tarefa.
