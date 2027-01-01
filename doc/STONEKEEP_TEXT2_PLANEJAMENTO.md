# Stonekeep — delimitação de TEXT2 em MIF(63,70)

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
