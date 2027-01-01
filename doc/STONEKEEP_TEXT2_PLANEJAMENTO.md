# Stonekeep — delimitação de TEXT2 em MIF(63,70)

## Estado vigente — contrato aprovado e implementação localizada

O responsável aprovou explicitamente o contrato de TEXT2 em MIF(63,70), **inclusive sua apresentação após a coleta dos baús829/830**. A aprovação não se estende às outras três referências. Base develop `a6c3102b38fd8a0154da890ad44309e1017daf01`, feature `feature/m02-stonekeep-text2`; escopo prévio em `tools/delivery-contracts/m02-stonekeep-text2-implementacao.json`, fixado antes das alterações no commit `865ea35`.

[Cadastro aprovado](mapas/STONEKEEP_TEXT2_M02.json): evento **976**, Map015 **(81,213)**, nota `StonekeepAmbient:stonekeep.ambient.text2.mif63.70`. Tradução autorizada: **“O baú está mofado, como se tivesse sido submerso antes de ser trazido para cá.”** A hipótese continua expressa por “como se”; não afirma submersão passada como fato. A mensagem foi dividida em duas linhas apenas para apresentação, preservando integralmente o texto aprovado.

Uma página nativa invisível, prioridade0/through=true, gatilho1 por entrada legítima; apenas comandos101/401/401/0. Sem self-switch válido, flag, recibo, imagem, colisão, som, ação por botão, recompensa ou mudança de quest. Reutiliza a página de TEXT0 e a hidratação ambiental existente, sem mudar runtime JavaScript. Frequência e independência da coleta são **adaptações aprovadas**, não comportamento DOS observado. TEXT1/evento974 continua uma vez por save; TEXT0/evento975 continua repetível por entrada. Não há ligação exclusiva da frase com um baú.

[Reconstruções e preservação](evidencias/m02-stonekeep-text2/reconstrucao.json): o gerador oficial reproduziu os dez outputs da base antes da alteração; duas reconstruções posteriores idênticas, com somente evento976 e uma entrada `environmentTexts` novos. Os976slots anteriores e todos os campos/camadas do mapa foram preservados. Os outros oito outputs do gerador permanecem idênticos à base. Uma comparação inicial incluiu quatro inputs em CRLF do checkout; sua igualdade semântica/LF foi conferida antes de separar a lista correta de outputs, sem sobrescrever fontes para ajustar números.

[Resultado no navegador](evidencias/m02-stonekeep-text2/text2/resultado.json), [regressão de TEXT0/TEXT1 na mesma execução](evidencias/m02-stonekeep-text2/text2/resultado.json), [conferências e limites](evidencias/m02-stonekeep-text2/checks.json), [origem/vínculo integrado](evidencias/m02-stonekeep-text2/origem-integrada.json) e [verificador local](evidencias/m02-stonekeep-text2/verifier.json). Entradas e ações dos baús são executadas por teclado no motor nativo; posicionamento, preparação de quest e arrays de save antigos são fixtures técnicas, sem saves pessoais. Execução concluída:4direções por teclado,8exibições legítimas de TEXT2 e20observações de permanência (mínimo45atualizações nativas por observação). Os dois tesouros foram coletados por ação nativa; repetição de ação não mudou recursos/recibos e a chamada técnica duplicada foi recusada. TEXT2 voltou a aparecer antes/depois da coleta e depois da carga, sem afetar os recibos. TEXT0 repetiu na reentrada; TEXT1 preservou leitura única e self-switch A após save/load. Nenhum erro de página ou recurso ausente. Janela lógica816×624, viewports1080×850 e820×650, linhas546/532px para780px disponíveis, sem corte. Métricas de largura/altura da mensagem não equivalem a aprovação manual de apresentação. Não há execução do original nem percurso integral de campanha.

