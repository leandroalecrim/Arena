# Placas de Rihad — correção do caso R3

Correção de 25/12/2026, branch `feature/qualidade-rihad-placas`, a partir do develop `f21bbc8` (já com portão e PALM2). Trata só o caso R3 da auditoria `77b985f`. **Estado vigente: fixação e acesso tecnicamente verificados; acabamento visual de R3 permanece aberto.** Avaliação manual adiada, sem aprovação presumida.

## Causa

As placas usavam alturas fixas, 36 px ao sul e 72 px a leste, definidas para a fachada antiga. A arquitetura de quatro faces mudou a parede e as alturas não foram recalculadas. O ponto lógico e a porta de cada placa estavam certos; nenhuma associação errada foi encontrada.

## Regra adotada

A posição sai da geometria que desenha a própria parede (`ArenaRihadArchitecture.geometry`, a partir de `rect` e `side`):

- **Ao longo da parede:** a parte visível da placa encosta no batente, do lado em que já está o ponto lógico.
- **Na altura da parede:** termina na base da face, menos uma folga: 12 px ao sul, para não tocar o chão, e 0 a leste, para usar a parte mais larga da face sem sair para a rua.

A parte visível e as folgas ficam em `signs.face` de [RIHAD_DECOR_CONTRATOS](mapas/RIHAD_DECOR_CONTRATOS.json). O compilador falha se a porta não tiver módulo ou se a placa estiver do outro lado do vão, caso ainda sem ocorrência. Oeste mantém a projeção anterior e não foi avaliado; norte continua sem suporte.

## Resultado

Medido nos pixels opacos em cena. "Face" conta só a parede do módulo, sem o batente; por isso os valores de antes diferem dos da auditoria, que usou outro critério.

| Placa | Face | Porta e aproximação | Na face | Suporte na face | Sobre o vão | Sobre a aproximação | Encoberta pelo personagem na porta |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Pousada (313,43) | leste | (313,42), (314,42) | 2% → 81% | 16% → 81% | 2% → 0 | 51% → 0 | 32% → 0 |
| Casa (334,46) | leste | (334,45), (335,45) | 1% → 81% | 8% → 82% | 1% → 0 | 54% → 0 | 33% → 0 |
| Casa (373,97) | leste | (373,96), (374,96) | 1% → 81% | 8% → 82% | 1% → 0 | 54% → 0 | 33% → 0 |
| Casa (337,64) | sul | (336,64), (336,65) | 22% → 58% | 0 → 100% | 11% → 0 | 0 → 0 | 0 → 0 |
| Casa (367,67) | sul | (366,67), (366,68) | 22% → 58% | 0 → 100% | 11% → 0 | 0 → 0 | 0 → 0 |
| Casa (370,88) | sul | (369,88), (369,89) | 22% → 58% | 0 → 100% | 11% → 0 | 0 → 0 | 0 → 0 |

A placa não cabe inteira: ao lado do vão a face é um triângulo com no máximo 40 px, e a placa tem 44 px de largura. O canto que sobra fica sobre a cobertura e, ao sul, 4 px sobre a parede vizinha.

**Para a avaliação visual:** ao sul as placas ficaram 30 px mais baixas, perto da altura anterior a 25/11, quando houve relato de placas baixas na fachada antiga. Subir a placa a tira da face. A folga `"2"` influencia essa montagem, mas alterá-la não garante resolver a composição. Refinamento pode exigir composição ou asset em tarefa própria; não há autorização para ajuste de folga, escala, desenho ou arquitetura nesta integração.

## Evidências

Colunas na ordem do cadastro: (313,43), (334,46), (337,64), (367,67), (370,88) e (373,97). Linhas: entrada livre, personagem na porta, personagem diante da placa e legendas do jogo.

| | Antes | Depois |
| --- | --- | --- |
| Seis placas, 1:1 | [captura](evidencias/rihad-placas-v01/antes-1x.png) | [captura](evidencias/rihad-placas-v01/depois-1x.png) |
| Leste, 3× | [captura](evidencias/rihad-placas-v01/antes-leste-3x.png) | [captura](evidencias/rihad-placas-v01/depois-leste-3x.png) |
| Sul, 3× | [captura](evidencias/rihad-placas-v01/antes-sul-3x.png) | [captura](evidencias/rihad-placas-v01/depois-sul-3x.png) |
| Medições | [dados](evidencias/rihad-placas-v01/antes.json) | [dados](evidencias/rihad-placas-v01/depois.json) |

## Verificações

