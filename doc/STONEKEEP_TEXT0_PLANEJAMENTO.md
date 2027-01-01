# Stonekeep TEXT0 — contrato aprovado e implementação


## Estado vigente — contrato aprovado e implementação delimitada

O responsável aprovou explicitamente o contrato desta delimitação: **As prisões**, MIF(30,42) → Map015(180,129), identificação de área, mensagem por entrada legítima após movimento, repetível somente após sair/voltar, sem persistência/self-switch e sem efeito de quest. Frequência é adaptação aprovada, não comportamento original confirmado. Base develop `0d6956ed3d63ff888218a0d75677634bbba5a138`, feature `feature/m02-ice-bolt-fx-text0`.

Fonte/cadastro agora em [STONEKEEP_TEXT0_M02.json](mapas/STONEKEEP_TEXT0_M02.json): **evento975**, uma página nativa player-touch, invisível/transitável/prioridade0; somente comandos101/401/0. Nenhuma placa, som, flag ou recompensa. O gerador oficial foi estendido localmente; TEXT1/evento974 mantém seu contrato/duas páginas, self-switch A e leitura única por save. A hidratação existente atende ambos sem importar adaptadores de protótipo ou criar sistema de persistência.

Condições de load/hidratação/transferência direta: não contam como entrada por movimento; após sair e voltar a mensagem deve funcionar. Esses casos, permanência/fechamento sem repetição e quatro direções passaram no [runner focal](../tools/test-stonekeep-text0.cjs). [Resultados atuais](evidencias/m02-ice-bolt-fx-text0/text0/resultado.json), [preservação de TEXT1](evidencias/m02-ice-bolt-fx-text0/text1/resultado.json), [reconstrução](evidencias/m02-ice-bolt-fx-text0/reconstrucao.json) e [verificador](evidencias/m02-ice-bolt-fx-text0/verifier.json). Posicionamento e saves são fixtures técnicas descartáveis; as entradas são movimento nativo por teclado, não chamadas de mensagem. Foram6exibições legítimas,12verificações de permanência e no mínimo45atualizações nativas observadas por verificação, sem erros/recursos faltantes. O observador inicial de quadros de render teve timeout; foi substituído por contagem transparente das chamadas nativas Scene_Map.update, sem forçar atualizações ou mudar as asserções de mensagem/estado. [Tentativas](evidencias/m02-ice-bolt-fx-text0/tentativas.json). O runner TEXT1 conserva1cf977b apenas como comparador histórico e executa o runtime atual; [síntese de fontes/execuções](evidencias/m02-ice-bolt-fx-text0/checks.json). Critérios de fluidez/avaliação manual e M02-BAL continuam adiados.

Consulta estática no commit da implementação: `node tools/check-stonekeep-text0-plan.cjs --state integrated --ref HEAD --cache-root "D:/RPG Maker MV/Projects/Arena/tmp" --json`. O modo `planned` permanece disponível sobre a base anterior para reproduzir a seleção sem evento. `technical_pass` estático não prova movimento ou aceitação manual.

Os975slots anteriores, geometria/flags/regiões,180encontros,70portas,22tesouros,seis refúgios,90adereços,chave/cincofechaduras/Forçar,pergaminho/MQ02 e Fang Lair permanecem preservados. Restam **28textos +24sons sem port nominal**,52referências; TEXT0 não é adereço/tesouro. Sem habilidades ou efeitos novos.

## Histórico — delimitação anterior à aprovação/implementação

As seções abaixo preservam o plano original e seus critérios. Frases como “sem implementação” e “não reservado” descrevem essa etapa histórica, não o estado vigente acima.


Base develop **74a6bbf68ea7cd98d4d70aea96e107ae627d83d0**, feature `feature/m02-ice-bolt-text0-documentacao`. Segunda etapa, posterior à revisão fixada de Ice Bolt. Este documento propõe um contrato; não cadastra evento, reserva ID, altera mapa ou autoriza executá-lo por associação.

## Conteúdo e proveniência

O inventário em [revisao.json](evidencias/stonekeep-revisao-residual/revisao.json), os caches existentes e o histórico de [TEXT1](mapas/STONEKEEP_TEXT1_M02.json) foram consultados. [Conferência somente leitura, hashes e vizinhança](evidencias/ice-bolt-text0-integracao/text0.json).

