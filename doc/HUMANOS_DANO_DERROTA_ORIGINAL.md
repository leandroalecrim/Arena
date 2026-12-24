# Inimigos humanos — dano e derrota no original

**Consolidação documental vigente:** [sete pesquisas, catálogo e inventário](referencias/CONSOLIDACAO_PESQUISAS_MAGE.md) atualizam as dúvidas históricas sobre arma/escudo, repertório, recuperação, defesas, dano mágico e save. Resultados estáticos registrados pelo autor, sem observação de gameplay no original; não são regras do piloto. Mage tecnicamente integrado em `main f33588f`/`develop 000bb24`, somente debug/RAM; teste manual e balanceamento pendentes. Corpos/loot e reset permanecem no backlog futuro.

**Atualização posterior de escopo:** o [Mage masculino aprovado](HAMMERFELL_DUNGEON39_PILOTO.md#estado-operacional--mage-masculino-integrado-tecnicamente) passou a usar conjuração, reação e queda próprias exclusivamente no piloto RAM. Isso não estende a implementação aos demais humanos nem implementa qualquer item de corpos/coleta/reset abaixo. O fluxo ativo continua com remoção do evento e coleta automática; tratamento de corpo sem loot e preservação de itens de quest no reset permanecem sem decisão. A pesquisa original e a proveniência das decisões futuras são preservadas.

22/12/2026. Branch `feature/opcional-hammerfell39-mage-estados`, base `5664fde03cf5bf9334fd175becf820e4d3b22363` (origin/develop). Documento independente, com foco no Mage e no Spellsword do piloto da dungeon 39. Entrega somente documental.

**Conclusão da pesquisa registrada:** as famílias consultadas de Mage e Spellsword **não têm quadros próprios de dano nem de queda**. Pela interpretação estática do caminho examinado, ao receber um golpe o inimigo mantém o quadro em que estava e o jogo cria um efeito de sangue separado. Ao ser derrotado, ele é trocado diretamente por `DEADBODY.IMG`, um corpo genérico de uma única imagem.

O vínculo de `DEADBODY.IMG` com o original, que estava em aberto, **foi localizado**: ele passa pelos arquivos INF dos cenários, não pelo nome no executável. A certeza é alta, por dados e leitura estática. Não houve observação no jogo.

**Escopo da revisão de integração:** conferência documental das fontes, relações entre anexos e decisões posteriores, sem nova leitura do executável, execução do original ou geração de pranchas. Hash do executável descompactado a que se aplicam os endereços: `8999c88aef7a55c7d45b0da7383457b2d81e1824509036a8f9032be80ae981ca`. As conclusões técnicas abaixo permanecem resultados registrados pelo autor, não gameplay reproduzido nesta integração. Direcionamento de adaptação foi confirmado pelo responsável; implementação continua futura.

## Resumo

| Situação | Quadros próprios | O que aparece | Grau |
| --- | --- | --- | --- |
| Dano por golpe | Não | Mesmo quadro do inimigo, com `BLOODEXP.CFA` por cima | Interpretação estática sólida |
| Derrota | Não | `DEADBODY.IMG`, sem transição | Dados e interpretação estática sólida |
| Corpo por classe, gênero ou armadura | Não | O mesmo corpo para todos | Dados e interpretação estática sólida |

## Evidências dos arquivos originais

Bytes, endereços e hashes em [humanos-dano-derrota.json](evidencias/humanos-dano-derrota.json).

- As famílias MAG, LTR e CHN só contêm caminhada e ataque; MAG tem também `SPL`, e LTR e CHN têm arco. Não há arquivo de dano, queda ou morte.
- `DEADBODY.IMG` é uma imagem única de 90 × 34 pixels.
- Os 93 arquivos INF do GLOBAL.BSA trazem `*ITEM 2` na linha imediatamente anterior a `deadbody.img`. Isso inclui `RD1.INF`, o do piloto.
- A palavra `deadbody` **não aparece** no ACD.EXE.
- Na lista de efeitos do executável, a posição `0x18` é `bloodexp.cfa` (`0x3F508`), com cinco quadros.

## Interpretação estática do código

### Dano

1. Quando o golpe do jogador acerta, o jogo toca um som e cria um efeito visual (`0x2AA52`). Para humanos o efeito é `0x18`, sangue. Para criaturas ele vem de uma tabela.
2. O efeito é uma entidade separada, na posição do alvo (`0x27E5`).
3. A rotina desconta os pontos de vida sem gravar quadro nem estado de reação no inimigo (`0x2AA95`).

### Derrota

1. Com os pontos de vida zerados, a rotina de derrota marca o inimigo com `0x100` (`0x2B0B5`, `0x2B106`).
2. A partir daí os caminhos se separam. **Só criaturas** recebem o estado `0xC5`, que avança os quadros de queda (`0x2184`).
3. O humano marcado passa a usar o gráfico guardado em DS:C936 (`0x2292`), sem quadros intermediários.

### Como DS:C936 chega a `DEADBODY.IMG`

O leitor do INF grava o número do gráfico de cada `*ITEM n` em DS:C934 + n (`0xECFC`). Para o item 2, o endereço é DS:C936. Como `*ITEM 2` antecede `deadbody.img` em todos os INF, o gráfico da derrota humana é esse.

O mesmo endereço e o mesmo efeito de sangue são usados quando um cidadão é atingido (`0x3AED`), o que reforça a leitura.

### Depois da derrota

- O corpo permanece no local e pode ser revistado; o ouro do inimigo é entregue ali (`0x24A78`).
- O corpo é retirado quando o jogador se afasta além de um limite (`0x18F5`).

### Exceção: desistência

Um humano com menos da metade da vida pode desistir da luta e sair sem deixar corpo (`0x2B1B4`, texto em `0x43CE6`). Isso depende de um sinal ativo e de uma verificação que parece ligada a missões. As condições exatas não foram seguidas, e não há indício de que valham para o piloto.

## Original e OpenTESArena

| Ponto | ACD.EXE | OpenTESArena, commit `db340fcd27dd` |
| --- | --- | --- |
| Origem do corpo | `*ITEM 2` do INF do cenário | Nome fixo no código (`HumanDeathFilename`) |
| Imagem resultante | `DEADBODY.IMG` | `DEADBODY.IMG` |
| Transição | Troca direta do gráfico | Estado de morte com um quadro |

O resultado visual coincide, mas o mecanismo é diferente. A conclusão deste documento se apoia no original, não no OpenTESArena.

A pesquisa anterior do Mage, em `5d7a847`, registrou que o vínculo não havia sido localizado no executável. A explicação é esta: o nome está nos INF. A [síntese vigente do Mage](MAGE_HAMMERFELL39_PESQUISA.md) foi atualizada nesta integração; a conclusão anterior permanece acessível no histórico, sem duas respostas contraditórias vigentes.

## Limitações e dúvidas

1. Nada foi observado no DOS.
2. O sangue foi confirmado no caminho do golpe do jogador. O visual do dano por magia não foi seguido; a derrota por outros caminhos chega à mesma rotina.
3. O som da queda de humanos não foi investigado.
4. Não se sabe se a posição do corpo é ajustada perto de paredes, como ocorre com criaturas.

## Decisões de adaptação do responsável

Escolhas do projeto, separadas das evidências acima. Não descrevem o comportamento original. Respostas de Leandro em 22/12/2026:

| Pergunta | Resposta | Diferença do original |
| --- | --- | --- |
| O dano terá pose de reação ou só um efeito? | "O dano terá pose de reação" | O original mantém o quadro e cria só o efeito |
| Na derrota, o inimigo some, vira corpo genérico ou tem queda própria? O corpo fica no mapa? | "tem queda própria. O corpo fica no mapa." | O original troca direto por um corpo genérico; a permanência do corpo coincide com ele |

Complemento respondido no mesmo dia:

| Pergunta | Resposta |
| --- | --- |
| Até quando o corpo fica no mapa? | "Enquanto o jogador não for para outro mapa ou o loot for coletado." **Substituída** pela resposta seguinte |
| Ele bloqueia a passagem? | "Não bloqueia a passagem" |
| O loot fica guardado nele? | "O loot fica guardado nele." |
| Dano e queda valem só para Mage e Spellsword ou para todos os humanos? | "Vale para todos os humanos" |

Segundo complemento, também de 22/12/2026. É a regra vigente:

| Pergunta | Resposta |
| --- | --- |
| Ao trocar de mapa, o loot não coletado se perde? | "Mantenha o loot até ser coletado" |
| Quando some um corpo sem loot ou com coleta parcial? | "O corpo some com a coleta completa ou reset da dungeon" |
| Corpo e loot continuam lá depois de salvar e carregar? | "Continua com salvamento e carregamento" |
| A imagem do corpo é própria de cada inimigo ou comum a todos? | "É próprio de cada inimgio." |
| Com ou sem sangue? | "Pode colocar sangue de forma discreta." |

- **Direção futura vigente:** trocar de mapa não deverá remover o corpo; coleta parcial deverá manter corpo e restante; coleta completa ou reset deverão removê-lo, respeitando a proteção de itens de quest abaixo. **O tratamento de um corpo originalmente sem loot continua pendente.** A frase anterior de que ele ficaria até o reset foi uma dedução do autor, não uma decisão, e não integra o backlog como regra definida.

Terceiro complemento, de 22/12/2026, sobre o reset da dungeon. Leandro aceitou as duas recomendações apresentadas:

| Pergunta | Recomendação aceita | Resposta |
| --- | --- | --- |
| No reset, o loot não coletado se perde junto com o corpo? | Sim, exceto itens de quest | "Seguir recomendalçao" |
| O corpo de inimigos de quest, que não voltam no reset, some mesmo assim? | Sim, se não houver item de quest nele | "Seguir recomendação" |

- **Alcance de reação ao dano e queda:** todos os inimigos humanos. A pesquisa das famílias visuais acima continua restrita a Mage e Spellsword. Corpo por inimigo, coleta e reset são as direções futuras discriminadas abaixo. O gesto de conjuração é decisão separada, só do Mage.
- **Situação:** direção registrada, sem autorização para gerar imagens, alterar fichas e prompts ou implementar.

## Backlog futuro das adaptações — sem marco atribuído

O responsável confirmou como suas as decisões registradas diretamente ao Claude. São **diretrizes válidas para planejamento**, separadas dos dados do original e **sem autorização de implementação nesta tarefa**. Não alteram os contratos ativos de coleta automática, remoção do derrotado e recibos. A ordem abaixo explicita dependências, não inicia trabalho nem fixa um marco.

| ID | Direção confirmada | Dependências e impactos para tarefa própria |
| --- | --- | --- |
| HUM-F01 | Mage terá gesto próprio de conjuração | Definir pose, quadros, referências e ponto de liberação do efeito; avaliar `MAGSPL` como referência sem alegar que era usado. Integrar depois ao contrato de ação, com efeito/custo únicos. **Não estender automaticamente ao Spellsword.** Não gerar com base apenas nesta pesquisa |
| HUM-F02 | Humanos terão reação ao dano e queda próprias | Planejar assets e transições por humano, preservando âncora, impacto e resultado do combate. As famílias consultadas não fornecem esses quadros. Não revisar parâmetros, habilidades ou balanceamento por associação |
| HUM-F03 | Corpo terá imagem própria de cada inimigo, sem bloquear passagem; sangue discreto poderá aparecer | Depende da representação de derrota e de planejar base visual versus colisão/interação. Preservar corredores, portas, fontes e acesso de quest. Sangue é possibilidade discreta, não requisito de violência gráfica. Aparência final exige produção pelo Codex e avaliação visual |
| HUM-F04 | Loot ficará no corpo; corpo e saldo persistirão entre mapas e após salvar/carregar; coleta parcial preservará ambos; completa removerá o corpo | **Mudança da coleta automática exige tarefa própria.** Planejar cálculo/reserva separado da concessão, identificação por origem mesmo em grupos, recibos e saldo restante sem sorteio ou pagamento repetido. Examinar compatibilidade/migração de saves antigos sem reabrir recompensas já concedidas. Dependências: HUM-F03 e definição do caso sem loot. Não escolher schema ou mudar formato de save aqui |
| HUM-F05 | Reset removerá corpo e descartará loot não coletado, **exceto itens de quest** | Coordenar com o reset/respawn atual, sem acrescentar um novo gatilho. Depende de HUM-F04 e da decisão de como preservar itens de quest. Examinar ida/volta, coleta parcial, recibos, salvamento, retorno de inimigos comuns e não duplicação de itens obrigatórios |
| HUM-F06 | Corpos de inimigos de quest também poderão ser removidos no reset quando não guardarem itens de quest | Não significa reativar o inimigo de quest. Depende de HUM-F05 e da inspeção do conteúdo protegido antes da remoção. Se guardar item de quest, sua preservação é obrigatória; o mecanismo ainda precisa de decisão. Não mudar a recuperação de fontes de missão nesta entrega |

**Duas decisões ainda abertas, sem padrão presumido:**

1. **Corpo originalmente sem loot:** definir permanência, interação e remoção. Não tratar saldo inicial zero como coleta completa automática, nem decidir que o corpo fica até o reset.
2. **Preservação de itens de quest no reset:** definir se o corpo fica, se o item muda de fonte/armazenamento ou outro tratamento seguro. A necessidade de preservar foi aprovada; a forma não. A solução deve impedir tanto perda de progressão quanto duplicação, inclusive quando o inimigo comum reaparecer.

Na futura tarefa de coleta/persistência, planejar validação de vitória individual e em grupo, reinteração, coleta parcial/completa, limite de inventário, troca de mapa, salvar/carregar e reset com/sem item de quest e com inimigo comum/específico de quest. Fixtures controladas e saves históricos reais terão de ser identificados separadamente. Esses testes **não foram executados** nesta consolidação documental. Não atribuir os itens a M02, M03 ou QUALIDADE-01 sem planejamento e autorização próprios.

### Relação com os contratos ativos

Na pesquisa autoral, os documentos abaixo não foram alterados. Nesta integração, COMBATE.md e LOOT.md receberam somente apontamentos para o backlog futuro, sem substituir os contratos ativos. As mudanças funcionais exigem tarefa própria:

- [COMBATE.md](COMBATE.md) registra que o derrotado é apagado do mapa.
- [LOOT.md](LOOT.md) registra coleta automática após a vitória. Guardar o loot no corpo muda o momento da coleta.
- **Save:** [LOOT_M01_13.md](LOOT_M01_13.md) guarda recibos, itens reservados e pendentes; [ENCONTROS_M01_15.md](ENCONTROS_M01_15.md) guarda área e derrota de cada inimigo. Nenhum dos dois descreve um corpo com loot próprio. A persistência pedida provavelmente exigirá novos dados no save, com tratamento para saves antigos e sem conceder o loot duas vezes. O código não foi analisado.
- **Reset:** a regra atual reativa os inimigos comuns ao sair de uma dungeon já concluída; os específicos de quest não voltam. Será preciso ligar a retirada do corpo a esse momento, inclusive para os inimigos de quest, e verificar antes se há item de quest no corpo.
- **Piloto da dungeon 39:** o [documento do piloto](HAMMERFELL_DUNGEON39_PILOTO.md) prevê sessão descartável e sem respawn. Hoje não há reset ali que retire um corpo.
- **Sangue:** a [direção de arte](DIRECAO_DE_ARTE.md) pede não depender de violência gráfica, o que combina com o uso discreto.

## O que continua em aberto

As famílias consultadas do original não oferecem quadros de referência para a reação e a queda humanas. Não extrapolar essa ausência para todo recurso ou todo caminho de gameplay não examinado.

As direções sobre dano, queda, corpo com loot e reset foram confirmadas. **Continuam abertas as duas decisões acima:** corpo originalmente sem loot e mecanismo de preservação de itens de quest no reset. Permanecem também as limitações da pesquisa original, sem observação em DOS. Não transformar sugestões de solução em decisão tomada.

## Verificação

O ACD.EXE descompactado usado está em `tmp/warrior/exe-unpacked.bin` do repositório principal. Para reconferir os trechos, a partir da raiz desta branch:

```powershell
node -e "const f=require('fs'),x=f.readFileSync(process.argv[1]),r=JSON.parse(f.readFileSync('doc/evidencias/humanos-dano-derrota.json'));const bad=r.executable.filter(e=>x.subarray(Number(e.at),Number(e.at)+e.hex.length/2).toString('hex')!==e.hex);console.log(r.executable.length+' trechos, '+bad.length+' divergentes')" "D:\RPG Maker MV\Projects\Arena\tmp\warrior\exe-unpacked.bin"
```

A instalação original foi apenas lida. Nenhuma imagem foi gerada e nenhum teste do jogo foi executado. Os testes manuais continuam adiados; isto não é aprovação visual ou funcional.