- **Entradas:** teclado, clique e toque emulado dão o mesmo resultado antes e depois. A pousada abre; as cinco casas seguem fechadas e o personagem para na aproximação.
- **Diff:** no Map009 só muda `arenaDecorSigns`, com identidade, ponto, porta, desenho e módulo iguais. Colisão, eventos e tilesets são idênticos.
- **Portão e PALM2:** `test-rihad-portao-palmeiras.cjs` passou nos dois modos.
- **Reconstrução:** duas execuções de `build-rihad-arrival.cjs` deram arquivos idênticos em `data/`.

Reproduzir: `node tools/test-rihad-placas.cjs <pasta>`, com `--antes` para o estado de origem. Requer Playwright e sharp em `NODE_PATH`.

## Limites

- Personagem posicionado perto de cada porta; o percurso da cidade não foi jogado. Chrome isolado, sessão em RAM, sem saves pessoais e sem aparelho físico.
- `test-rihad-decor.cjs` já falhava antes desta correção, na comparação com commits antigos. Ele também espera as alturas fixas de 36 e 72 px, que deixaram de existir. Não foi alterado nem executado.
- Toldos e material dos módulos (R4 e R5) não foram tocados.


## Revisão conjunta e integração técnica

Origem remota conferida em `9602f91f26d247da50f1c900bc749d84adafa381`, sem incorporar a auditoria inteira. Branch própria `feature/integracao-rihad-placas` sobre develop `639bc90`, preservando diário MQ02, portão e PALM2. [Verificação da combinação](evidencias/rihad-placas-integracao/verificacao.json), [seis placas](evidencias/rihad-placas-integracao/placas.json), [portão](evidencias/rihad-placas-integracao/portao.json) e [PALM2](evidencias/rihad-placas-integracao/palmeiras.json).

Reutilizada a evidência do Claude e executados os três modos focais sobre a árvore combinada no Chrome159 headless. Os novos recortes1:1/3× resultaram **idênticos por hash** às imagens de depois acima; elas são reutilizadas, sem duplicar arquivos ou tratar repetição como aceite visual. Perfis/contextos descartáveis, servidores próprios, posições e quests controladas na sessão RAM existente; salvamento normal bloqueado. NPCs pausados para a medição; sem saves pessoais, partida histórica ou percurso integral da campanha.

**Resultados técnicos:** seis pontos e vínculos mantidos;0% de sobreposição opaca com vão/aproximação/rua/personagem diante da porta em cada ocorrência. Pousada acessível por teclado/clique/toque emulado, cinco casas continuam fechadas, sem novos serviços. Os testes do portão e das palmeiras passaram novamente. Duas reconstruções com `node tools/build-rihad-arrival.cjs` deram os mesmos92JSONs de data/, sem delta de conteúdo ou alteração adicional; CRLF do checkout foi normalizado na comparação da fonte e as duas saídas foram idênticas por bytes.

**Dependências e isolamento:** `Arena_RihadArchitecture` já precede `Arena_RihadDecor` em plugins.js e expõe geometry. Todas as seis portas têm módulo correspondente por rect/side; carregamento/medição de cena sem erros. O Map009 conserva integralmente tiles, regiões, eventos, colisões, decoração restante, portão e PALM2: somente arenaDecorSigns muda. Fonte das imagens, escala e pontos lógicos intactos. Dados/modelo do diário MQ02 e persistência também estão byte a byte preservados contra639bc90. Sul/leste são os únicos lados com nova montagem. Oeste conserva altura/inset/espelhamento anteriores, sem ocorrência visual avaliada; norte continua sem suporte. Não se ampliou a regra para novos casos.

**Ressalvas vigentes:** largura não cabe integralmente na face; nas três sul a placa ultrapassa parte da superfície e está30px mais baixa. Os percentuais81%/58% medem fixação e não certificam acabamento. **R3 não está visualmente encerrado.** Futura tarefa poderá avaliar composição ou asset; nenhuma arte gerada, redesenhada ou reduzida, nem mudança arquitetônica, de toldos ou materiais feita nesta integração.

**Cobertura não executada:** suíte geral e percurso completo da campanha. `test-rihad-decor.cjs` conserva a falha histórica registrada pelo Claude, snapshots antigos e expectativa de alturas fixas; foi inspecionado, não reexecutado nem corrigido. Não está entre os resultados focais aprovados. Toque emulado não é teste de aparelho físico. Testes manuais do responsável permanecem adiados.

Para futura avaliação, visitar as seis coordenadas da tabela, comparar o lado leste com o sul, aproximar-se de cada porta e entrar na pousada. Avaliar altura/extravasamento sem confundir acesso funcional com aceite visual. Pages permanece congelado em `mq02-test-42bd59e`, fonte `42bd59eeae94b13a634d9976557a75d0b357252f`, sem workflow disparado. Spellsword v02, review/hammerfell39-visuais-combinados e demais propostas seguem separadas. Sem tag/release ou conclusão de marco.
