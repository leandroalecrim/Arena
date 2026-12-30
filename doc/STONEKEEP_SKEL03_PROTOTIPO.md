# Stonekeep — protótipo técnico isolado de SKEL03

**Imagem aprovada pelo responsável**, referência `d7c65bb0bf0e357bb9eaaa6edba87337db81525a`, branch `feature/m02-stonekeep-skel03-amostra`. Aprovação registrada nesta branch sem alterar seus pixels. **Ancoragem, transitabilidade e nove colocações não aprovadas**; resultado automatizado não equivale a avaliação manual integrada ou autorização de distribuição.

Branch `feature/m02-stonekeep-skel03-prototipo`, criada de develop `d543449085c291de6ef8005e7c9e4397e0b72050`; main consultada `61fc7ac93f289b91725562e9c8fc5a2063240dcf`. A amostra aprovada é dependência explícita. Os manifestos/prompts em `doc/arte/stonekeep-skel03-v01` preservam o estado histórico anterior à aprovação; a decisão vigente está aqui e em [aprovacao-imagem.json](evidencias/stonekeep-skel03-prototipo/aprovacao-imagem.json).

## Contrato efetivamente testado

[Contrato técnico](prototipos/STONEKEEP_SKEL03_PROTO.json), compilado apenas para a cópia RAM. PNG aprovado **96×96**, SHA-256 `29daa69c7dd4d638b686796cf127a8efec99c32ab13425efc63e3e2b975c7aa5`; crânio a oeste, pés a sudeste. Sem espelhamento, rotação, escala, recorte, regeneração ou exportação de variante. O consumidor técnico usa o arquivo inteiro em escala nativa1.

- Ponto lógico no tile oeste `(x,y)`, offset visual **(+24,0)**, âncora local **(48,96)**. Âncora mundial `(48×(x+1),48×(y+1))`; origem do canvas `(48×x,48×(y−1))`.
- Bbox alfa local `[8,60,88,94]`, extensão80×34. Limite inferior y94/última linha y93. Margens laterais8px e inferior2px. O desenho fica na fileira do piso, de y+12 a y+46px; a parte transparente superior não bloqueia ou cobre outro tile.
- Extensão visual nos dois tiles `(x,y),(x+1,y)`, **nenhuma célula sólida**. Um evento temporário em `(x,y)`, prioridade0 abaixo dos personagens, through=true, sem collider na segunda célula.
- Estático, walkAnime/stepAnime=false, lista somente com terminador0; não há mensagem, interação significativa, concessão, animação ou regra de cadáver/loot. A ordenação inferior mantém ossos sob os pés/corpo do jogador e da fixture visual de inimigo.

Transitabilidade e ancoragem são **adaptações em avaliação própria**: não são deduzidas pelo alfa ou aprovadas por semelhança com SKEL01. O adaptador fica exclusivamente em `tools/`, injetado pelo servidor local. Nenhuma extensão foi importada para o plugin ativo, plugins.js, index.html ou dados da campanha.

## Seleção e resultados

As nove referências do inventário foram conferidas no cache original existente: STKEEP1 flat45/MAP1 `0x802d`; projeção `Map015=(3+3×(89−MIF.X),3+3×MIF.Y)`, X espelhado. Sem nova extração, investigação de rotas ou reconstrução de mapa. Três casos cobrem piso aberto, paredes e corredor com objeto/pontos próximos; não foi necessário controle artificial adicional.

| MIF | Map015 oeste/leste visual | Evento RAM | Seleção e resultado |
|---|---|---:|---|
| (38,10) | (156,33)/(157,33) | 949 | Piso aberto de material cinza: travessias E/O e N/S nas duas células, retorno e ordenação preservados. Sem eventos próximos no recorte. |
| (12,28) | (234,87)/(235,87) | 950 | Paredes norte/oeste: desenho contido no piso, aproximações acessíveis e retorno mantidos; sem invasão de parede ou recorte da arte. |
| (25,57) | (195,174)/(196,174) | 951 | Corredor de três tiles, parede leste junto ao desenho, portas ao norte e tocha ao sul. Travessias/retorno mantidos; tocha846 continua sólida e sem sobreposição visual com a ossada. |

