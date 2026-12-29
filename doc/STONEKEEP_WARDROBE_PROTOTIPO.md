# Stonekeep — WARDROBE: protótipo técnico isolado

**Histórico V01:** este relatório registra `974e971460a26002596ca008780e49142fc51677`, sem transparência. A [revisão V02](STONEKEEP_WARDROBE_REVISAO_V02.md) testa o efeito visual localizado, mantém a base e os conflitos físicos e preserva estas evidências anteriores.

**Imagem e proporções aprovadas; contrato físico ainda pendente.** Branch `feature/m02-stonekeep-wardrobe-prototipo`, base develop `33c879cb15ff7067d4a27d202137baa0ae936efb`. Dependência explícita: amostra `a2314e605bb7aec222f7bc8bee1e6dc13bfde8c2`, incorporada somente nesta branch. Sem merge em main/develop, distribuição dos 14 armários ou alteração da campanha.

[Contrato testado](prototipos/STONEKEEP_WARDROBE_PROTO.json) · [resultado focal](evidencias/stonekeep-wardrobe-prototipo/resultado.json) · [preservação/aprovações](evidencias/stonekeep-wardrobe-prototipo/preservacao.json) · [capturas N/S](evidencias/stonekeep-wardrobe-prototipo/comparacao-norte-sul.png) · [laterais e altura](evidencias/stonekeep-wardrobe-prototipo/laterais-altura.png).

## Conclusão e recomendação

**Não recomendar a aplicação indiscriminada da base 3×1 às 14 posições.** A máscara funcionou no controle aberto e no canto MIF(58,16), com contorno/retorno e sem isolamento adicional. Nos nichos MIF(49,11), (51,11) e (48,23), ocupa toda a largura do piso, corta o contorno e torna três células adicionais inacessíveis em cada caso. São nove células de piso isoladas na cópia RAM, não nove bloqueios físicos extras. A campanha permanece intacta.

A ordenação nativa está correta: norte atrás, sul à frente. Porém a altura aprovada esconde **100% do personagem imediatamente ao norte**, ainda em piso transitável. Dois tiles ao norte, onde há piso, esconde cerca de **31,7%**. Laterais disponíveis e sul: 0% de cobertura pelo armário. É uma questão técnica de oclusão/leitura; não reabre a aprovação da imagem ou proporções. Nenhum fade, recorte, redução, nova direção ou deslocamento foi aplicado para esconder o problema.

Menor ajuste **proposto para avaliação futura, não implementado**: transparência temporária localizada no sprite do armário quando houver interseção visual e o personagem estiver atrás (por exemplo opacity 128, retornando a 255 ao sair). Preservar bitmap, âncora e colisão. Isso melhora leitura ao norte, mas **não resolve** o corte físico dos nichos. Não há redução da base demonstrada como coerente nesta entrega: é necessária decisão específica sobre o piso de fundo isolado ou outro contrato físico fundamentado. Não se pode reduzir para um tile por conveniência, trocar orientação, mover o ponto lógico ou abrir paredes. Não se recomenda distribuir nesses nichos antes dessa decisão.

## Contrato efetivamente testado

- PNG aprovado `art/candidates/stonekeep-wardrobe-v01/wardrobe-south.png`, SHA256 `1fbcb760d85ca0a9f8640eedc1769ed34f53c1492e267fb0e786d68c0a8c8954`. Pixels e mestres idênticos à amostra aprovada.
- Frame **144×144**, frente sul, escala nativa 1, âncora nativa (0,5;1)/local **(72,144)**, apoio inferior visível **y142**, offset (0,0). Origem do canvas no mundo `(48×(x−1),48×(y−2))`; âncora `((x+0,5)×48,(y+1)×48)`.
- Bbox alfa local (19,18,124,142), extensão 105×124: projeção visual alcança as duas fileiras ao norte. Essas fileiras **não recebem colisão** pela imagem.
- Base declarada `(x−1,y),(x,y),(x+1,y)`, rect local (0,96,144,48). Somente esses três eventos sólidos, prioridade normal, through=false. Evento central tem imagem; laterais vazias. Sem animação, movimento ou comandos além do terminador 0; sem interação, loot ou concessões.
- Física não foi derivada do alfa. A medição alfa é usada **apenas** para quantificar a cobertura visual do personagem na composição nativa.
- O frame 144×144 é tratado exclusivamente pelo adaptador em tools/, reconhecendo nome virtual reservado. TABLE1/TABLE3 ativos continuam com 96×96/offset(+24,0) e 144×96/offset0. Nenhuma extensão do consumidor de produção, registro em plugins.js ou arquivo em img/.

## Escolha dos casos e resultados