| Dado | Resultado confirmado nos arquivos/cache |
| --- | --- |
| Origem | `39699021.MIF`, primeiro nível, `STKEEP1.INF` |
| Hash MIF registrado na fonte anterior | `4eb604e21b1b73c3fa85c1a544588d6a847a9cff496c4efab9f1b313b8b7d45b` |
| Cache MIF já extraído | SHA-256 `1e8a4501963e8060e4ec770b5f3f35b878c2a5290f94de99cd2eece9e2c32c74` |
| INF já decodificado | SHA-256 `22650b76e46bf5b9381d99a2c8ca79e52a5dba11014ee70cf3db510bb4606b29` |
| Registro TRIG | Uma ocorrência `(30,42,0,255)`: TEXT0, som255 |
| Texto | `The Prisons`; tradução proposta pelo recorte: **As prisões** |
| Fonte local | MAP1=0, FLOR=512 (`0x0200`) na célula original; não há flat de placa nesse ponto |
| Projeção vigente | `x=3+3×(89−30)=180`, `y=3+3×42=129` → **Map015(180,129)** |

Os hashes dos caches foram confrontados com a identidade já registrada em TEXT1 **somente porque são os mesmos arquivos de origem**, não para herdar comportamento. Não houve nova extração, descompactação ou execução do original. Hash MIF acima é proveniência herdada da verificação anterior; esta entrega relê os caches, não faz nova decodificação independente do MIF.

## Natureza e condições ainda desconhecidas

O conteúdo é um **rótulo de identificação de área**: não descreve uma ação, não concede objeto e não contém comando como TEXT8/+2. É texto ambiental em sentido amplo, mas difere do parágrafo sensorial de TEXT1. A combinação de texto nominal e TRIG em piso aberto sustenta apresentar uma identificação; não demonstra uma placa física, leitor por clique/ação ou uma nova instalação de prisão.

Não foram observados no DOS o momento exato de apresentação, direção, frequência, raio, persistência, vínculo com uma porta ou gesto do jogador. O byte255 de som foi confirmado; nenhum áudio deve ser acrescentado ao port proposto. Não inferir regras de prisão, capturas, guardas, retirada de armas ou abertura de grades a partir de “As prisões”.

Na adaptação atual, a célula e os oito vizinhos imediatos têm região4 e não contêm eventos. A inspeção das flags em camadas permite aproximações cardinais; isso é **análise estática**, não movimento executado, grafo de acesso desde a entrada ou observação da física original.

A porta próxima é `stonekeep.b3.door.mif29.42`, MIF(29,42), centro Map015(183,129), footprint `[182,128,3,3]`, LOCK2/Forçar e fechadura elegível para a chave opcional. TEXT0 fica fora desse footprint; a célula(181,129) permanece entre o ponto e a borda da porta. Proximidade não vincula o texto à chave/abertura nem autoriza mudar a porta. A chegada legítima ao ponto continua sujeita à geometria e colisões existentes, sem teleporte/desbloqueio automático.

## Representação equivalente e precedente

Não há evento em(180,129), entrada TEXT0 em `ArenaStonekeepWhole.environmentTexts` ou mensagem nominal `The Prisons`/`As prisões` nos comandos de texto do Map015. O cadastro ambiental atual contém somente TEXT1/evento974. O título geral Stonekeep, o desenho das grades e o diagnóstico técnico das portas não substituem a identificação textual desta seção. A consulta nominal não é prova universal de ausência de qualquer ambientação equivalente: os consumidores de Stonekeep foram também revisados como texto, e não foi encontrado bloco específico que já apresente este rótulo.

TEXT1 foi entregue em `a6514ad` e integrado em develop `74a6bbf`/main `69ab3ae`. São reutilizáveis: fórmula de projeção, apresentação nativa sem imagem/som/colisão, fonte/cache e mecanismo localizado de hidratação de eventos ausentes. **Não são herdados**: frequência uma vez por save, self-switch A, segunda página ou qualquer conclusão sobre a frequência original.

## Menor contrato proposto

