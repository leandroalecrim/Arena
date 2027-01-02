# M02-04 — seleção residual após TEXT3

## Estado vigente — TEXT4 aprovado em MIF(56,40)

Base develop `fd545f629fac4d16a47afb5c943dabc93a24efbd`, feature `feature/m02-stonekeep-text4`. Aprovação explícita do responsável: tradução histórica e contrato independente de porta/coleta/progressão. Evento978, Map015(102,123), um ponto invisível por entrada legítima, repetível somente após sair/voltar. Sem persistência, self-switch, flag, recibo, ação por botão, placa física, som, recompensa, destino ou mudança de diário. Não é ordem atual ao jogador nem rota obrigatória. Gatilho/frequência são adaptações aprovadas; não observados no original.

[Texto aprovado/cadastro](mapas/STONEKEEP_TEXT4_M02.json): quatro linhas preservando integralmente a citação. Reuso do gerador/consumidor nativo de TEXT0/TEXT2/TEXT3, sem alteração do runtime JavaScript; TEXT1 continua uma vez/save. Porta153–161, encontro344, todas as camadas e978slots anteriores preservados. As outras oito referências TEXT4 não foram portadas. Restam25textos +24sons sem port nominal;180encontros,70portas,22tesouros,seis refúgios e90adereços mantidos.

[Origem](evidencias/m02-stonekeep-text4/origem.json), [reconstrução](evidencias/m02-stonekeep-text4/reconstrucao.json), [relatórios por fase](evidencias/m02-stonekeep-text4/checks.json) e [verificador](evidencias/m02-stonekeep-text4/verifier.json). Comandos: `ARENA_TEXT_INDEX=4 node tools/test-stonekeep-text0.cjs`; `node tools/check-stonekeep-text2-plan.cjs --text-index 4 --ref fd545f6 --cache-root "D:/RPG Maker MV/Projects/Arena/tmp" --json`; `node tools/verify-delivery.cjs --base fd545f6 --delivery HEAD --contract tools/delivery-contracts/m02-stonekeep-text4-implementacao.json --format text`.

O primeiro processo foi encerrado pelo ambiente sem relatório final; não foi contado como aprovação. O mesmo runner recebeu `ARENA_TEST_PHASE=entries|lifecycle|states|regressions` para execução curta e evidência independente, sem retirar asserções. O padrão `all` permanece disponível. Nesta entrega devem passar as quatro fases; os caminhos dos relatórios constam no resumo de checks. Não se criam cópias do projeto por caso.

Estados representativos preparados tecnicamente: porta próxima fechada/MQ02=40/sem coleta versus aberta/MQ02=100/recibos829–830 pela API existente. Snapshots são comparados depois da preparação, não contra o estado de quest anterior. Entradas são por teclado/motor nativo; posicionamento/quest/recibos/porta são fixtures. Não demonstra todas as combinações nem percurso de campanha. Regressões focais de TEXT0/2/3 repetíveis e TEXT1 uma vez/save no mesmo runner; históricos completos não repetidos. Sem saves pessoais, emulador, bateria ampla ou inferência de aprovação manual.

Uma worktree, servidor/contexto Chrome efêmeros; somente evidências selecionadas versionadas, sem cópias completas por caso ou caches novos. Aplicar retenção do checkout integrado após publicação/auditoria. Próximo recorte recomendado, não iniciado: comparar referência e asset ativo de NFOUNT1D em MIF(39,30), delimitando reuso/protótipo antes de distribuir ou gerar arte. Não continuar a sequência TEXT automaticamente. Pages `mq02-test-42bd59e` congelado; propostas/seleção mundial separadas; WARDROBE/nichos pendentes; testes manuais integrados e M02-BAL adiados. Sem deploy/tag/release ou fechamento de marco.

## Histórico anterior à aprovação de TEXT4

A seleção/contratos propostos abaixo pertencem à base anterior; a situação atual desta referência é a registrada acima.


Base develop **`c9a59dbda5f410edd6157e3f2eb23ab87669150a`**, main correspondente `faac964`; feature `feature/m02-stonekeep-selecao-residual`. Escopo prévio fixado em `63d0ddf`. Somente seleção/conferência/delimitação, sem implementação, reserva de IDs, reconstrução, navegador ou produção de arte.

## Estado efetivamente conferido

`ArenaStonekeepWhole.environmentTexts` contém somente TEXT1(20,42)/974, TEXT0(30,42)/975, TEXT2(63,70)/976 e TEXT3(36,51)/977. TEXT8 está adaptado pela chave, fora desse array. Restam **26 referências de texto +24 de som**, não26 novos textos distintos: três TEXT2, cinco TEXT3, nove TEXT4, sete TEXT5, uma TEXT6 e uma TEXT7. As demais ocorrências de TEXT2/TEXT3 não herdaram implementação ou aprovação.