As 14 referências foram relidas do inventário/cache existente: flat48, MAP1 0x8030, projeção `Map015=(3+3×(89−X),3+3Y)`. Nenhuma nova extração original, rota distante, emulador ou diagnóstico bloqueado foi investigado. Todas as referências permanecem no contrato; quatro originais representativas foram escolhidas e acrescentou-se um controle aberto claramente técnico. Não se afirma representar uma ocorrência original nesse controle.

| Caso / justificativa | Centro Map015 / chegada técnica | IDs RAM oeste, visual, leste | Resultado físico |
| --- | --- | --- | --- |
| Controle aberto; peça independente com quatro lados disponíveis | (155,197); chegada(155,196) | 939 / **940** / 941 | 8 aproximações bloqueadas; 12 pontos de contorno com retorno; nenhum piso adicional isolado |
| MIF(58,16); canto junto a paredes norte/oeste, lado leste livre | (96,51); chegada(96,52) | 942 / **943** / 944 | 7 aproximações; 9 pontos de contorno com retorno; nenhum piso adicional isolado. Cornija projeta-se sobre a parede ao norte, sem recorte do PNG; não há porta próxima |
| MIF(49,11); nicho de três tiles, perto de outro armário | (123,36); chegada(123,37) | 945 / **946** / 947 | Base interrompe o contorno; três células ao norte isoladas: (122,35),(123,35),(124,35). Só o lado sul continua ligado à chegada |
| MIF(51,11); outro membro do par, com parede existente entre ambos | (117,36); chegada(117,37) | 948 / **949** / 950 | Mesmo conflito: (116,35),(117,35),(118,35) isoladas. Centros separados por 6 tiles; sem sobreposição entre os móveis |
| MIF(48,23); fim de corredor próximo do tesouro823, para altura/POI | (126,72); chegada(126,71) | 951 / **952** / 953 | Três células ao sul isoladas: (125,73),(126,73),(127,73). Aproximações do tesouro preservadas; não é contorno completo |

Os 939 slots de origem e seis planos de Map015 permanecem idênticos. Slots939–953 pertencem **somente à RAM deste protótipo**, não reservas para a campanha. Duas compilações RAM estáveis, total954 slots. Não houve reconstrução dos mapas ativos.

O par49/51 foi escolhido pela proximidade entre referências inventariadas, não por colocar um segundo armário artificialmente ao lado. A parede intermediária foi preservada; [captura completa do par, lado sul](evidencias/stonekeep-wardrobe-prototipo/mif49-11-sul.png). Não extrapola para a circulação de todos os conjuntos de armários.

Não há porta no entorno imediato dos quatro casos originais; não se criou uma porta para o teste. O caso com ponto de interesse real é o tesouro823 em Map015(126,69), MIF(48,22). Permanecem acessíveis as quatro aproximações (126,68),(126,70),(125,69),(127,69). O sprite do tesouro continua visível; na aproximação sul(126,70), o armário cobre parcialmente o personagem, evidência da limitação visual. Não se repetiu coleta ou recompensa do tesouro.

## Circulação e oclusão: alcance das provas

Teste com colisão/movimento nativos, patrulhas pausadas e janela local 9×9. Movimentos foram concluídos de forma acelerada pelo teste, não são avaliação manual nem percurso original. Cada aproximação de piso foi testada contra as três bases; rotas ligadas à chegada foram percorridas com retorno. Pontos desconectados foram registrados como conflito, **não** tratados como rotas aprovadas ou simplesmente excluídos da conclusão.

Capturas norte/sul/laterais preservam o enquadramento144×144, apoio, cornija e margens. As posições laterais sobre paredes são marcadas como indisponíveis nas pranchas; não há jogador colocado dentro da parede. Botões de **inspeção** posicionam fixtures em piso válido, inclusive no lado desconectado para demonstrá-lo. Essas vistas são identificadas como inspeção posicionada, não travessia demonstrada. O controle e MIF(48,23) também mostram dois tiles ao norte.

O teste mede a interseção dos pixels do personagem/armário e a ordem real dos sprites, com limiar alfa 32 apenas para análise visual. Não muda a opacidade (permanece 255), não torna o desenho transparente nem usa essa medição na colisão. O contorno físico não se confunde com a área visualmente coberta. Ao sul e nas laterais disponíveis, personagem legível sem cobertura pelo armário.

## Hidratação, retomada e isolamento

`node tools/test-stonekeep-wardrobe-prototype.cjs` concluiu cinco casos/15 bases, **15 fixtures RAM**, hidratação/reentrada sem duplicação e preservação dos **55 adereços existentes**, incluindo 32 TABLE1 e 5 TABLE3 com seus frames/offsets. Os demais mapas, objetos de Fang Lair e arquivos funcionais permanecem iguais à base; não se repete a bateria de Fang Lair.