**949–951 são IDs temporários desta cópia RAM**, não reservas da campanha. Fonte em disco tem949slots; clone tem952. Duas compilações RAM idênticas preservaram integralmente dimensões, seis camadas/regiões, flags e eventos0–948. Nenhuma nova célula bloqueada ou alteração de cenário. As rotas nativas locais percorrem `x−1→x→x+1` e voltam, mais `y−1→y→y+1` e retorno em cada coluna visual. Não há passagem pelo lado fechado da parede.

### Composição com TORCHPST em MIF(25,58)

Tocha existente **evento846**, Map015(195,177), `!$Arena_Fang_torch_V02`. O frame nativo64×96 e o offset0 foram preservados; prioridade normal e through=false. As quatro aproximações acessíveis `(195,176),(194,177),(196,177),(195,178)` continuam barrando a entrada na base sólida. Nenhum bloqueio da tocha foi reduzido ou ignorado para acomodar SKEL03.

O teste de retângulos visuais usa o alfa somente para **comparação gráfica**, sem derivar colisão. Os desenhos não se intersectam: no enquadramento registrado, ossada `[392,108,472,142]`, tocha `[384,230,432,286]`, separados por88px em Y. A [captura de composição](evidencias/stonekeep-skel03-prototipo/mif25-57-composicao-tocha.png) mostra o objeto sólido inteiro e o piso entre ambos.

As portas MIF(24,56)/(26,56) ao norte mantêm seus eventos e comandos, fora das células do desenho; as aproximações não recebem collider novo. Não foram repetidas sua interação narrativa ou campanha: os registros anteriores são integralmente iguais à fonte. Nenhum móvel ou indicador de loot intersecta o desenho nos três casos; não se infere isso para as outras seis colocações.

### Posições ainda não avaliadas

| MIF | Map015 | Estado |
|---|---|---|
| (34,12) | (168,39) | Identidade/projeção confirmadas; encaixe não testado |
| (35,18) | (165,57) | Identidade/projeção confirmadas; encaixe não testado |
| (17,43) | (219,132) | Identidade/projeção confirmadas; encaixe não testado |
| (40,54) | (150,165) | Identidade/projeção confirmadas; encaixe não testado |
| (69,79) | (63,240) | Identidade/projeção confirmadas; encaixe não testado |
| (71,87) | (57,264) | Identidade/projeção confirmadas; encaixe não testado |

## Evidências automatizadas e isolamento

[Resultado completo](evidencias/stonekeep-skel03-prototipo/resultado.json) · [prancha nativa1:1](evidencias/stonekeep-skel03-prototipo/prancha-1x.png) · [hashes/conferência final](evidencias/stonekeep-skel03-prototipo/verificacao.json).

`node tools/test-stonekeep-skel03-prototype.cjs`, **Chrome159.0.8154.113**, servidor loopback próprio em porta livre, contexto descartável:

- Três percursos locais com movimento nativo acelerado, quatro sentidos acessíveis/retorno, sem through no jogador. Pressionar ação sobre cada uma das duas células não produz mensagem, evento significativo ou concessão; recursos, ouro, itens, quests, recibos e estados conferidos.
- Dezesseis capturas nativas816×624: norte, sobre oeste, sobre leste, sul e inimigo técnico por caso, mais composição com a tocha. Frame96×96/escala1/offset24,0/âncora0,5;1 e prioridade inferior verificados em todos os casos.
- Fixture de inimigo é um Game_Character visual separado, reutilizando sprite ativo, sem registro na lista de eventos/encontros, contato, patrulha ou recompensa. Removida após captura; sem combate ou mudança de configuração de patrulhas. Inimigos existentes ficam pausados somente durante a inspeção RAM.
- **Seis fixtures RAM**, uma sobre cada célula visual, removendo os três eventos técnicos do snapshot: hidratação recria exatamente três, conserva a posição e `lastRepair=null`, sem duplicação ou concessão. Reentrada mantém três eventos. São fixtures sintéticas, não saves históricos/pessoais.
- Save normal bloqueado por DataManager e Game_System durante a sessão. Guardar/carregar usa somente ArenaContinuation em memória; nenhuma chamada de gravação/remoção StorageManager no laboratório. Dados locais e sonda IndexedDB controlada preservados. Ganho artificial de123ouro, aplicado após verificar ausência de concessões, é descartado ao título.
- Fixture normal de campanha criada no perfil descartável antes do laboratório, slot16, retoma depois com o mesmo estado e Map015 original949slots, sem marcador/eventos técnicos. É conferência controlada via DataManager, não avaliação manual da tela de saves ou partida histórica.
- Debug desabilitado: entrada recusada, comando do título ausente e barra técnica oculta. Não há acesso por mapa mundial ou campanha. Servidores/contextos encerrados em finally.
- **65props ativos**, incluindo dez SKEL01,32TABLE1/cincoTABLE3, mantêm frames e offsets. Tocha846 preservada especificamente. Todos os dados/plugins/assets ativos são iguais à base; não houve erro JavaScript ou recurso faltante na execução concluída.