Cadastro de adereços:90/194, logo104sem representação específica. Implementação ausente não se confunde com bagagem/tesouro já adaptados, candidato aguardando avaliação ou testes manuais/balanceamento adiados. Fontes: [revisão residual](STONEKEEP_OBJETOS_RESIDUAIS_M02.md), [inventário](evidencias/m02-stonekeep-cobertura/inventario.json), [índice](evidencias/stonekeep-revisao-residual/revisao.json), cadastros e blobs Git da base. Registros antigos com outras contagens permanecem históricos.

## Comparação de cinco pendências

| Pendência | Estado e utilidade em M02 | Dependência/custo | Recomendação |
| --- | --- | --- | --- |
| Aviso TEXT4, uma referência em MIF(56,40) | Texto ausente; contexto da queda da corte e deslocamento dos sobreviventes. Acrescenta informação diferente dos textos portados | Tradução/ativação precisam de aprovação; fonte e mecanismo de mensagem existentes, sem asset ou nova mecânica | **Selecionada**, delimitar somente esta referência |
| Outras3TEXT2 e5TEXT3 | Ausências reais, não cobertas pelos exemplares entregues; repetem informação já disponível em outro ponto | Conferência individual/encaixe/ativação, inclusive objetos coincidentes; contratos não herdados | Menor ganho informativo que o aviso escolhido; não portar em lote |
| NFOUNT1D.DFA,1ocorrência | MIF(39,30)→Map015(153,93); representação específica ausente em Stonekeep | `img/characters/!$Arena_Rihad_Fountain_Reuse_V01.png` ativo e ligado ao recurso em `ArenaScenery`; reuso em Stonekeep ainda exige comparação/escala/base/encaixe. Avaliação manual de Rihad adiada não é aprovação transferível nem bloqueio automático de uma futura conferência técnica | Oportunidade concreta de reuso, antes de gerar arte; não distribuída nesta tarefa |
| NCOLUMN1.IMG,8ocorrências | Família reutilizável ainda sem vínculo específico; exemplo MIF(37,8)→(159,27), demais posições na revisão existente | Comparar referência/candidatos e, se necessário, uma primeira amostra. A coluna pendente de Hammerfell não conta como conteúdo aprovado para Stonekeep | Oportunidade de asset necessário, sem geração; escopo/arte/contrato ainda não definidos |
| WARDROBE,14ocorrências | Imagem/proporções e transparência aprovadas; distribuição ausente | Contrato físico dos nichos pendente. Não equivale a imagem ausente nem a trabalho desbloqueado | Preservar proposta; não reabrir os nichos |

A escolha não decorre de ser o próximo índice: foram comparados novidade informativa, reutilização técnica, dependência visual e risco de circulação. Não há defeito comprovado da campanha exigindo nova arte entre os candidatos acima. O aviso acrescenta contexto de exploração de baixo alcance, **não é requisito para concluir a quest nem prova de uma nova rota jogável**. Travessias bloqueadas, Servo de Tharn, M03, variantes e M02-BAL ficam fora da seleção.

## Delimitação selecionada: TEXT4 em MIF(56,40)

**Dado direto:** primeiro nível de `39699021.MIF`, TRIG `(56,40,4,255)`, ordinal12zero-based; `STKEEP1.INF`, bloco TEXT4:

> An old faded sign reads "The king and palace are lost. We, the last survivors of the court of Stonekeep, are heading south through the goblins' caves."

MIF original com hash herdado `4eb604e21b1b73c3fa85c1a544588d6a847a9cff496c4efab9f1b313b8b7d45b`. Caches existentes reutilizados somente para leitura, sem nova extração: JSON MIF SHA-256 `1e8a4501963e8060e4ec770b5f3f35b878c2a5290f94de99cd2eece9e2c32c74`; INF decodificado `22650b76e46bf5b9381d99a2c8ca79e52a5dba11014ee70cf3db510bb4606b29`. Identidade confrontada com a proveniência de TEXT1; isso não herda seu comportamento.

Projeção: `x=3+3×(89−56)=102`, `y=3+3×40=123`. MAP1=0, FLOR=512; nenhum evento em(102,123) nem TEXT4 no cadastro ambiental. Porta próxima MIF(56,39), centro(102,120), sem LOCK, footprint `[101,119,3,3]`, eventos153–161; a linhaY122 fica entre a borda da porta e o ponto. Encontro344 em(96,117). Não há adereço inventariado até2MIF por eixo. A proximidade não comprova acionamento pela porta ou encontro. Vizinhança e flags imediatas estão no [relatório](evidencias/stonekeep-selecao-residual/consulta.json), como análise estática, não travessia executada ou física original observada.

Outras referências ao mesmo texto, apenas contexto: MIF(65,63),(39,67),(27,58),(66,71),(12,49),(8,22),(17,13),(26,20). Nenhuma recebeu conferência de encaixe ou proposta individual nesta entrega.

**Interpretação:** inscrição antiga citada pela narração, sobre sobreviventes que afirmavam seguir ao sul. O conteúdo comprova a menção à placa e sua fala, mas não fornece por si só um flat/asset físico, data do aviso, posição atual dos sobreviventes, destino acessível, gatilho de leitura ou estado de quest. Sul mantém o eixoY crescente na projeção; isso não demonstra percurso, passagem livre ou saída implementada.