Automação reaproveitada: `tools/test-stonekeep-text0.cjs` agora aceita `ARENA_TEXT_INDEX=0|2`, com TEXT0 como padrão; o mesmo runner verifica movimento/permanência/load/hidratação/transferência, e o modo2 acrescenta coleta real dos dois baús, ausência de concessão duplicada, estado pós-coleta e regressão focal de TEXT0/TEXT1. O modo0 completo não foi repetido: sua preservação funcional foi coberta pela regressão nativa no mesmo modo2, além da igualdade de evento/cadastro. Nenhum runner completo foi duplicado; o runner anterior de TEXT1 permanece intacto. `check-stonekeep-text2-plan.cjs` recebeu `--state integrated`; o padrão `planned` sobre a base da delimitação continua reproduzindo os resultados antigos. Nada no verificador aprova automaticamente gameplay ou a interpretação do original.

```powershell
# Node e Playwright instalados devem estar disponíveis no ambiente; usar dependências existentes.
$env:ARENA_TEXT_INDEX='2'
node tools/test-stonekeep-text0.cjs
# Modo0 continua disponível; não foi reexecutado integralmente nesta entrega.
# TEXT0 recebeu entradas/reentrada reais na regressão do modo2 acima.
node tools/check-stonekeep-text2-plan.cjs --state integrated --ref HEAD --cache-root "D:/RPG Maker MV/Projects/Arena/tmp" --json
node tools/verify-delivery.cjs --root . --base a6c3102b38fd8a0154da890ad44309e1017daf01 --delivery HEAD --contract tools/delivery-contracts/m02-stonekeep-text2-implementacao.json --format text
node tools/verify-delivery.cjs --root . --base a6c3102b38fd8a0154da890ad44309e1017daf01 --delivery HEAD --contract tools/delivery-contracts/m02-stonekeep-text2-preservacao.json --format text
```

O schema do verificador limita cada array a1000entradas. A lista inicial de1032proteções de campos foi rejeitada como entrada inválida, antes de qualquer aprovação. As mesmas proteções foram separadas em contrato principal (56campos) e complemento `tools/delivery-contracts/m02-stonekeep-text2-preservacao.json` (976slots anteriores); o principal fixa o hash do complemento. Ambos precisam passar. Não foi removido critério ou alterado o limite da ferramenta. A allowlist foi ampliada apenas com o caminho explícito desse complemento, antes de criá-lo, sem derivação do diff final.

Os runners usam servidor localhost efêmero e Chrome/contexto descartável, slots31–34 apenas nessa origem isolada; saídas em `doc/evidencias/m02-stonekeep-text2/text0|text2`. Fecham navegador/servidor ao terminar. Sem duplicar caches, instalação ou dependências; caches originais reutilizados somente para leitura. As tentativas iniciais estão identificadas em [tentativas](evidencias/m02-stonekeep-text2/tentativas.json): uma asserção ainda fixa em TEXT0 e uma espera interrompida/inconclusiva. A execução final usou logs/timeouts explícitos e passou sem alterar o jogo ou os critérios. Relatórios/capturas necessários ficam versionados; a worktree integrada pode ser retirada após auditoria de retenção/publicação/consumidores. Não iniciar limpeza geral.

Cobertura ambiental:4referências portadas nominalmente (TEXT8/chave, TEXT1, TEXT0 e somente esta TEXT2); restam **27textos +24sons**,51referências. Não é novo tesouro ou adereço: mantidos180encontros,70portas,22tesouros,seis refúgios,90adereços,chave/cincofechaduras/Forçar,pergaminho/MQ02. Pages congelado em `mq02-test-42bd59e`, propostas/seleção mundial separadas, WARDROBE sem distribuição/nichos pendentes; testes manuais integrados e M02-BAL adiados. Nenhuma habilidade/pesquisa incorporada ou marco encerrado.

## Histórico — delimitação anterior à aprovação

As seções seguintes registram a etapa documental integrada em develop `a6c3102`/main `5e8fdf0`. “Proposto”, “ausente”, “sem evento” e ausência de testes referem-se àquela base; decisões e implementação vigentes estão acima. O texto inicialmente sugerido incluía “em água”; a tradução expressamente aprovada e aplicada nesta entrega é a registrada acima.


