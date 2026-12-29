# Stonekeep — WARDROBE: colisão e transparência, revisão V02

**Decisão posterior do responsável:** transparência localizada V02 de `96b9f30a2678effcd4195cc4b051446b9e611226` aprovada. Imagem e proporções continuam aprovadas; contrato físico dos nichos permanece pendente. A decisão não autoriza distribuir WARDROBE, integrar o adaptador técnico ou promover a proposta a main/develop. O texto e as evidências abaixo preservam o histórico da revisão técnica; não se repetiu a investigação dos nichos. [Registro da aprovação delimitada](arte/stonekeep-wardrobe-v02/aprovacao.json).

**Imagem/proporções preservadas e aprovadas; contrato físico continua pendente.** Branch `feature/m02-stonekeep-wardrobe-oclusao-v02`, baseada em `974e971460a26002596ca008780e49142fc51677`. Usada a mesma worktree de avaliação; o commit/branch anteriores e suas capturas/resultados permanecem preservados. Não houve merge em main/develop nem distribuição de armários.

[Resultados focais](evidencias/stonekeep-wardrobe-v02/resultado.json) · [preservação e comparação](evidencias/stonekeep-wardrobe-v02/preservacao.json) · [antes/depois ao norte](evidencias/stonekeep-wardrobe-v02/norte-antes-depois.png) · [altura, sul e laterais](evidencias/stonekeep-wardrobe-v02/altura-sul-laterais.png) · [análise física](evidencias/stonekeep-wardrobe-v02/base-justificativa.png) · [vídeo silencioso](evidencias/stonekeep-wardrobe-v02/ativacao-restauracao.webm) · [decodificação do vídeo](evidencias/stonekeep-wardrobe-v02/media-verificacao.json).

## Decisão física: manter pendências, sem máscara fabricada

A arte aprovada apresenta corpo/plinto e apoios nos três setores horizontais da grade. Isso justifica conservar a reserva de volume anterior como hipótese técnica, mas não prova sua adequação a todos os nichos. Não se gerou uma máscara a partir do alfa. A [prancha de análise](evidencias/stonekeep-wardrobe-v02/base-justificativa.png) separa o desenho elevado, a base declarada e o piso que fica isolado.

| Hipótese | Justificativa e decisão | Foi instanciada/testada? |
| --- | --- | --- |
| 3×1 anterior | Três células sob o corpo/plinto. Conserva todos os apoios, mas ocupa toda a largura dos nichos | Sim, contrato anterior e V02; conflito preservado |
| 1×1 central | Deixaria corpo e apoios laterais sem reserva, permitindo atravessar parte do móvel; não há passagem sob ele estabelecida | Não; rejeitada por falta de coerência física |
| 2×1 | Na grade centrada, deixaria um setor lateral do desenho sem reserva ou exigiria outra ancoragem. Não é solução demonstrada para a peça aprovada | Não; rejeitada, sem escolher arbitrariamente um lado livre |
| Profundidade 3×2, ao norte ou ao sul | Altura projetada não determina profundidade no piso. Apenas incluir a faixa isolada na máscara não restabelece circulação e esconderia a perda na contagem | Não; falta justificativa própria para essa profundidade |
| Transparência localizada | Melhora a leitura do personagem sem alterar o corpo físico ou o piso | Sim, como apresentação; não é solução de colisão |

**Nenhuma nova máscara física foi considerada suficientemente sustentada para teste.** A autorização permitia encerrar assim, mantendo as pendências. Não se deslocou o ponto lógico, não se abriu parede e não se transformou o piso isolado em parede/região bloqueada. Não há solução comum comprovada para as 14 posições.

Recomendação: manter a base 3×1 em avaliação para os contextos abertos e o canto já demonstrado; **não autorizar distribuição nos três nichos**. É necessária decisão específica sobre preservar o acesso às faixas de fundo ou outro contrato fisicamente fundamentado. A transparência não deve ser usada para aprovar esses encaixes por associação. Nenhuma nova investigação original/rota bloqueada foi iniciada.

## Contrato físico anterior versus V02

Imagem 144×144, frente sul, âncora(72,144), apoio visível y142, offset(0,0). Evento visual na coordenada lógica central. Mesmas células sólidas `(x−1,y),(x,y),(x+1,y)`, rect local(0,96,144,48), sem interação, animação, loot ou recompensa. PNG/master idênticos à aprovação `a2314e6`; hash do candidato `1fbcb760d85ca0a9f8640eedc1769ed34f53c1492e267fb0e786d68c0a8c8954`.

A comparação automática com V01 confirmou igualdade exata das bases, IDs, aproximações, rotas/retorno, pontos isolados e resultados de conectividade nos cinco casos. Os números abaixo são células alcançáveis na janela **local 9×9**, desde a mesma chegada técnica, antes/depois de colocar a base. Não são nova auditoria da dungeon.

