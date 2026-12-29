# Stonekeep — protótipo isolado de SKEL01

**Imagem aprovada pelo responsável**, referência `6ec03361059e49d76de9ebedacd00bd1cd46be6c`, branch `feature/m02-stonekeep-skel01-amostra`. Aprovação registrada nesta entrega sem alterar os pixels ou o histórico da amostra. **Ancoragem, transitabilidade e as dez colocações continuam em avaliação**; o resultado técnico não é aprovação manual nem autorização para distribuição.

Branch de avaliação `feature/m02-stonekeep-skel01-prototipo`, baseada em `origin/develop` `33c879cb15ff7067d4a27d202137baa0ae936efb`. Somente a imagem, mestre e documentação da amostra foram recuperados como dependência explícita. Nenhuma proposta WARDROBE ou outra branch visual foi incorporada.

Os manifestos/prompts em `doc/arte/stonekeep-skel01-v01` preservam o estado histórico da produção em6ec0336, anterior à aprovação. A decisão vigente está neste documento e em [aprovacao-imagem.json](evidencias/stonekeep-skel01-prototipo/aprovacao-imagem.json); não reinterpreta a aprovação como aceite do contrato.

## Contrato efetivamente testado

Contrato reproduzível: [STONEKEEP_SKEL01_PROTO.json](prototipos/STONEKEEP_SKEL01_PROTO.json). PNG original inteiro, **96×96**, sem escala, espelhamento, rotação ou reexportação artística. SHA-256 `56b43ae4109246a45fb1867d4b9fb8d7b43bf21e6748d835208a12678c4e75bb`.

- Crânio a leste; bbox alfa `[8,55,88,94]`, extensão 80×39, última linha ocupada y93/limite inferior y94. Margens laterais 8 px e inferior 2 px preservadas.
- Coordenada lógica `(x,y)` no **tile oeste**, offset de desenho **(+24,0)** e âncora local **(48,96)**. A âncora mundial é `(48×(x+1),48×(y+1))`; a origem do canvas é `(48×x,48×(y−1))`. A posição lógica não se move.
- Ocupação visual de dois tiles na fileira `(x,y),(x+1,y)`. O alfa fica dentro dessa fileira, entre y+7 e y+46 px, sem invadir a parede no caso estreito. Ocupação visual não significa reserva física.
- **Nenhuma célula sólida.** Um único Game_Event técnico por desenho, `priorityType=0` (abaixo dos personagens), `through=true`, estático, sem caminhada/animação. Lista nativa contém somente o terminador 0, sem mensagens, scripts ou concessões. Não há collider oculto na segunda célula.
- A prioridade inferior conserva o desenho sob jogador e inimigos inclusive quando seus pés passam sobre os ossos. Sem alterar prioridade/opacidade dos personagens ou a imagem. Nenhuma regra de cadáver, loot no corpo, combate ou DEADBODY é introduzida.

Essa transitabilidade é **adaptação proposta do adereço plano**, não comprovação da física original, consequência automática do alfa ou extensão da aprovação da imagem. O consumidor ativo TABLE1/TABLE3 não foi alterado: o frame integral e o offset são reconhecidos somente pelo nome virtual reservado no adaptador em `tools/`.

## Seleção e resultados individuais

As dez referências do inventário foram conferidas contra flat44/MAP1 `0x802c` no cache original existente, sem nova extração ou investigação de rotas. Projeção: `Map015=(3+3×(89−MIF.X),3+3×MIF.Y)`, X espelhado. Quatro casos cobrem piso aberto, parede e pontos de interesse; não houve necessidade de controle artificial adicional.