Base explícita: develop `98b73f5efe3ff30450520634836edf96ba125279`; branch `feature/m02-stonekeep-text2-delimitacao`. Entrega somente documental e de consulta. Nenhum evento/ID reservado, mapa reconstruído, consumidor alterado ou teste de campanha executado.

## Origem e conteúdo integral

`39699021.MIF`, primeiro nível, remete a `STKEEP1.INF`. Foram reutilizados os caches existentes em `Arena/tmp/m02-objects/`, somente para leitura, confrontando sua identidade com [a proveniência de TEXT1](mapas/STONEKEEP_TEXT1_M02.json), o [inventário](evidencias/m02-stonekeep-cobertura/inventario.json) e o [índice residual](evidencias/stonekeep-revisao-residual/revisao.json). Isso reutiliza a fonte compartilhada, não o comportamento de TEXT1.

| Dado direto | Valor |
| --- | --- |
| MIF SHA-256, herdado da extração anterior | `4eb604e21b1b73c3fa85c1a544588d6a847a9cff496c4efab9f1b313b8b7d45b` |
| Cache MIF relido e rehashado | `1e8a4501963e8060e4ec770b5f3f35b878c2a5290f94de99cd2eece9e2c32c74` |
| INF decodificado relido e rehashado | `22650b76e46bf5b9381d99a2c8ca79e52a5dba11014ee70cf3db510bb4606b29` |
| Registro selecionado | TRIG `(63,70,2,255)`: índice TEXT2, campo de som255 |
| Conteúdo | `The chest is moldy, as if it had been submerged in water before being brought here.` |
| Localização do bloco no INF decodificado | `*TEXT 2`, linhas421–427, antes de `*TEXT 3` |
| Célula original | MAP1=0; FLOR=512 (`0x0200`), sem flat de baú nessa célula |
| Projeção vigente | `x=3+3×(89−63)=81`; `y=3+3×70=213` → **Map015(81,213)** |
| Situação gerada | Nenhum evento no ponto; nenhum TEXT2 em `environmentTexts`; região4 no ponto e nos oito vizinhos imediatos |

As outras referências do mesmo índice são MIF(62,71), (35,62), (36,62). Foram conferidas mecanicamente para identificar o índice e evitar confundir quatro referências com quatro fontes de recompensa; **não foram delimitadas para implementação**. Som255 não autoriza acrescentar som.

O texto descreve o estado de um baú e sugere um passado: **“como se”** tivesse sido submerso. É uma descrição ambiental/narrativa local, não rótulo nominal de área como TEXT0, ordem de coleta, comando de item ou prova factual de inundação/transporte anterior. O bloco não fornece identificador do baú. A proximidade dos flats abaixo é contexto, não prova de alvo exclusivo ou regra de acionamento.

Não foram observados no executável original o gatilho, direção de entrada, frequência, persistência, interação manual, dependência de coleta nem apresentação após remoção do baú. Não se repetiu a investigação do emulador nem se executou o original. O hash MIF é proveniência herdada; a conferência atual não é nova decodificação independente.

## Equivalência conferida

| Representação ativa | Vínculo e condição | Equivalência e diferença |
| --- | --- | --- |
| Tesouro829, `MQ02.stonekeep.treasure.62.69` | CHESTC.IMG/flat17/ITEM7; MIF(62,69) → Map015(84,210); evento829 | Já representa uma fonte de loot. Não descreve mofo ou passado de submersão; não fica no ponto TRIG |
| Tesouro830, `MQ02.stonekeep.treasure.62.70` | CHESTO.IMG/flat18/ITEM8; MIF(62,70) → Map015(84,213); evento830 | Outra fonte já implementada, três tiles a leste do ponto. Sua proximidade não demonstra que seja o alvo de TEXT2 |
| TEXT1/evento974 | MIF(20,42) → Map015(210,129); entrada no tile, uma vez/save por adaptação | “O cheiro de mofo e decomposição / vem da masmorra alagada...” descreve ambiente sensorial diferente. A palavra mofo não substitui o estado particular do baú |
| TEXT0/evento975 | MIF(30,42) → Map015(180,129); entrada por movimento, repetível após sair/voltar, sem persistência | “As prisões” identifica outra área. Nem conteúdo, posição ou finalidade equivalem a TEXT2 |

