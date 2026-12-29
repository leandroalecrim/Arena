# Stonekeep — TABLE3: protótipo técnico de base e ancoragem

**Imagem aprovada; base 3×1 tecnicamente viável nas cinco posições, aguardando avaliação do responsável.** Branch `feature/m02-stonekeep-table3-prototipo`, base develop `459ab1674a27c5eed96c5fc18fa26956954955f4`. A amostra `8a808481998227d85b3487c8d21c13049c77cfe3` é dependência explícita trazida somente para esta branch. Não há merge em develop/main, distribuição ou alteração dos dados ativos da campanha.

[Contrato completo](prototipos/STONEKEEP_TABLE3_PROTO.json) · [verificação combinada](evidencias/stonekeep-table3-prototipo/resultado.json) · [foco adicional de isolamento](evidencias/stonekeep-table3-prototipo/resultado-isolamento.json) · [preservação e aprovação](evidencias/stonekeep-table3-prototipo/preservacao.json) · [comparação norte/sul](evidencias/stonekeep-table3-prototipo/comparacao-norte-sul.png).

## Contrato efetivamente testado

- PNG aprovado `art/candidates/stonekeep-table3-v01/table3-ew.png`, **144×96**, eixo leste–oeste, SHA256 `0e585fab732f80e7c857c193c40bfa95532f6570e8b8ab13310cd6c5545e4974`. Nenhum pixel, escala, orientação ou mestre alterado. O enquadramento usa o PNG original inteiro, escala nativa 1, sem gerar folha repetida, arquivo em img/ ou variante.
- Âncora local **(72,96)**, apoio inferior visível **y94** (limite inferior do bbox; última linha alfa em y93). Evento visual na coordenada lógica central **(x,y)**, offset **(0,0)**; âncora no mundo `((x+0,5)×48,(y+1)×48)`. O ponto lógico não se move.
- Origem do canvas no mundo: `(48×(x−1),48×(y−1))`. Bbox alfa local (16,44,128,94), extensão 112×50. A imagem projeta quatro pixels sobre a fileira norte; isso não cria bloqueio nessa fileira. Há 16 px de margem lateral dentro do canvas em cada extremo, explicitamente distintos da base.
- Base **declarada**, não calculada do alfa: **(x−1,y),(x,y),(x+1,y)**, rect local (0,48,144,48). Três eventos nativos sólidos, prioridade normal, through=false, estáticos, lista somente com comando final 0. Só o evento central tem imagem. Sem interação, loot, recompensa ou animação.
- Ordenação pelo apoio Y nativo: personagem ao norte é desenhado antes da mesa; ao sul, depois. Sem prioridade fixa acima do jogador, deslocamento extra ou máscara de colisão na parte transparente superior.

O consumidor ativo de TABLE1 continua limitado ao contrato 96×96/offset(+24,0). As únicas extensões de frame 144×96 e carregamento da candidata estão em `tools/prototypes/stonekeep-object.js`, injetado exclusivamente pelo servidor técnico. Seus hooks reconhecem apenas um nome virtual reservado; todos os demais nomes delegam aos métodos anteriores. TABLE1 conserva seu enquadramento/offset e os objetos comuns mantêm suas folhas nativas.

## Cinco casos, com IDs temporários

Projeção confirmada no inventário atual e no cache MAP1/FLOR existente: `Map015=(3+3×(89−MIFx),3+3×MIFy)`, X espelhado. Todas são TABLE3/flat47/MAP1 0x802f. Nenhuma extração original foi duplicada. As três bases de cada posição são piso seco/região4, com passagem de piso compatível e sem evento preexistente sobre elas.

| MIF | Centro Map015 | Células / IDs oeste, centro, leste | Verificação local e restrição | Resultado |
| --- | --- | --- | --- | --- |
| (46,13) | (132,42) | (131,42)/924; **(132,42)/925**; (133,42)/926 | Parede oeste; 7 aproximações e contorno de 9 pontos. Grafo local 20→17, somente as 3 bases retiradas | Viável tecnicamente; [N](evidencias/stonekeep-table3-prototipo/mif46-13-norte.png) / [S](evidencias/stonekeep-table3-prototipo/mif46-13-sul.png) |
| (72,21) | (54,66) | (53,66)/927; **(54,66)/928**; (55,66)/929 | Parede leste; 7 aproximações/9 pontos. Grafo 22→19. Tesouros 822(51,63) e 824(54,69) fora da base, lados norte/sul mantidos | Viável tecnicamente; [N](evidencias/stonekeep-table3-prototipo/mif72-21-norte.png) / [S](evidencias/stonekeep-table3-prototipo/mif72-21-sul.png) |
| (23,37) | (201,114) | (200,114)/930; **(201,114)/931**; (202,114)/932 | Parede leste; 7 aproximações/9 pontos. Grafo 17→14. Água próxima inalterada; sem nova regra de travessia | Viável tecnicamente; [N](evidencias/stonekeep-table3-prototipo/mif23-37-norte.png) / [S](evidencias/stonekeep-table3-prototipo/mif23-37-sul.png) |
| (32,50) | (174,153) | (173,153)/933; **(174,153)/934**; (175,153)/935 | Parede leste; 7 aproximações/9 pontos. Grafo 20→17. Porta MIF(32,49), centro(174,150), footprint até Y151; aproximação sul Y152 permanece acessível | Viável tecnicamente; [N](evidencias/stonekeep-table3-prototipo/mif32-50-norte.png) / [S](evidencias/stonekeep-table3-prototipo/mif32-50-sul.png) |
| (43,65) | (141,198) | (140,198)/936; **(141,198)/937**; (142,198)/938 | Parede oeste; 7 aproximações/9 pontos. Grafo 24→21. Contato do encontro 509 em (144,198) não ocupa a base; célula adjacente(143,198) continua no contorno acessível | Viável tecnicamente; [N](evidencias/stonekeep-table3-prototipo/mif43-65-norte.png) / [S](evidencias/stonekeep-table3-prototipo/mif43-65-sul.png) |

