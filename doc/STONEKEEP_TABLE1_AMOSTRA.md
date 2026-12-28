# Stonekeep — TABLE1, primeira amostra visual

## Aprovação posterior da imagem

O responsável aprovou a imagem da branch feature/m02-stonekeep-table1-amostra, commit fb9a9f8500b3011ba92e994d64f65b204b7c78a1, candidato table1-ew.png. Essa aprovação cobre o desenho, não a colisão, a ancoragem funcional ou todas as 32 posições. Pixels, mestres, exportação e pranchas originais foram preservados. [Protótipo técnico isolado](STONEKEEP_TABLE1_PROTOTIPO.md) trata o contrato sem distribuição na campanha.

## Registro histórico da primeira entrega

**Candidata aguardando avaliação visual.** Base develop bded0fc3dee8caec24670fa83f18cb9479e44c1d; branch feature/m02-stonekeep-table1-amostra. Uma orientação, um PNG candidato, sem cadastro ou distribuição. As 32 ocorrências continuam sem representação específica na campanha. TABLE3.IMG é outra família, com cinco posições; não foi usada como equivalente.

## Referência e decisão de reuso

Consulta focal de TABLE1.IMG no GLOBAL.BSA instalado, somente leitura, índice e leitor de paleta existentes. Cabeçalho de 12 bytes, flags0, imagem 69×35 e 2415 índices de paleta; SHA256 04a18b063b42d5f17145b1f4bf83d34f7dfa707ad3a815d4b35a4ed3c1f1d8da. Os offsets gráficos 127/79 do cabeçalho não são coordenadas MIF. Não havia PNG de TABLE1 nos caches consultados; foi feita apenas essa extração focal, sem duplicar o decodificador. Detalhes/offset do arquivo, paleta e leitor em [manifesto](arte/stonekeep-table1-v01/manifest.json).

A imagem mostra uma mesa alongada, retangular, castanha, com tábuas no tampo, saia simples e pernas visíveis. Madeira é a leitura visual compatível com a referência; espécie de madeira, construção dos apoios ocultos e acabamento preciso não são dados confirmados. A câmera da fonte é frontal de billboard; ela não determina uma orientação leste–oeste no mapa adaptado.

| Candidato existente | Uso/estado vigente | Comparação e decisão |
| --- | --- | --- |
| Mesa da pousada, Arena_Rihad_Interiors_V01_D, rect(96,0,96,96) | Arte ativa; avaliação visual dos interiores adiada | Mesa redonda com aro metálico e caneca. Forma, ornamentos e apoios diferentes. Não adequada a TABLE1 |
| Mesa da Guilda, Arena_Winterhold_Guild_V01_D, rect(0,192,96,96) | Ativa na amostra técnica; avaliação visual adiada | Cópia pixel a pixel da mesa de Rihad, conferida. Não é alternativa independente |
| Balcão de Rihad, rect(192,0,144,48) | Arte ativa | Peça de serviço com detalhe/garrafa e sem as pernas da mesa de referência. Recorte não resolveria a diferença; não reaproveitado |

**Escolha:** arte nova de uma mesa utilitária retangular, em vez de deformar a mesa redonda ou reconstruir a peça proceduralmente. Preserva a identidade geral do objeto, traduzindo a vista frontal para a projeção ortogonal do mapa. Não é uma reprodução literal da câmera do original.

[Comparação versionada](arte/stonekeep-table1-v01/comparacao.png): candidato ativo e amostra em 1:1/3×, com descrição textual da referência. A comparação completa com pixels originais está apenas em tmp/stonekeep-table1/comparacao-original.png, ignorada pelo Git, e pode ser refeita pelo script. Não distribuir esse derivado original no pacote público. Nenhum pixel original foi copiado para a amostra.

## Única amostra e contrato proposto