| Caso | Centro Map015 / IDs RAM oeste, visual, leste | Piso alcançável antes→depois, V01=V02 | Resultado |
| --- | --- | --- | --- |
| Controle aberto técnico | (155,197) / 939, **940**, 941 | 81→78 | Só três bases retiradas; contorno completo de 12 pontos e retorno |
| MIF(58,16), parede norte/oeste | (96,51) / 942, **943**, 944 | 36→33 | Só três bases retiradas; contorno de 9 pontos e retorno |
| MIF(49,11), nicho | (123,36) / 945, **946**, 947 | 18→12 | Três bases e três células de piso ao norte isoladas: (122,35),(123,35),(124,35) |
| MIF(51,11), nicho vizinho | (117,36) / 948, **949**, 950 | 18→12 | Três bases e três células ao norte isoladas: (116,35),(117,35),(118,35) |
| MIF(48,23), fim de corredor/tesouro | (126,72) / 951, **952**, 953 | 18→12 | Três bases e três células ao sul isoladas: (125,73),(126,73),(127,73) |

O isolamento adicional é indireto: as nove células continuam sendo piso sem novo bloqueio próprio, mas a base corta seu acesso. Nos nichos, só três pontos do contorno ficam ligados à chegada; o lado oposto só pode ser mostrado como inspeção posicionada. As pranchas mantêm essa distinção, sem apresentar posicionamento técnico como travessia legítima.

O tesouro 823 em (126,69) permanece visível. Suas quatro aproximações (126,68),(126,70),(125,69),(127,69) continuam ligadas à chegada, com e sem o efeito. Não se repetiu coleta/recompensa nem se alterou o evento. Não há porta no entorno imediato dos casos originais; não foi fabricada uma para o teste.

## Transparência localizada testada

Implementação somente no adaptador técnico `tools/prototypes/stonekeep-object.js`; configuração central no [contrato](prototipos/STONEKEEP_WARDROBE_PROTO.json), bloco `occlusion`.

- Alvo: exclusivamente sprites virtuais WARDROBE da sessão RAM. TABLE1, TABLE3, objetos comuns e outros laboratórios não recebem o efeito.
- O personagem deve estar **atrás na ordenação nativa** e haver interseção de pixels visuais. A ordem é consultada, não substituída; prioridade, posição, frame e colisão não mudam.
- Valor inicial mantido: **opacity 128/255 (~50,2%)**. Não foi necessário testar outro valor nesta entrega.
- Para ativar: ao menos 16 pixels de interseção (alfa original ≥32) em **três atualizações consecutivas**. Isso evita acionamento por contato visual marginal momentâneo.
- Uma vez ativo, permanece enquanto houver interseção positiva e personagem atrás. Sem interseção ou sem ordenação atrás, restaura imediatamente a opacidade original 255. Não há retenção de transparência fora da situação.
- Máscaras de pixels são cacheadas por bitmap/frame, apenas para apresentação. Não geram colisão. Cada Sprite_Character tem estado próprio em WeakMap, independente dos outros armários.
- Trocar caso, reentrar, carregar RAM, terminar a cena e sair ao título limpa o estado visual. Ao carregar, a situação é reavaliada; se voltar a estar atrás/sobreposto, o efeito ativa novamente após os critérios, em vez de reaplicar valor salvo.
- O Game_Event permanece com opacity 255. Nenhum campo de transparência/pending foi adicionado aos objetos serializados; estado só no sprite/closure, fora do save.

Resultado visual: norte imediato ativa128 nos cinco casos; norte2 ativa128 nos dois casos onde há piso, preservando a leitura parcial que antes era coberta. Sul e laterais disponíveis permanecem255. Onde existe parede, a inspeção é registrada como indisponível. Posição/frame das capturas OFF/ON são comparáveis; apenas a transparência e o indicador técnico diferem. Imagem/proporções não foram retocadas.

O teste de borda alternou 12 atualizações entre interseção de 10 pixels e zero: opacidade sempre255. Ao manter 25 pixels, sequência255/255/128; ao voltar à borda com 10 pixels manteve128; em zero restaurou255. São fixtures de posição sub-tile no controle aberto, não alteração de física. O vídeo usa movimento nativo em tempo normal, sem aceleração.

O par49/51 foi testado alternando a sobreposição entre os dois: apenas o armário correspondente ativou e o anterior restaurou. Os centros reais estão separados por 6 tiles e parede; não há interseção simultânea dos dois com o personagem nesses casos. Não se moveram os armários para fabricar uma demonstração simultânea. A implementação é por instância, sem flag global que torne todos transparentes.

## Verificações, vídeo e limites

`node tools/test-stonekeep-wardrobe-v02.cjs` executou a combinação completa: cinco casos, capturas OFF/ON, geometria/contorno/retorno, interseção/ordenação, bordas, independência, memória/reentrada e isolamento. O teste anterior e suas evidências permanecem como histórico em `974e971`/doc/evidencias/stonekeep-wardrobe-prototipo; o runner antigo recusa esta revisão para não sobrescrever suas evidências.