| Campo | Proposta para uma futura tarefa |
| --- | --- |
| Localização | Um evento invisível na coordenada lógica original projetada(180,129), sem deslocamento e sem expansão para os3×3tiles do MIF |
| Natureza | Identificação textual “As prisões”, na janela nativa já utilizada, sem narrador, placa desenhada ou nova UI |
| Gatilho | **Player touch ao entrar legitimamente no tile**, nos sentidos acessíveis; não clique/ação, autorun, chegada por carregamento ou comando de porta |
| Frequência | **Cada nova entrada no tile**, exigindo sair e voltar para repetir; nunca a cada frame ou ao permanecer parado. É adaptação proposta, adequada a um rótulo revisável sem estado permanente; pode ser ajustada em avaliação futura |
| Persistência | **Nenhum self-switch, recibo ou flag de quest.** Não guardar “já leu”. Save/load preserva os estados existentes e não deve exibir automaticamente apenas porque o personagem carregou sobre o ponto |
| Contrato físico | Prioridade0, through=true, sem imagem, movimento, animação ou células sólidas; fonte e aproximações das portas permanecem intactas |
| Representação técnica futura | Uma página nativa de mensagem, sem o comando123 de TEXT1 e sem segunda página. O cadastro pode identificar `playerTouchEveryEntry`, mas não é criado nesta entrega |
| IDs | Reconfirmar espaço livre na base de implementação. A base atual termina em974; **não reservar ou cadastrar975 agora** |
| Compatibilidade | Reutilizar hidratação localizada de eventos ausentes, verificando que não concede leitura, não reposiciona o jogador e não altera TEXT1 |
| Escopo | Só esta ocorrência; sem portar os demais textos/sons, redefinir área global, alterar portas/chave/quest ou iniciar outra família |

A alternativa “uma vez por save” foi considerada e **não copiada**: exigiria uma memória permanente sem sustentação original para um simples rótulo de área. A alternativa “uma vez por visita” exigiria definir visita e estado transitório/reset adicionais; não é o menor port nativo. A repetição por entrada é proposta explícita do projeto, não conclusão arqueológica ou aprovação já concedida.

## Critérios da futura implementação — não executados agora

1. Reconfirmar origem, projeção, ID e ausência de representação equivalente na base então vigente.
2. Entrar pelo tile a partir dos lados acessíveis e retornar; uma exibição por entrada, nenhuma repetição parado, ao pressionar ação ou apenas ao carregar já posicionado.
3. Sair e voltar deve apresentar novamente, inclusive após save/load; nenhuma memória “já leu”, concessão, quest, som ou mensagem de porta.
4. Preservar aproximação e uso de chave/Forçar/cancelar na porta vizinha, sem tornar o texto uma condição de acesso.
5. Conferir fixture anterior com evento ausente e personagem sobre o ponto; hidratação única, sem reposicionamento, leitura automática ou modificação dos estados existentes.
6. Confirmar TEXT1/evento974 mantendo sua frequência e self-switch próprios; preservar encontros, tesouros, adereços e todos os eventos anteriores.
7. Usar gerador oficial e conferir duas reconstruções e diff restrito **somente na futura entrega**, não nesta delimitação.

## Verificações desta entrega e limites

Comando explícito, sem escrita por padrão:

```powershell
node tools/check-stonekeep-text0-plan.cjs --ref 74a6bbf68ea7cd98d4d70aea96e107ae627d83d0 --cache-root "D:/RPG Maker MV/Projects/Arena/tmp" --json
```

Sem `--json`, resumo compacto em stdout. O auxiliar pequeno usa GitReader e caches locais existentes; não importa geradores ou runtime do commit examinado, não tem rede e não acessa saves. Confere identidade dos caches, TRIG/texto/inventário/projeção, cadastro/mapa atual, flags locais e ausência nominal. Não aprova o contrato, não escreve mapa e não prova travessia.

[Checks de reprodução/determinismo](evidencias/ice-bolt-text0-integracao/checks.json) e [verificador de escopo](evidencias/ice-bolt-text0-integracao/verifier.json). Nenhum navegador, teste de campanha, reconstrução, evento novo, habilidade ou asset foi executado/produzido. A revisão residual mantém **29textos e24sons sem port nominal**,53referências: planejar TEXT0 não o torna implementado. WARDROBE/nichos e propostas visuais/seleção mundial permanecem separados. Pages congelado em `mq02-test-42bd59e`; sem tag/release, início de MQ03 ou encerramento de M02. Testes manuais integrados e M02-BAL continuam adiados.