**Cadeia dos tesouros:** `tools/stonekeep-provisions.cjs` registra as fontes originais no cadastro `data/ArenaStonekeepWhole.json`, e `data/Map015.json` chama `ArenaStonekeepWhole.collectTreasure(this)` nos eventos829/830. Página sem condições válidas, prioridade0, through=true, gatilho de ação0. O consumidor ativo em `js/plugins/Arena_StonekeepWhole.js:101` exige mapa correto, intérprete e evento válidos, distância≤1, ausência de transferência/combate/mensagem ocupada e ausência de recibo. Coleta pela tabela vigente, apaga o evento e mostra “Tesouro coletado.”, itens/ouro e eventual reserva. Setup/hidratação respeitam o recibo `container/<id>` e mantêm a remoção. Não há nessa cadeia leitura de TEXT2 ou descrição equivalente.

Essas fontes existem desde `cb27b03`; `8208e07` acrescentou os quatro tesouros de A3 sem substituir as fontes829/830. TEXT1 entrou em `a6514ad` e TEXT0 em `2c1e6fd`. O histórico explica por que coleta já entregue e mensagem ambiental não portada coexistem; não se trata de tesouro ausente. Não há evidência de momento narrativo de MQ02 que deva condicionar a frase.

A consulta leu **178 blobs Git JSON/JavaScript em `data/` e `js/`**, inclusive mapas, cadastros, diálogos/quests/diário, consumidores e registro de plugins. São110097 valores de string/linhas examinados, incluindo arquivos não ativos. Busca integral normalizada: zero ocorrências da frase original. A triagem por mofo/submersão trouxe TEXT1 e uma referência técnica a passagens submersas; a revisão contextual acima distingue suas funções. Foram inspecionados o gerador de provisões, o gerador ambiental, o consumidor e o registro ativo de plugins; o [relatório](evidencias/stonekeep-text2-delimitacao/consulta.json) registra o universo exato, pointers/linhas e resultados.

**Limite:** buscas lexicais não provam inexistência semântica universal. A conclusão vale para os consumidores, dados e cadeia efetivamente conferidos nessa base; não certifica toda possibilidade de texto construído dinamicamente, versões futuras ou comportamento DOS. Nenhuma mensagem foi alterada para produzir equivalência.

## Classificação e menor proposta

**c) Ausente e implementável, restrito à descrição ambiental.** A coleta dos baús já é atendida; não acrescentar recipiente, recompensa ou vínculo de coleta. O ponto fonte e o conteúdo são suficientes para propor um port literal localizado, **dependente de aprovação das adaptações abaixo**, sem declarar a pendência funcional resolvida. A associação a um baú específico permanece indeterminada.

| Campo | Contrato proposto, ainda não autorizado para implementação |
| --- | --- |
| Texto traduzido | “O baú está mofado, como se tivesse sido submerso em água antes de ser trazido para cá.” Preserva a comparação hipotética, sem confirmar evento passado |
| Localização | Um evento invisível em Map015(81,213), MIF(63,70), sem deslocamento ou expansão para os3×3tiles projetados |
| Gatilho | Entrada legítima por movimento no tile; não clique, botão de ação, aproximação do baú ou coleta. **Adaptação proposta**, não comprovada pelo TRIG isolado |
| Frequência | Uma apresentação por entrada; repetir só após sair/voltar. Permanência, fechar janela ou atualizações não repetem. **Escolha proposta própria:** descrição local revisitada sem estado de leitura, não uma nova concessão ou objetivo; não herança automática de TEXT0 |
| Persistência | Nenhuma; sem self-switch, flag de quest, recibo de leitura ou alteração de save. Load, hidratação e transferência direta sobre o ponto não contam como entrada. **Adaptação proposta**, diferente de TEXT1 |
| Estado de coleta | Não ligar automaticamente aos recibos829/830 nem escolher um alvo por proximidade. A proposta mantém a descrição independente da coleta e, por isso, pode ser lida depois de recolher os baús. **Essa consequência precisa de decisão explícita do responsável**. Se for exigida presença de baú, definir antes qual fonte/critério; não inventar OR entre recibos |
| Física/efeitos | Sem imagem, colisão, placa, som, interação manual, recompensa, dano ou efeito de quest; não alterar os tesouros existentes |
| Cadastro/ID | Usar gerador/cadastro oficiais apenas em futura tarefa autorizada; ID livre a verificar na base dessa tarefa. Nenhum reservado aqui |