- **15 fixtures sobre as bases**: hidratação sem duplicação, recuperação por passo legal para piso conectado à chegada. Os destinos são os mesmos de V01, incluindo recuperação ao norte no caso48,23.
- **55 objetos ativos**, incluindo 32 TABLE1 e 5 TABLE3, mantiveram frame, offset e contratos; arquivos funcionais/Fang Lair continuam iguais à base. Não é suíte completa de campanha.
- Save normal e makeSaveContents normais recusados; Guardar/Carregar só em RAM, armazenamento local/IndexedDB controlado preservados. A fixture normal anterior ao laboratório voltou sem perda e sem objetos técnicos. Descarte ao título conferido, incluindo ganho artificial 123 ouro aplicado somente para verificar o descarte.
- Estado visual: Game_Event.opacity 255 antes/depois do save RAM; sem campos transitórios no JsonEx de inspeção. Carregar reavalia o contexto, troca de caso restaura sprites anteriores, reentrada sem sobreposição começa normal e saída ao título restaura255.
- A primeira tentativa do novo teste foi interrompida ao chamar a API normal makeSaveContents dentro do laboratório: o bloqueio existente funcionou. Corrigida apenas a verificação para inspeção JsonEx em RAM e teste do mecanismo RAM real. Nenhuma proteção foi removida; execução final completa aprovada para medição/isolamento. Registro temporário em `tmp/stonekeep-wardrobe-v02/attempt1-failure.json`.
- [Vídeo](evidencias/stonekeep-wardrobe-v02/ativacao-restauracao.webm): **22,20s codificados**, 816×624, WebM/VP9, sem áudio. Mostra OFF/ON, contorno normal, restauração a leste/sul, reativação ao norte e restauração fora da extensão. Comandos nativos concluídos pelo update/render normal; não altera FPS, velocidade ou tempo do jogo. `wallClockMs` no resultado inclui controle/captura/leitura de metadados e não é duração codificada. Chrome decodificou o arquivo e foram inspecionados quadros extraídos; [metadados](evidencias/stonekeep-wardrobe-v02/media-verificacao.json).

Verificações técnicas não aprovam o encaixe dos nichos ou a estética/legibilidade final do efeito. Testes manuais do responsável seguem adiados; não foram usados saves históricos reais ou pessoais. Sem erros de carregamento ou recursos faltantes na execução final. Não houve reconstrução de mapas ativos.

## Acesso e retenção

Reutilizada **a mesma worktree**: `D:\RPG Maker MV\Projects\Arena-worktrees\m02-stonekeep-wardrobe-prototipo`, agora na branch de revisão. A versão anterior continua no remoto/commit 974e971 e em suas evidências preservadas; não há segundo checkout por teste.

    node tools/serve-stonekeep-object.cjs

Ou usar o Node do ambiente:

    & 'C:\Users\hplea\.cache\codex-runtimes\codex-primary-runtime\dependencies\node\bin\node.exe' tools/serve-stonekeep-object.cjs

Abrir **http://127.0.0.1:8783/** em perfil descartável, pelo título → **Testes / Debug → Campanha e mapas → Stonekeep · WARDROBE / protótipo RAM**. A barra oferece os mesmos casos/inspeções e **Transparência ON/OFF** para comparação. Controles de RAM e Título permanecem iguais. A chegada no controle aberto é ao norte; com efeito desligado o personagem fica oculto. Inspeção de lado isolado não representa caminho demonstrado.

Se uma instância técnica anterior estiver aberta, reiniciar somente essa instância para carregar o contrato novo. `OBJECT_PROTO_PORT` permite outra porta. O teste encerrou seu servidor/browser/contextos; não ocupa o servidor canônico ou outros protótipos.

Evidências finais em doc/evidencias/stonekeep-wardrobe-v02; pranchas por `python tools/review-wardrobe-v02-captures.py`. PNG aprovado nunca é reexportado. Referências/caches canônicos somente lidos. Temporários em tmp/stonekeep-wardrobe-v02: registro da tentativa incompleta e quadros/metadados de inspeção do vídeo, retidos até avaliação/decisão. Checkpoints parciais redundantes são retirados pelo runner após sucesso. **Manter esta worktree pendente**, sem limpeza geral ou retirada de outras referências.

Nenhum WARDROBE foi distribuído. Main/develop, Map015, contratos ativos, pixels aprovados, TABLE1/TABLE3, MQ02, chave/fechaduras/Forçar, loot, recompensas, saves e demais conteúdos permanecem intactos. Propostas visuais/seleção mundial separadas, Claude pausado. Pages continua `mq02-test-42bd59e`, fonte `42bd59eeae94b13a634d9976557a75d0b357252f`. Sem geração de arte, Pages, tag/release, fechamento de Stonekeep/M02 ou início de outra tarefa.