Os eventos visuais centrais estão em negrito. **924–938 são somente IDs desta cópia RAM**, não reservas para a campanha. Os 924 slots de origem, eventos anteriores e seis planos de tiles permanecem intactos em disco. O teste confere o hash da origem; o compilador exige 924 slots anteriores e recusa IDs ocupados. Duas compilações RAM foram idênticas. Não se abriu parede, alterou água ou mudou o ponto lógico para acomodar a peça.

Em cada caso, uma ponta da base fica junto à parede existente; esse lado não tem aproximação. As outras sete bordas acessíveis bloqueiam a entrada na mesa. O contorno em U de nove pontos foi percorrido com movimento nativo e retorno, conservando a passagem de um tile pelo extremo livre. O comparativo de conectividade é **local, janela 7×5**, com o mesmo piso/obstáculos nativos antes/depois; não é prova da dungeon inteira. Nenhuma célula perdeu acesso além das três bases declaradas. Não foram repetidas abertura de portas, coleta de tesouros, combate ou percurso da campanha; registros/IDs/comandos desses consumidores permanecem iguais à origem.

## Decisão técnica sobre 3×1

**Recomendação: manter a proposta 3×1 para avaliação nestas cinco posições.** Não houve conflito de encaixe, isolamento adicional de piso ou necessidade de alterar a arte/geometria. A máscara reserva o volume da mesa inteira em grade; não tenta permitir passagem sob o tampo tomando apenas o pedestal como colisão. O projeto não dispõe de circulação sob mesas por altura, e essa mecânica não foi introduzida.

A largura opaca de 112 px é maior que dois tiles (96 px); três tiles centrados reservam 144 px, com margem conservadora de 16 px de cada lado. Essa comparação explica a folga visual, **não é um algoritmo alfa→colisão**. Uma base 2×1 assimétrica não foi copiada de TABLE1 nem testada silenciosamente. Uma célula só no pedestal deixaria parte do volume sem reserva, hipótese distinta deste contrato. A decisão do responsável ainda é necessária para aceitar a folga/circulação; não se presume aprovação do contrato a partir da imagem aprovada.

Não há ocorrência conflitante nesta demonstração. Para futura integração, após avaliação, usar o cadastro M02 com evento visual central e células explícitas; seu evento principal deve continuar no ponto lógico. IDs técnicos e ordem oeste/centro/leste do protótipo não devem ser copiados automaticamente. O suporte ativo a 144×96/offset0 exigirá validação localizada no consumidor; nada disso foi implementado no runtime da campanha agora.

## Reuso de infraestrutura e acesso local

Reutilizado o padrão do protótipo TABLE1 `fb5a632`: servidor loopback com injeção HTML, clone de mapa RAM, colliders Game_Event, hidratação/reparo e correção do loader durante teardown. O adaptador foi parametrizado por contrato, sem depender de arquivos em outra worktree. **Não foi criado um novo laboratório, mapa ou sistema de saves**: entrada no ArenaDebugHub existente e sessão/guardar/carregar/descarte pelo ArenaContinuation existente. Não há registro em plugins.js, alteração de index.html ou vínculo com mapa mundial/campanha.

Na worktree desta branch:

    node tools/serve-stonekeep-object.cjs

Ou, com o Node disponível neste ambiente:

    & 'C:\Users\hplea\.cache\codex-runtimes\codex-primary-runtime\dependencies\node\bin\node.exe' tools/serve-stonekeep-object.cjs