| MIF | Map015 / evento temporário | Motivo e resultado |
|---|---|---|
| (39,18) | (153,57) / 939 | Piso amplo com tapete: travessia e retorno E/O e N/S nas duas células, escala e apoio preservados. Sem eventos próximos no recorte. |
| (6,22) | (252,69) / 940 | Parede a leste, em x254. Os dois tiles visuais são piso seco; desenho termina 8 px antes da parede. Travessia das duas células/retorno preservados. A aproximação por além da parede continua impossível; não se abriu passagem. |
| (12,6) | (234,21) / 941 | Tesouro838 em (234,18), bagagem857 em (231,18). Ambos ficam fora do desenho; sem sobreposição com o indicador de loot, alteração dos comandos ou bloqueio adicional de aproximação. |
| (21,30) | (207,93) / 942 | Porta MIF(20,31), seis eventos585–590 em x209–211/y95–96. Desenho fora do vão e da aproximação imediata; coordenadas/comandos anteriores preservados. Travessia e retorno locais sem alteração da porta. |

**939–942 são IDs apenas da cópia RAM**, não reservas da campanha. Map015 em disco mantém 939 slots. Duas compilações RAM idênticas acrescentaram quatro eventos, preservando integralmente todos os eventos anteriores e os seis planos de tiles, incluindo regiões. A conferência das vizinhanças registra flags de passagem e regiões; não se alterou piso, água, parede, colisão ou geometria para acomodar o desenho.

As rotas nativas locais percorrem `x−1 → x → x+1` e retornam; nas duas colunas visuais percorrem `y−1 → y → y+1` e retornam. No caso da parede, o limite leste continua sendo o cenário, não SKEL01. A conclusão vale para essas aproximações acessíveis, sem alegar travessia através da parede ou teste das seis ocorrências não selecionadas.

## Evidências e isolamento

[Resultado automatizado](evidencias/stonekeep-skel01-prototipo/resultado.json) · [prancha 1:1](evidencias/stonekeep-skel01-prototipo/prancha-1x.png) · [manifesto e verificações finais](evidencias/stonekeep-skel01-prototipo/verificacao.json).

`node tools/test-stonekeep-skel01-prototype.cjs`, Chrome **159.0.8154.113**, servidor loopback próprio/porta livre e contexto descartável:

- Quatro casos, movimentos nativos locais acelerados e retorno; nenhum bloqueio extra nos percursos. Sem through no jogador, teletransporte entre passos, alteração de superfície ou abertura de portas.
- Vinte capturas nativas 816×624: norte, sobre tile oeste, sobre tile leste, sul e inimigo técnico por caso. As capturas identificam sessão RAM/contrato em avaliação; a prancha usa recortes 1:1, sem ampliar ou alterar a arte.
- Desenho abaixo do jogador em todas as posições registradas. Uma fixture visual de inimigo reutiliza o sprite de rato ativo, com Game_Character separado e prioridade normal; não entra na lista de encontros/eventos do mapa, não tem contato, patrulha ou recompensa e é removida após a captura. É conferência de ordenação, não teste de combate.
- Ausência de mensagem/evento significativo após comando de ação sobre o adereço; inventário, recursos, quests, recibos, ouro e estados permanecem iguais ao início da sessão. Os comandos dos eventos próximos e os anteriores à cópia RAM permanecem preservados; não se repetiram coleta ou abertura narrativa.
- **Oito fixtures sintéticas RAM**, uma por célula visual dos quatro casos, removendo os eventos técnicos do snapshot: hidratação recria exatamente quatro eventos, conserva posição sobre a ossada, `lastRepair=null`, sem duplicação ou concessão. Não são saves históricos/pessoais.
- Reentrada mantém quatro eventos técnicos. Guardar/carregar usa ArenaContinuation existente, apenas RAM. Save normal recusado por DataManager e Game_System; nenhuma chamada de gravação/remoção StorageManager durante a sessão.
- Dados locais e uma sonda IndexedDB controlada permanecem iguais. Ganho artificial de +123 ouro, aplicado somente depois das verificações de ausência de concessão, é descartado ao título. Uma fixture normal de campanha criada antes do laboratório no perfil descartável (slot16) é retomada com o mesmo estado e Map015 original, sem eventos técnicos.
- Debug desabilitado: entrada recusada, comando no título ausente e barra técnica oculta. Não há ligação com campanha/mapa mundial.
- **55 objetos ativos**, incluindo 32 TABLE1 e cinco TABLE3, conservaram frames e offsets. Arquivos funcionais de Stonekeep/Fang Lair, demais mapas, plugins, assets e recompensas permanecem idênticos à base. Nenhum erro JavaScript ou recurso faltante na execução concluída.