Não foi executada campanha inteira, observação da física original, mudança de loot/DEADBODY, combate ou teste de balanceamento. O isolamento bem-sucedido não aprova automaticamente o encaixe ou as seis posições restantes.

## Recomendação e limites

**Recomenda-se manter para avaliação a âncora(48,96), offset(+24,0) e adereço transitável sem células sólidas nestes três casos.** Não foi encontrado conflito que exigisse mover coordenadas, modificar geometria ou alterar a arte. A ossada permanece abaixo dos personagens e não elimina espaço de circulação; a composição com a tocha conserva a distinção entre adereço plano e objeto sólido.

O piso cinza de MIF(38,10) oferece menos contraste que a laje terrosa; as capturas1:1 registram essa condição, sem reabrir a arte aprovada ou produzir variante. Aprovação visual do contexto/contrato cabe ao responsável. As nove colocações não estão aprovadas ou distribuídas; seis ainda precisam de conferência individual caso seja autorizada expansão futura.

## Acesso local, infraestrutura e retenção

Na única worktree `D:\RPG Maker MV\Projects\Arena-worktrees\m02-stonekeep-skel03-prototipo`:

    node tools/serve-stonekeep-object.cjs

Abrir **http://127.0.0.1:8787/** em perfil descartável → **Testes / Debug → Campanha e mapas → Stonekeep · SKEL03 / protótipo RAM**. A barra técnica permite entrar a partir do título, trocar entre três casos, Guardar RAM, Carregar RAM, Reentrar e Título. `OBJECT_PROTO_PORT` permite outra porta; Ctrl+C encerra apenas essa instância. Não usar Novo Jogo como acesso à amostra. O teste automatizado encerrou seus próprios servidores; o comando inicia a prévia local.

Reuso explícito da infraestrutura parametrizada SKEL01 `d1bf103`: servidor com injeção HTML, clone RAM, frame de nome virtual reservado, hidratação e ArenaDebugHub/ArenaContinuation existentes. Alterações somente em `tools/` e contrato técnico; nenhum novo laboratório, sistema de saves ou adaptador no runtime ativo. `python tools/build-skel03-prototype-contract.py` consulta os caches canônicos em somente leitura e recompila somente o contrato técnico; `python tools/review-skel03-prototype-captures.py` recompõe a prancha de screenshots, sem transformar o PNG aprovado. Dependências Node/Playwright e Python/Pillow reutilizadas, sem copiar node_modules/caches; quando necessário, configurar NODE_PATH para o ambiente já instalado.

Worktree retida enquanto aguarda avaliação. Evidências selecionadas em `doc/evidencias/stonekeep-skel03-prototipo`. Checkpoints de casos/tocha em `tmp/stonekeep-skel03-prototipo`, ignorados, retidos para diagnóstico durante a avaliação; não são cópias de mapa/cache por captura. Mestres/candidatos/prompts da amostra preservados como dependência; seu preparador de exportação não foi executado nesta entrega. Nenhuma geração, reexportação artística ou limpeza geral.

Campanha e cobertura ativa65/194 permanecem iguais. WARDROBE segue separado, sem distribuição: imagem/transparência aprovadas, nichos físicos pendentes. Demais propostas visuais e seleção mundial separadas; Claude pausado. Pages congelado em `mq02-test-42bd59e`, fonte `42bd59eeae94b13a634d9976557a75d0b357252f`. Sem merge em main/develop, Pages, tag, release ou fechamento de Stonekeep/M02. Testes manuais adiados, sem aprovação presumida. Nenhuma próxima tarefa iniciada.
