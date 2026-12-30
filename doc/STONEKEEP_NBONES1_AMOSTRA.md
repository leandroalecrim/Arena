# Stonekeep — primeira amostra NBONES1.IMG

**Candidata aguardando avaliação visual.** Uma pintura estática, uma orientação, fora do runtime. Sem cadastro, eventos, distribuição, colisão definida, interação, loot, recompensa ou animação. A imagem, escala e âncora não estão aprovadas. O contrato de encaixe/transitabilidade será etapa posterior à aprovação visual.

Branch `feature/m02-stonekeep-nbones1-amostra`, criada de develop `f9435037b7c83c6a0e40377c2cb044228efacdf1`. Ferramentas separadas em `feature/m02-stonekeep-aderecos-conferencia`, ponta `f563a39`, integradas em main `51cc52b`; base inicial de avaliação de toda a tarefa: `592f70476b60dc13f3af3d4e1410105ef89371b6`. Mesma worktree seletiva para as duas partes; nenhum checkout completo por captura/caso. A amostra não será mesclada em main/develop.

## Original e decisão de reuso

NBONES1.IMG é flat3 do INF de Stonekeep, MAP1 `0x8003`. Recurso original **51×24**, cabeçalho `(115,160,51,24,0,1224)`; offsets gráficos não são coordenadas MIF. Em GLOBAL.BSA: offset9475640/tamanho1236. SHA-256 do recurso: `bdac470bc0ccc3bcce08c2dacb37d70ab5ae8f5c11c142b81bf3d471ed164f24`.

É uma **pilha irregular**, não um esqueleto articulado deitado: fragmentos baixos nas extremidades, conjunto maior curvo no centro/direita e áreas verdes entre as peças. A imagem pequena não estabelece espécie, número anatômico exato de ossos ou natureza botânica dessas áreas verdes. A leitura como ossos secos com vegetação/musgo esparso é interpretação artística documentada.

| Candidato de reuso | Decisão |
| --- | --- |
| SKEL01, imagem/contrato aprovados e dez posições integradas | Corpo humano articulado, crânio a leste e pernas recolhidas. Não corresponde à pilha NBONES1. Referência somente de acabamento/material; avaliação manual integrada continua adiada. |
| SKEL03, imagem/contrato aprovados e nove posições integradas | Corpo oblíquo, crânio a oeste e membros estendidos. Também não corresponde à pilha, nem por espelhamento/recorte. Referência somente de acabamento/material. |
| Ossos soltos do atlas M03 e derrota do inimigo Esqueleto | Não apresentam o agrupamento e câmera próprios do recurso. Não usados como substitutos; nenhuma aprovação desses recursos foi transferida à amostra. |

Escolha: uma única pintura nova dark fantasy, sem equipamento, sangue, chão ou parede incorporados. A organização das peças curvadas foi simplificada/individualizada para leitura pequena; não é contagem anatômica comprovada do original. As áreas verdes ficaram mais discretas, coerentes com a paleta adotada. Esse acabamento continua sujeito à avaliação do responsável.

Os caches existentes foram consultados; a referência NBONES1 ainda não estava decodificada nos conjuntos locais verificados. Extração focal somente leitura, reutilizando o índice BSA existente: seek no offset acima, leitura de1236 bytes, cabeçalho6×uint16 little-endian, flag0/dados de51×24 índices sem compressão, paleta `PAL.COL` depois dos8 bytes de cabeçalho e índice0 transparente. Sem novo decodificador geral. A referência e a comparação que contêm pixels originais ficam exclusivamente no `tmp/stonekeep-nbones1` ignorado.

[Fontes, hashes e papéis das referências](arte/stonekeep-nbones1-v01/sources.json) · [comparação de reuso versionada](arte/stonekeep-nbones1-v01/comparacao.png). A comparação original/proposta está em `tmp/stonekeep-nbones1/comparacao-original.png`, somente local; não inclui pixels originais distribuíveis no Git.

## Amostra e escala