Retomada: um passo nativo legal até piso adjacente, com extensão **somente técnica** da escolha de destino: deve estar conectado à chegada do caso na janela local. Isso evita recuperar a fixture no fundo isolado do nicho. MIF(48,23) é recuperado ao norte(125/126/127,71), em vez de ir para a faixa sul sem retorno; demais casos recuperam ao sul. Sem teleporte através de parede, consumo, gravação normal ou alteração do contrato de produção. Se não houver vizinho válido, o adaptador falha com diagnóstico e mantém a fixture.

Usado o laboratório RAM já existente ArenaContinuation/ArenaDebugHub. Save normal recusado tanto por DataManager quanto por Game_System, Guardar/Carregar somente RAM, descarte ao título e debug=false ocultando/recusando entrada. Nenhum novo laboratório/sistema de save foi criado.

Uma fixture normal controlada em slot16, criada no contexto descartável antes do laboratório, foi reaberta depois com o mesmo estado, Map015 de939 slots e sem armários técnicos. LocalStorage/IndexedDB controlado conservaram a mesma fotografia, sem chamadas StorageManager.save/remove durante a sessão. Um ganho **artificial de 123 ouro na fixture**, aplicado depois de verificar ausência de concessões das peças, foi descartado no retorno ao título. Não vem dos armários.

Sem erros de carregamento ou recursos faltantes. Resultado aprovado de **medição, preservação e isolamento**, não aprovação do encaixe dos três nichos ou da oclusão. Não foram usados saves históricos reais, perfis pessoais ou dados do responsável. Testes manuais continuam adiados.

## Acesso técnico local

Na worktree `D:\RPG Maker MV\Projects\Arena-worktrees\m02-stonekeep-wardrobe-prototipo`:

    node tools/serve-stonekeep-object.cjs

Node disponível neste ambiente:

    & 'C:\Users\hplea\.cache\codex-runtimes\codex-primary-runtime\dependencies\node\bin\node.exe' tools/serve-stonekeep-object.cjs

Abrir **http://127.0.0.1:8783/** em perfil descartável, a partir do título. **Testes / Debug → Campanha e mapas → Stonekeep · WARDROBE / protótipo RAM**. A barra oferece cinco casos, inspeções norte/norte2/sul/oeste/leste, Guardar RAM, Carregar RAM, Reentrar e Título. Inspeção indisponível por parede retorna sem mover. Os casos reiniciam na chegada documentada; não movem as peças. A saída Título descarta a sessão. No controle aberto, a chegada fica ao norte e o jogador começa visualmente oculto pelo armário; use Sul (inspeção) para vê-lo e comparar. Isso é a limitação demonstrada, não recurso ausente.

`OBJECT_PROTO_PORT` permite outra porta explícita; Ctrl+C encerra esta instância. Não ocupa o servidor canônico 8774 ou TABLE3 em 8782. O teste não deixa servidor/processo ativo. Sem acesso via campanha normal, mapa mundial, Pages ou pacote público.

Reuso técnico do commit TABLE3 `99f23ab`: servidor/adaptador parametrizados e padrão de teste RAM, copiados como dependência identificada, sem merge daquela branch inteira. Mudanças localizadas em tools/: contrato WARDROBE, frame selecionado144×144, rótulos/chegadas por caso, inspeções e reparo conectado. Código técnico não foi levado a js/, data/ ou plugins.js.

## Armazenamento e preservação

Uma única worktree/servidor atende aos cinco casos, sem cópias completas por captura ou cache duplicado. `python tools/build-wardrobe-prototype-contract.py` só escreve o contrato técnico em doc/prototipos; consulta referências canônicas readonly. `python tools/review-wardrobe-prototype-captures.py` monta as pranchas por recortes nativos 1:1, sem reexportar/redimensionar o PNG aprovado.

Capturas/resultados selecionados em doc/evidencias/stonekeep-wardrobe-prototipo. Checkpoints interrompidos em tmp/stonekeep-wardrobe-prototipo são retidos até conclusão/diagnóstico e retirados pelo runner somente após sucesso; contexts/browser/server encerrados em finally. A worktree desta proposta permanece protegida enquanto aguarda avaliação. Nenhuma limpeza geral ou retirada de referências aprovadas/caches foi executada.

Campanha: 55/194 adereços representados, **nenhum WARDROBE acrescentado**. TABLE1/TABLE3, 180 encontros, 70 portas, 22 tesouros, seis refúgios, sete tochas, oito barris, três bagagens, chave/cinco fechaduras/Forçar, pergaminho, MQ02, loot e saves inalterados. Imagem/proporções aprovadas não autorizam base física ou as 14 colocações.

Propostas visuais/seleção mundial separadas; Claude pausado; testes manuais/M02-BAL adiados. Pages congelado em `mq02-test-42bd59e`, fonte `42bd59eeae94b13a634d9976557a75d0b357252f`. Sem main/develop, geração de imagens, Pages, tag/release, fechamento de Stonekeep/M02 ou início de outra tarefa.
