# Stonekeep — delimitação de TEXT3 em MIF(36,51)

## Implementação vigente — TEXT3 aprovado

Base develop `b4341bf5f1e54b6ff62a1516a7f71710aaa14bb4`, feature `feature/m02-stonekeep-text3`. O responsável aprovou tradução e contrato, inclusive independência de porta, coleta e progressão. Evento977 em Map015(162,156), MIF(36,51), mensagem invisível por movimento; repete somente após sair/voltar, sem persistência/self-switch/quest/recibo. Load/hidratação/transferência direta e ação sobre o chão não são entradas. Tradução: “Esta sala e outras próximas já foram escritórios, mas os saques e a deterioração deixaram apenas suas estruturas...” em três linhas no sistema existente. Gatilho/frequência são adaptações aprovadas, não observação original.

As outras cinco referências não foram portadas. Nenhuma mudança em portas207–215, goblin253, loot, progressão, geometria ou runtime JavaScript. TEXT0/TEXT2 conservam repetição por entrada e TEXT1 permanece uma vez/save. Totais:180encontros,70portas,22tesouros,seis refúgios,90adereços; restam26textos +24sons sem port nominal. [Cadastro](mapas/STONEKEEP_TEXT3_M02.json), [reconstruções](evidencias/m02-stonekeep-text3/reconstrucao.json), [runner](evidencias/m02-stonekeep-text3/text3/resultado.json), [verificador](evidencias/m02-stonekeep-text3/verifier.json).

Automação: `ARENA_TEXT_INDEX=3 node tools/test-stonekeep-text0.cjs` reutiliza o runner; posicionamento/estados são fixtures, entradas são teclado/movimento nativo. Porta fechada/MQ02=40/sem coleta versus aberta/MQ02=100/recibos829–830 preparados pela API existente, snapshots comparados **após** a preparação; não é percurso legítimo completo nem prova de todos os estados possíveis. Regressões focais TEXT0/TEXT2 e leitura única TEXT1 no mesmo runner; não executados os runners históricos completos, emulador, saves pessoais ou bateria da campanha. A digitação visual é acelerada somente no runner, sem mudar conteúdo ou critérios de entrada/permanência. Contrato prévio `tools/delivery-contracts/m02-stonekeep-text3-implementacao.json`, base explícita acima; o runner/reconstrução comparam integralmente o prefixo977 e demais campos do mapa/configuração.

Próximo recorte recomendado, não iniciado: selecionar uma única pendência residual de M02-04 antes de autorizar novo texto; não portar as cinco referências por associação. Pages `mq02-test-42bd59e` congelado; propostas/seleção mundial separadas, WARDROBE sem distribuição/nichos pendentes. Testes manuais integrados e M02-BAL adiados; sem tag/release/deploy ou fechamento de marco.

## Histórico anterior à aprovação deste contrato

Os registros abaixo preservam a delimitação e as propostas de sua base anterior; a situação vigente desta referência é a descrita acima.


Base develop **`c248b89cc951eaf3a5470d0dd13a7c2eb7627b0a`**, branch `feature/m02-stonekeep-text3-delimitacao`. Somente documentação/consulta: sem evento ou ID reservado, reconstrução, execução do jogo ou alteração funcional. O contrato de escopo foi fixado antes das alterações em `2bac6cc`.

## Origem e natureza

Fonte: primeiro nível de `39699021.MIF`, registro TRIG `(36,51,3,255)`, bloco `*TEXT 3` de `STKEEP1.INF` decodificado, linhas429–435. O ordinal do registro TRIG é6, zero-based; **o índice do texto é3**, não6. Conteúdo integral:

> This room, and others nearby, were offices at one time, but looting and decay have left them mere shells...

| Identidade | SHA-256 |
| --- | --- |
| MIF original, proveniência herdada | `4eb604e21b1b73c3fa85c1a544588d6a847a9cff496c4efab9f1b313b8b7d45b` |
| Cache MIF existente, relido | `1e8a4501963e8060e4ec770b5f3f35b878c2a5290f94de99cd2eece9e2c32c74` |
| INF decodificado existente, relido | `22650b76e46bf5b9381d99a2c8ca79e52a5dba11014ee70cf3db510bb4606b29` |