Abrir **http://127.0.0.1:8782/** em perfil descartável. **Testes / Debug → Campanha e mapas → Stonekeep · TABLE3 / protótipo RAM**; a barra técnica oferece entrada e os cinco casos, Guardar RAM, Carregar RAM, Reentrar e Título. `OBJECT_PROTO_PORT` permite outra porta explícita; Ctrl+C encerra apenas essa instância. Não ocupa o servidor canônico 8774 nem o protótipo TABLE1 em 8781. O servidor não é deixado ativo pelos testes automatizados.

O comando Entrar é usado no título, conforme o fluxo do laboratório existente. Inimigos ficam pausados durante a inspeção; não é validação de perseguição/combate. Com debug desabilitado, os controles ficam ocultos e a entrada é recusada. Fora da sessão, Map015 volta a 924 slots, sem marcador/eventos TABLE3 técnicos. Não usar Novo Jogo como acesso à amostra.

## Verificações e limites

- `node tools/test-stonekeep-table3-prototype.cjs`: cinco casos, frame 144×96/escala 1/offset 0/âncora nativa, duas compilações, sete aproximações por mesa, contorno e retorno, conectividade local, ordenação N/S e ausência de interação/concessão. Dez capturas de canvas nativo 816×624, identificadas como técnicas, e [prancha 1:1](evidencias/stonekeep-table3-prototipo/comparacao-norte-sul.png). Inspecionados margens, pedestal, apoio, paredes e sobreposição; sem recortes do desenho.
- **15 fixtures RAM**, uma por célula proposta, removendo apenas os eventos técnicos do snapshot: hidratação recria exatamente 15, recupera posição por um passo adjacente legal e conserva recursos/quest/inventário/recibos. Reentrada sem duplicação. Não são saves históricos ou pessoais.
- **50 adereços existentes de Map015**, incluindo 32 TABLE1, conferidos quanto a frame/offset anteriores; arquivos ativos de Fang Lair e demais mapas/plugins permanecem iguais à base. Não se repetiu uma bateria de Fang Lair.
- Save normal recusado, guardar/carregar exclusivamente RAM, descarte ao título, armazenamento local e IndexedDB controlado preservados. Uma fixture normal de campanha em slot16, criada no perfil descartável antes da sessão, carrega depois com o mesmo estado e Map015 original, sem eventos técnicos. Isso é prova controlada via DataManager, não teste manual da tela de saves ou retomada de partida histórica.
- Foco adicional `OBJECT_PROTO_FOCUS=isolation`: depois de tornar a barra inicialmente oculta e ampliar as asserções de isolamento, conferiu também Game_System.isSaveEnabled=false, controles ocultos com debug=false e descarte de **+123 ouro artificialmente aplicado à fixture**, após os testes de ausência de concessões. O ganho de teste não vem da mesa e não persistiu. Não repetiu os cinco percursos/15 reparos; o resultado combinado anterior cobre esses casos, sem mudança em sua lógica. Hashes de capturas nesse foco apenas referenciam capturas combinadas já existentes, não novas capturas.
- Não houve erro de carregamento ou recurso faltante nas execuções concluídas. Sem navegador/perfil pessoal, limpeza de dados, mudança de namespace, execução original ou aprovação manual inferida. A colisão original do flat não foi observada; o modelo físico é adaptação do projeto.

## Armazenamento e preservação

Uma única worktree/servidor atende aos cinco casos, sem cópias completas por screenshot. Nenhum cache/extrator original foi duplicado. Contrato gerado por `python tools/build-table3-prototype-contract.py`, consultando os caches canônicos em somente leitura; duas gerações posteriores conservaram o mesmo SHA256 `1a6d49f2f3850d24d2a95040ffd2c9793196f9c2cb5226c6e8a01a9e61d666ca`. São gerações somente do contrato técnico, não reconstruções dos mapas da campanha. Prancha por `python tools/review-table3-prototype-captures.py`, sem editar a imagem.

Saídas selecionadas ficam em doc/evidencias/stonekeep-table3-prototipo. Checkpoints interrompidos têm destino identificado `tmp/stonekeep-table3-prototipo`, retenção até conclusão/diagnóstico; após sucesso, o runner retira somente seus checkpoints redundantes. Contextos e servidor dos testes são descartados em finally. A worktree desta proposta permanece protegida até avaliação do contrato, conforme a diretiva de armazenamento.

TABLE1/imagem/contrato, 180 encontros, 70 portas, 22 tesouros, seis refúgios, sete tochas, oito barris, três bagagens, chave/cinco fechaduras/Forçar, pergaminho, MQ02, loot, persistência e saves da campanha permanecem preservados. As cinco TABLE3 continuam não distribuídas. Demais propostas/seleção mundial separadas; Claude pausado; testes manuais/M02-BAL adiados. Pages congelado em `mq02-test-42bd59e`, fonte `42bd59eeae94b13a634d9976557a75d0b357252f`. Sem merge em main/develop, Pages, geração de assets, tag/release, fechamento de Stonekeep/M02 ou início de outra tarefa.