Uma falha inicial foi exclusivamente da checagem de arquivos recuperados ainda não rastreados: `git diff` interpretava sua ausência no índice como exclusão em relação ao commit da amostra. A checagem foi corrigida para comparar SHA-256 diretamente com `git show` dos arquivos aprovados. Nenhuma alteração no jogo ou redução de expectativa; a execução combinada posterior passou.

## Recomendação e limitações

**Recomenda-se manter âncora(48,96), offset(+24,0) e plano transitável sem células sólidas para avaliação.** As quatro posições comportaram o contrato sem alteração de arte/geometria e sem conflito visual identificado nas capturas. O posicionamento em prioridade inferior evita ossos sobre pés/corpo, mantendo leitura suficiente nos pisos/tapete testados.

A recomendação técnica não aprova o contrato nem as dez colocações. Se autorizada uma distribuição futura, conferir as seis posições restantes individualmente. Não houve observação da movimentação original, avaliação manual do responsável, teste de campanha completa, save histórico real ou combate. Nenhuma ocorrência é declarada distribuída e a cobertura residual funcional não aumenta.

## Acesso técnico local e armazenamento

Na única worktree `D:\RPG Maker MV\Projects\Arena-worktrees\m02-stonekeep-skel01-prototipo`:

    node tools/serve-stonekeep-object.cjs

Abrir **http://127.0.0.1:8786/** em perfil descartável → **Testes / Debug → Campanha e mapas → Stonekeep · SKEL01 / protótipo RAM**. A barra técnica também oferece Entrar no título, quatro casos, Guardar RAM, Carregar RAM, Reentrar e Título. `OBJECT_PROTO_PORT` permite outra porta. O servidor é iniciado por esse comando e encerrado com Ctrl+C; os testes encerraram seus próprios servidores/contextos em finally. Não se usa Novo Jogo para entrar no protótipo.

Dependências de teste reutilizadas, sem copiar node_modules/cache: Node/Playwright disponíveis no ambiente (`NODE_PATH` deve apontar ao diretório que contém Playwright). O compilador `python tools/build-skel01-prototype-contract.py` consulta o cache canônico existente em somente leitura e grava somente o contrato técnico, nunca Map015. O servidor/adaptador reutiliza o padrão parametrizado de TABLE3 `99f23ab`, com mudanças locais para evento transitável/prioridade inferior/offset24; não é plugin ativo, não consta de plugins.js e só é injetado pelo servidor técnico.

A prancha pode ser recomposta por `python tools/review-skel01-prototype-captures.py`, usando os screenshots já selecionados, sem nova sessão ou alteração do desenho.

Uma worktree para todos os casos, retida enquanto aguarda avaliação. Evidências selecionadas em `doc/evidencias/stonekeep-skel01-prototipo`; `tmp/stonekeep-skel01-prototipo` é reservado a checkpoints de diagnóstico do runner, sem necessidade de cópias completas. Contextos são descartáveis, sem perfil pessoal ou cache duplicado por captura. Não houve limpeza geral ou retirada de outra proposta.

WARDROBE segue separado: imagem/proporções e transparência v02 aprovadas, nichos físicos pendentes, sem distribuição ou integração do adaptador. Demais propostas visuais/seleção mundial separadas; Claude pausado. Pages permanece `mq02-test-42bd59e`, fonte `42bd59eeae94b13a634d9976557a75d0b357252f`. Sem merge em main/develop, geração de imagem, Pages, tag, release, fechamento de Stonekeep/M02 ou início de outra tarefa. Testes manuais continuam adiados, sem aprovação presumida.