O menor próximo passo é **avaliar este contrato**, especialmente frequência e apresentação após a coleta. Não implementar antes dessa decisão. A possibilidade técnica não elimina as incertezas originais nem aprova automaticamente a escolha de design. Não ampliar para as outras três referências de TEXT2, para todos os textos ambientais ou para revisão de loot.

Critérios de uma futura implementação autorizada: fonte/projeção e vínculo únicos; entrada real pelos sentidos acessíveis; permanência sem repetição; saída/reentrada; load/hidratação/transferência sem popup; caso de baús já coletados conforme decisão; ausência de mensagem por ação sobre o chão; preservação de TEXT0/TEXT1 e dos recibos/eventos829/830, recursos e MQ02; reconstruções determinísticas e diff restrito. Esses critérios **não foram executados nesta entrega documental**.

## Automação, verificações e preservação

Pequena consulta [check-stonekeep-text2-plan.cjs](../tools/check-stonekeep-text2-plan.cjs): reaproveita `GitReader`, `projectStonekeep` e hashes do verificador, a identidade dos caches usada por TEXT0/TEXT1 e o inventário existente. Parametriza a seleção entre referências confirmadas de TEXT2, sem criar inventário concorrente. Lê blobs como dados, nunca importa geradores ou código avaliado. Somente stdout; não escreve, faz fetch, abre navegador/saves ou executa conteúdo do jogo.

```powershell
node tools/check-stonekeep-text2-plan.cjs --ref 98b73f5efe3ff30450520634836edf96ba125279 --cache-root "D:/RPG Maker MV/Projects/Arena/tmp" --original 63,70
# Acrescentar --json para o relatório completo; --root permite outro checkout.
node tools/verify-delivery.cjs --root . --base 98b73f5efe3ff30450520634836edf96ba125279 --delivery HEAD --contract tools/delivery-contracts/m02-stonekeep-text2-delimitacao.json --format text
```

Contrato de escopo fixado **antes** da consulta/alterações, commit `a92b777`, com allowlist documental e desta consulta; protege `data/`, `js/`, `img/`, `art/`, contratos de mapa, geradores, runners TEXT0/TEXT1, propostas e declaração Pages. [Conferências](evidencias/stonekeep-text2-delimitacao/checks.json), [consulta](evidencias/stonekeep-text2-delimitacao/consulta.json) e [verificador](evidencias/stonekeep-text2-delimitacao/verifier.json). Indicadores estáticos não são prova de movimento, aceitação manual ou funcionamento de uma implementação ainda inexistente.

Sem reconstrução, navegador, emulador, extração, acesso a saves pessoais ou alteração funcional. Preservados180encontros,70portas,22tesouros,seis refúgios,90adereços,chave/cincofechaduras/Forçar,pergaminho e MQ02. Totais residuais continuam **28textos +24sons sem port nominal**; delimitar uma referência não a integra ao jogo. Pages permanece `mq02-test-42bd59e`, fonte `42bd59eeae94b13a634d9976557a75d0b357252f`; sem deploy/tag/release. WARDROBE sem distribuição/nichos pendentes, propostas e seleção mundial separadas. Testes manuais integrados e M02-BAL adiados; Stonekeep/M02 não concluídos. Nenhuma outra pesquisa ou tarefa iniciada.