**Equivalência:** a consulta leu178blobs de dados/JavaScript, com caminhos, strings e candidatos registrados. A instrução de Ria em `ArenaNarrative.json /sections/10/text` orienta oeste/sul para o Shift Gate da prisão imperial: outra dungeon, momento e finalidade, sem sobreviventes da corte. A oferta em `ArenaCourt.json` contextualiza goblins/pergaminho/Stonekeep, mas não substitui a inscrição local sobre rei/palácio e sobreviventes. TEXT0/1/2/3 têm outras mensagens e coordenadas. A porta153–161 usa o mecanismo de abertura, não uma leitura desse aviso; o encontro344 não é informante. Não foi encontrado equivalente na cadeia e dados conferidos. Ausência lexical **não prova inexistência semântica universal**, inclusive de texto construído dinamicamente ou fora desse universo.

## Menor contrato proposto — ainda sem aprovação

Classificação **c) ausente e implementável como mensagem ambiental**, sob decisões explícitas abaixo. Tradução proposta: **“Uma placa antiga e desbotada diz: ‘O rei e o palácio estão perdidos. Nós, os últimos sobreviventes da corte de Stonekeep, seguimos para o sul pelas cavernas dos goblins.’”** Preservar a citação histórica: não substituir por uma ordem atual ao jogador.

Um evento invisível em Map015(102,123), sem mover origem ou expandir para3×3. Propor entrada legítima por movimento, uma exibição por entrada e nova leitura apenas após sair/voltar; sem persistência, self-switch, flag ou recibo. Carga/hidratação/transferência direta não contam como entrada, e ação/permanência/fechamento da janela não repetem. **Tradução, gatilho, frequência, ausência de persistência e independência de porta/coleta/progressão precisam de aprovação própria.** Não são determinados pelo TRIG nem herdados dos contratos anteriores.

Não gerar/cadastrar placa física, som, recompensa, destino, marcador, passagem, sobreviventes, objetivo ou mudança de diário. Não vincular abertura da porta ou derrota do encontro ao texto. Uma futura tarefa autorizada usaria cadastro/gerador oficiais e verificaria ID livre na base vigente; **nenhum ID reservado aqui**.

Critérios futuros: fonte/projeção/vínculo únicos; entradas reais nos sentidos acessíveis; permanência/ação sem disparo; saída/reentrada; carga/hidratação/transferência sem popup; estados de porta/coleta/quest preparados em fixtures sem atribuir à mensagem mudanças da preparação; preservação da porta/encontro e dos contratos TEXT0/1/2/3, margens/tradução; duas reconstruções estáveis e diff localizado. Nada disso foi implementado/executado nesta seleção.

## Automação e entrega documental

Reutilizado `check-stonekeep-text2-plan.cjs`, com extensão pequena `--text-index 4`, padrão local(56,40), mesma leitura/hash de caches, TRIG/inventário, projeção e GitReader. Sem novo cadastro ou outro script quase idêntico. Estados integrados continuam limitados ao contrato já suportado de TEXT2; leituras históricas de TEXT2/TEXT3 devem preservar exatamente os relatórios anteriores. A automação evita recontagem/projeção manual das9referências e inspeção repetida de arquivos; não escolhe prioridade, equivalência semântica ou aprovação.

```powershell
node tools/check-stonekeep-text2-plan.cjs --text-index 4 --original 56,40 --ref c9a59dbda5f410edd6157e3f2eb23ab87669150a --cache-root "D:/RPG Maker MV/Projects/Arena/tmp"
# Acrescentar --json para evidência completa; somente stdout por padrão.
node tools/verify-delivery.cjs --root . --base c9a59dbda5f410edd6157e3f2eb23ab87669150a --delivery HEAD --contract tools/delivery-contracts/m02-stonekeep-selecao-residual.json --format text
```

[Conferências/compatibilidade](evidencias/stonekeep-selecao-residual/checks.json) e [verificador](evidencias/stonekeep-selecao-residual/verifier.json). Nenhum navegador, save pessoal, emulador, geração de mapas/arte, extração ou pesquisa alheia. Dados, runtime, assets, geradores e propostas protegidos pelo contrato prévio. Uma worktree seletiva, sem caches novos ou cópias por teste; relatórios versionados, retirada do checkout após integração/publicação e auditoria de retenção.

**Próximo passo:** avaliar a tradução e esse contrato localizado; só então autorizar implementação. Não iniciar outra referência ou asset por associação. Pages permanece `mq02-test-42bd59e`, fonte `42bd59eeae94b13a634d9976557a75d0b357252f`; sem deploy/tag/release. Propostas/seleção mundial separadas, WARDROBE sem distribuição/nichos pendentes; testes manuais integrados e M02-BAL adiados. Nenhum fechamento de Stonekeep/M02.