| Campo | Candidata / hipótese a avaliar |
| --- | --- |
| [Mestre](../art/masters/stonekeep-nbones1-v01/nbones1-source.png) | 1817×866 RGBA, uma chamada nativa `image_gen` |
| [PNG candidato](../art/candidates/stonekeep-nbones1-v01/nbones1-pile-ew.png) | Canvas96×96; bbox alfa `(8,62,88,94)`; extensão80×32 px |
| Orientação | Pilha horizontal leste–oeste, maior agrupamento curvo no centro/direita |
| Apoio e âncora sugerida | Borda inferior y94; âncora local `(48,96)`; ainda sem consumidor/evento |
| Margens | 8 px laterais,62 superiores,2 inferiores; sem corte de ossos |
| Escala relativa | Extensão de80 px comparada à personagem de mapa em frame48×64, sem alterar sua escala; montagem1:1 e2× |
| Ocupação visual | Hipótese de enquadramento em dois tiles de48 px de largura; não é máscara física |
| Física/transitabilidade | **Não definida**, nenhuma célula/collider implementado ou aprovado; não deduzida do alfa nem herdada de SKEL01/SKEL03 |

[Preview isolado](arte/stonekeep-nbones1-v01/preview.png), identificado como montagem: reaproveita piso de uma captura existente de Stonekeep e a Bretã ativa, sem nova captura, reconstrução ou alteração de mapa. É comparação estática de escala/contraste, não execução funcional, colisão ou travessia comprovada. A leitura do volume é interpretação ortogonal para mapa; profundidade aparente, quantidade de verde e escala devem ser avaliadas antes de um protótipo.

## Produção e conferência

[Prompt efetivamente usado](arte/stonekeep-nbones1-v01/prompts.json) com referência original para identidade e SKEL01/SKEL03 para acabamento. Sem cópia dos pixels originais, geração procedural, variantes ou segunda chamada. [Exportador técnico](../tools/prepare-stonekeep-nbones1-sample.py) apenas copia o mestre, recorta margens alfa, reduz proporcionalmente e monta pranchas. A imagem gerada original permanece no diretório do serviço; uma cópia idêntica é o mestre versionado.

[Manifesto de transformações/hashes](arte/stonekeep-nbones1-v01/manifest.json) · [verificações de imagem](arte/stonekeep-nbones1-v01/validacao.json). Recorte pelo bbox alfa>8 com margem2px, redução Lanczos com alfa premultiplicado para80×32, canvas96×96; sem espelhar, girar, recolorir ou pintar partes por código. Transparência real0–255, margens livres e leitura1:1 inspecionadas. A montagem apresenta a mesma candidata ampliada, não alternativas.

As16 ocorrências foram confirmadas pela [conferência automatizada](STONEKEEP_FAMILIAS_CONFERENCIA.md), sem erros e com16 ausências esperadas na fase de proposta. Não se reabriram rotas, diagnósticos bloqueados ou colocação individual. A cobertura integrada permanece **74/194**; não se contam candidatos como conteúdo de campanha.

[Contrato específico desta amostra](../tools/delivery-contracts/stonekeep-nbones1-sample-v1.json): base inicial explícita, allowlist antecipada, proteção binária do runtime e hashes dos assets aprovados. O hash da candidata apenas fixa a identidade avaliada, sem afirmar aprovação. [Relatório local](arte/stonekeep-nbones1-v01/verificacao-entrega.json) registra o commit avaliado; commits posteriores de evidências são identificáveis pelo histórico. Critérios de distribuição — IDs novos, física, conectividade, hidratação/save/load e reconstrução — **não aplicáveis e não executados**. Verificação técnica não equivale à avaliação visual ou manual.

Retenção: preservar esta única worktree/branch enquanto aguarda avaliação. `tmp/stonekeep-nbones1` contém a referência focal, seu manifesto e a comparação original; não há cópia de caches, navegador, save ou projeto por caso. O servidor do Pages não foi consultado nem atualizado: permanece `mq02-test-42bd59e`, fonte `42bd59eeae94b13a634d9976557a75d0b357252f`. WARDROBE sem distribuição/nichos pendentes, demais propostas e seleção mundial preservados. Claude pausado, testes manuais integrados e M02-BAL adiados; sem tag/release ou fechamento de Stonekeep/M02.