- [Candidato transparente](../art/candidates/stonekeep-table1-v01/table1-ew.png): **96×96px**, extensão opaca **92×43px**, bbox(2,51,94,94). Sem piso, parede, sombra projetada ou adereços incorporados.
- Eixo longo leste–oeste, borda frontal ao sul, tampo retangular alinhado aos eixos da tela; sem losango/isometria. As pernas distantes ficam ocultas pelo tampo. Esta é uma escolha representativa de câmera, não uma direção extraída do flat.
- Âncora do canvas no piso **(48,96)**; apoio visível **y94**. Escala proporcional, sem compressão separada de eixos. Madeira envelhecida e iluminação pintada são interpretações artísticas.
- **Base física proposta, não implementada:** dois tiles horizontais por um vertical, rect local(0,48,96,48). A extensão visual e a base são registros separados, não inferência automática de colisão pelo alfa.
- Como a largura é par, o centro fica entre duas colunas da grade. O canto esquerdo da composição deve ser alinhado à grade; um evento nativo de uma célula central não basta sem um contrato explícito de enquadramento/offset. Não aplicar isso às coordenadas originais por suposição. Renderização e máscara da futura colocação devem preservar o ponto lógico original e ser avaliadas antes da distribuição.
- Não há interação, recipiente, loot, recompensa ou colisão cadastrados.

[Preview isolado](arte/stonekeep-table1-v01/preview.png), identificado como **montagem**, com piso e personagem ativos em escala 1:1 e ampliação 2×. Não é screenshot de uma mesa funcional em execução nem aplicação a uma ocorrência do mapa.

As 32 posições foram consultadas somente no inventário vigente. Por exemplo, MIF(48,38),(49,38),(50,38) têm centros adaptados separados por 3 tiles; isso antecipa a necessidade de conferir intervalos ao colocar uma peça larga. Não comprova o encaixe de todas as mesas, paredes ou orientações. Nenhuma busca geométrica ou diagnóstico bloqueado foi reaberto.

## Produção, exportação e verificações

Geração pela ferramenta nativa image_gen, com referência TABLE1 para identidade, mesa ativa apenas para acabamento e captura existente de Stonekeep para paleta/projeção. [Prompts efetivos](arte/stonekeep-table1-v01/prompts.json). Modelo/seed não expostos pela ferramenta, sem dados inventados.

Foram duas chamadas para o mesmo objeto: produção inicial e refino do fundo/alfa. A primeira saída fica preservada como histórico de produção; o segundo mestre é a origem da única exportação candidata. O pedido de refino foi de alfa, mas a ferramenta pode reinterpretar detalhes; não se alega preservação pixel a pixel entre os dois mestres. Não houve lote de variantes.

Mestres: [inicial](../art/masters/stonekeep-table1-v01/table1-source.png) e [origem final de exportação](../art/masters/stonekeep-table1-v01/table1-alpha-source.png). O último tem 1536×1024px e alfa real. Recorte pelo bbox alfa>8 mais 2px de margem, redução proporcional com alfa pré-multiplicado/Lanczos e posicionamento no canvas. Nenhum redesenho, deformação ou substituto procedural da pintura. Hashes, retângulos e transformações no manifesto.

Reprodução: python tools/prepare-stonekeep-table1-sample.py, com Pillow e cache do leitor/índice anteriores. ARENA_REFERENCE_ROOT pode indicar a raiz que contém tmp/original-review; ARENA_ORIGINAL indica a pasta ARENA instalada, somente lida. Saída original/board com referência ficam em tmp/; candidato e pranchas em art/ e doc/arte/. O script não escreve em img/, data/ ou js/.

Verificações focais: alfa/transparência sobre fundo claro e piso do jogo, margens e apoio, proporção e legibilidade na escala 1:1, pernas/tampo sem recortes nas pranchas, comparação de reuso e exportação reproduzível. Não foram executados testes de campanha, reconstruções de mapas, colisão, interação ou save/load: não houve integração funcional. A base física é apenas proposta, sem validação de circulação. [Resultado das verificações](arte/stonekeep-table1-v01/validacao.json): exportação repetida duas vezes com hashes estáveis, um candidato, alfa/margens/apoio e vínculos conferidos; arquivos funcionais e cobertura intactos.

## Limites preservados

Sem alterar mapas, eventos, colisões, geradores ativos, assets ativos, saves, recompensas ou contagens de cobertura. Preservados tochas, barris, bagagens, chave/cinco fechaduras/Forçar, MQ02 e Fang Lair. A referência original permanece somente leitura e seus derivados em tmp/.

Não integrar esta proposta em develop/main, não gerar direções extras nem distribuir 32 mesas antes da avaliação. Demais propostas visuais e seleção do mapa mundial separadas; Claude pausado. Pages congelado em mq02-test-42bd59e, fonte 42bd59eeae94b13a634d9976557a75d0b357252f. Testes manuais adiados, sem aprovação presumida. Sem tag/release, fechamento de Stonekeep/M02 ou início de outra tarefa.