Os caches `Arena/tmp/m02-objects/39699021.MIF-1.json` e `STKEEP1.INF` foram reutilizados somente para leitura, sem nova extração ou distribuição. A identidade foi confrontada com a proveniência compartilhada de [TEXT1](mapas/STONEKEEP_TEXT1_M02.json), o [inventário original](evidencias/m02-stonekeep-cobertura/inventario.json) e o [índice residual](evidencias/stonekeep-revisao-residual/revisao.json). Não se herdou comportamento desses textos. MIF é hash histórico; esta conferência rehashou os caches, não fez nova decodificação independente do original.

**Dado direto:** o texto afirma uma antiga função de escritórios para esta sala e outras próximas, seguida de saques/deterioração. Não é apenas um nome de área, não menciona recipiente/objeto de coleta, não contém comando como `+2` e tem campo de som255. **Interpretação:** descrição ambiental com informação narrativa sobre o passado local; “mere shells” descreve estruturas remanescentes, não determina ausência absoluta de móveis atuais. Não autoriza construir repartições, acrescentar placa, documentos, tesouro, som ou objetivos.

**Não demonstrado:** momento/direção/raio de apresentação, interação manual, repetição, persistência, ligação com uma porta, vitória em encontro, coleta ou etapa de MQ02. Não houve observação DOS, navegador ou emulador. Presença de TRIG e piso não basta para atribuir um mecanismo de ativação original.

## Referências e contexto local

Projeção vigente: `x=3+3×(89−36)=162`, `y=3+3×51=156`, escala3 e espelhamento emX. Os campos históricos `proposedLocalMV` dos recortes antigos não substituem o contrato do mapa integral.

| MIF | Map015 | Escopo desta entrega |
| --- | --- | --- |
| **(36,51)** | **(162,156)** | Única referência delimitada para proposta |
| (35,56) | (165,171) | Mesmo TEXT3/som255; contexto, sem proposta individual |
| (32,50) | (174,153) | Mesmo índice; não validar colocação por associação |
| (45,50) | (135,153) | Mesmo índice; contexto apenas |
| (43,52) | (141,159) | Mesmo índice; contexto apenas |
| (42,57) | (144,174) | Mesmo índice; contexto apenas |

No ponto selecionado, MAP1=0 e FLOR=512 (`0x0200`). Map015 tem região4 no ponto e nos oito vizinhos; nenhum evento coincide com(162,156). A leitura estática das flags permite aproximações cardinais imediatas; **não é travessia executada nem prova de acesso desde a entrada**, de portas abertas ou da física original. Não foram investigadas outras rotas/volumes.

| Elemento conferido | Vínculo atual e limite |
| --- | --- |
| Porta próxima | MIF(37,51), centro(159,156), `stonekeep.a2b2.door.mif37.51`, eventos207–215; footprint `[158,155,3,3]`, sem LOCK. A borda leste termina emX160; X161 fica entre ela e o texto. Não há vínculo de texto comprovado |
| Encontro próximo | Goblin MIF(38,52) → (156,159), evento253, `stonekeep.b2.enemy.mif38.52`, enemy/troop2. Não é NPC informante ou condição demonstrada da frase |
| Objetos/fontes no entorno | Nenhum adereço ou fonte opcional inventariado a até2células MIF em cada eixo do ponto. Isso não afirma que toda a sala ou outras referências estejam vazias |

A consulta registra eventos em raio quadrado de6tiles, portas até7tiles e objetos até2MIF, além da vizinhança3×3. Esses limites são explícitos para não transformar uma consulta local em auditoria integral. [Relatório de origem, vínculos, terreno e busca](evidencias/stonekeep-text3-delimitacao/consulta.json).

## Comparação com conteúdo existente

| Candidato conferido | Posição/condição/finalidade | Conclusão |
| --- | --- | --- |
| `data/ArenaCourt.json`, `/offer/2`; `Arena_Court.js` | Oferta da rainha em Map011, evento2, campanha/MQ02 etapa30, interação válida próxima e fora de combate/transferência. Chama Stonekeep de fortaleza antiga e arruinada, para pedir o pergaminho | Contexto geral de Rihad, não identifica os antigos escritórios no ponto local nem substitui a descrição |
| `ArenaQuestJournal.json`, MQ02/`fang-staff-piece` | Objetivo `fangStaffPieceRecovered`, revelação90/conclusão100: fragmento na sala além da porta, em Fang Lair | Outro lugar, momento e finalidade. “Sala” não estabelece equivalência |
| `ArenaStonekeepWhole.points` | Rótulos técnicos “B1 · salas e portas”(57,162) e “C1 norte · sala do esqueleto”(63,213) | Outros pontos e identificação técnica, sem a história dos escritórios |
| Porta207–215 e consumidor | `tools/stonekeep-door-components.cjs` → `ArenaDungeon.toggleDoor(...)`, em `js/plugins/Arena_Dungeon.js:24`; alterna abertura, respeita transição/ocupação e self-switches próprios | Não exibe TEXT3 nem narrativa equivalente. A abertura/estado da porta não é gatilho textual comprovado |
| Encontro253 | Página chama `ArenaEncounters.start('stonekeep.b2.enemy.mif38.52')`; cadastro de patrulha/combate | Presença de goblin não fornece essa descrição nem demonstra dependência de vitória |
| TEXT0/975, TEXT1/974, TEXT2/976 | Respectivamente identificação das prisões, cheiro da área alagada e estado de baú, em outros pontos | Conteúdo/função diferentes. Seus contratos de repetição/persistência não são automaticamente aplicáveis |

Foram lidos178blobs JSON/JavaScript de `data/` e `js/` (110106strings/linhas, incluindo arquivos não ativos), com caminhos e pointers/linhas registrados. Nenhuma frase original integral foi encontrada; a triagem temática encontrou a descrição geral da corte. A cadeia local, o registro ativo de plugins e os candidatos acima foram revisados por contexto. **A classificação não decorre apenas da busca textual:** não se afirma ausência semântica universal, inclusive de textos construídos dinamicamente ou fora dos consumidores conferidos.

Histórico focal: a porta consta da ampliação A2/B2 `d82d9a3`, em `doc/mapas/STONEKEEP_A2_B2_M02.json`; o consumidor é apenas de porta. TEXT1 entrou em `a6514ad`, TEXT0 em `2c1e6fd` e a referência autorizada de TEXT2 em `95c58e3`. O inventário residual registra seis TEXT3 sem port nominal; o cadastro atual tem apenas TEXT1/TEXT0/TEXT2 ambientais. Não foi encontrada implementação posterior de TEXT3 nessa base. Histórico e rótulos técnicos não são novos diálogos em execução.

## Classificação e menor contrato proposto

**c) Ausente e implementável como descrição ambiental localizada**, sob aprovação do contrato abaixo. Não é ausência de porta, encontro, objeto ou recompensa. Não foi demonstrada dependência funcional que obrigue pesquisa ampla; as escolhas de ativação continuam sendo adaptações propostas, não comportamento original confirmado.

| Campo | Proposta para uma futura tarefa autorizada |
| --- | --- |
| Tradução | “Esta sala e outras próximas já foram escritórios, mas os saques e a deterioração deixaram apenas suas estruturas...” |
| Local | Um evento invisível em Map015(162,156), preservando MIF(36,51), sem deslocamento, objeto físico ou expansão3×3 |
| Gatilho | Entrada legítima por movimento, não ação/clique, abertura de porta, coleta ou derrota. **Adaptação a aprovar**: oferece contexto no local de origem sem atribuí-lo a um objeto presumido |
| Frequência | Uma exibição por entrada, nova exibição somente após sair e voltar. Sem repetição parado/ao fechar janela/por updates. **Escolha proposta própria**, pois a descrição contextual pode ser revisitada e não representa concessão única; não deriva dos contratos anteriores |
| Persistência | Nenhuma; sem self-switch de leitura, flag, recibo ou mudança de save. Load, hidratação e transferência direta sobre o ponto não contam como movimento. **Adaptação proposta**, não regra DOS demonstrada |
| Porta, coleta, encontro e quest | Sem condição adicional ou vínculo exclusivo. Disponível mesmo após coletar fontes, vencer encontros ou mudar etapa; abertura de porta não lê/marca texto. A circulação continua subordinada às colisões/portas existentes. **Independência proposta precisa de aprovação**, não se presume a partir de TEXT2 |
| Efeitos e ID | Sem imagem, placa, colisão, som, interação manual, recompensa ou efeito de quest. **Nenhum ID reservado**; verificar base/IDs somente se a implementação for autorizada |

Critérios futuros: origem/projeção e vínculo únicos; entradas reais nos sentidos acessíveis; permanência/fechamento sem repetição; saída/retorno; load/hidratação/transferência sem popup; ausência de acionamento por botão ou pela porta; independência de coleta/encontro/progressão conforme decisão; preservação da porta207–215, encontro253, TEXT0/TEXT1/TEXT2 e recursos/quest; margens/legibilidade e reconstrução determinística. **Não foram executados nesta entrega documental.**

Próximo passo recomendado: avaliar esta tradução e o contrato, especialmente repetição e independência de porta/coleta/progressão. Só depois autorizar implementação desta referência. Não iniciar as outras cinco referências, novos assets ou investigação bloqueada. Esta delimitação não encerra M02-04/Stonekeep/M02.

## Automação, verificações e limites

Reutilizado [check-stonekeep-text2-plan.cjs](../tools/check-stonekeep-text2-plan.cjs), acrescentando `--text-index 3` e seleção padrão(36,51). Compartilha leitura/hashes do cache, TRIG/inventários, projeção, GitReader e busca de strings; não cria outro inventário. TEXT2 é o padrão anterior, com interface e resultados preservados nos modos `planned` e `integrated`. [Compatibilidade](evidencias/stonekeep-text3-delimitacao/compatibilidade.json). Interpretação semântica e proposta de design continuam revisão humana, sem inferência automática de aprovação.

```powershell
node tools/check-stonekeep-text2-plan.cjs --text-index 3 --original 36,51 --ref c248b89cc951eaf3a5470d0dd13a7c2eb7627b0a --cache-root "D:/RPG Maker MV/Projects/Arena/tmp"
# Acrescentar --json para evidência estruturada; --root permite outro checkout.
node tools/verify-delivery.cjs --root . --base c248b89cc951eaf3a5470d0dd13a7c2eb7627b0a --delivery HEAD --contract tools/delivery-contracts/m02-stonekeep-text3-delimitacao.json --format text
```

Consulta somente leitura, stdout por padrão, sem rede, reconstrução ou execução de código dos blobs avaliados. Contrato prévio com allowlist exata: três documentos, este auxiliar e evidências/contrato da entrega; dados, runtime, assets, geradores e propostas preservados. [Conferências](evidencias/stonekeep-text3-delimitacao/checks.json) e [verificador](evidencias/stonekeep-text3-delimitacao/verifier.json). As verificações estáticas não substituem movimento, teste manual ou interpretação validada do executável original.

Nenhuma mudança em mapas/eventos/regiões/flags, geradores, runtime, assets, saves ou recompensas. Totais mantidos:180encontros,70portas,22tesouros,seis refúgios,90adereços; chave/cincofechaduras/Forçar,pergaminho e MQ02 preservados. Permanecem27textos +24sons sem port nominal. Pages congelado em `mq02-test-42bd59e`, fonte `42bd59eeae94b13a634d9976557a75d0b357252f`; sem deploy/tag/release. Propostas e seleção mundial separadas, WARDROBE sem distribuição/nichos pendentes, testes manuais integrados e M02-BAL adiados. Uma worktree seletiva e caches reaproveitados; saídas são apenas relatórios versionados. Retirar a worktree integrada somente após auditoria de retenção, preservando referências/propostas.
