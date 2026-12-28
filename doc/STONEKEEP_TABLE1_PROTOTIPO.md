# Stonekeep — TABLE1: protótipo de ancoragem e colisão

**Imagem aprovada; contrato tecnicamente verificado em cinco colocações RAM, aguardando avaliação.** Referência aprovada: feature/m02-stonekeep-table1-amostra, fb9a9f8500b3011ba92e994d64f65b204b7c78a1. Branch de avaliação: feature/m02-stonekeep-table1-prototipo, baseada nessa entrega (develop base bded0fc). A aprovação visual não é aprovação automática da base, das demais posições ou da distribuição de 32 mesas.

[Contrato completo e consulta local](prototipos/STONEKEEP_TABLE1_PROTO.json) · [resultado combinado](evidencias/stonekeep-table1-prototipo/resultado.json) · [reteste focal de isolamento](evidencias/stonekeep-table1-prototipo/resultado-isolamento.json) · [preservação de pixels/runtime](evidencias/stonekeep-table1-prototipo/preservacao.json).

## Contrato explícito

Os pixels de art/candidates/stonekeep-table1-v01/table1-ew.png foram mantidos byte a byte: SHA256 e811c812d0adfac498384c3f9f22c96f1916a383d70320318a4a5b7f9cf1b1e7. Nenhuma imagem ou orientação nova foi produzida.

- Canvas 96×96, orientação leste–oeste, âncora local(48,96), apoio visível y94. Bbox aprovado(2,51,94,94).
- A coordenada lógica original projetada(x,y) continua no **tile oeste da base**. Esse tile recebe o evento principal com a imagem; o tile(x+1,y) recebe somente o segundo bloqueio nativo.
- A posição nativa do evento principal é ((x+0,5)×48,(y+1)×48). O deslocamento visual é **(+24,0)px**, levando a âncora da imagem para ((x+1)×48,(y+1)×48), entre as duas colunas. O evento lógico não é deslocado.
- Origem do canvas no mundo: (48x,48(y−1)). A parte opaca aparece de(48x+2,48y+3) até(48x+94,48y+46). Assim, o apoio termina 2px acima da borda inferior do piso, sem recortar as pernas ou incluir o teto.
- **Base física declarada: {(x,y),(x+1,y)}**, retângulo de96×48px no mundo, equivalente ao rect local(0,48,96,48) do canvas. Não é calculada do alfa. A região transparente entre as pernas não vira passagem sob a mesa; a metade superior transparente do canvas não bloqueia o tile ao norte.
- Os dois eventos são estáticos, prioridade normal, through=false e lista vazia de comandos. Não basta bloquear apenas o evento da imagem. Não há interação, loot ou concessão.

Reuso técnico: os bloqueios usam Game_Event e colisão nativa como os objetos existentes; o deslocamento usa o renderOffset já consumido por Arena_RihadDecor. O cadastro M02 ativo não tem uma base multicélula dessa peça: a compilação e a hidratação de dois eventos ficaram em um **adaptador técnico localizado**, fora de plugins.js, sem refatorar ou modificar plugins ativos.

O PNG único é copiado 1:1 para um bitmap 288×384 em RAM, com 12 quadros iguais apenas para o enquadramento nativo de character96×96. Não é animação, não é variante, não é arquivo novo em img/. O bitmap reservado mantém-se em memória durante a saída de cena, para não solicitar um arquivo de personagem inexistente.

## Casos e projeções conferidas

Projeção vigente: Map015=(3+3×(89−MIFx),3+3×MIFy); o eixo original X está espelhado. Consulta ao inventário existente e às regiões/eventos de Map015, sem investigar outros volumes. Todos os apoios selecionados são piso seco/região4, sem evento anterior sobre a base. Nenhuma parede foi aberta.

| Caso | MIF | Ponto lógico Map015 | Células bloqueadas | Eventos temporários RAM | Capturas |
| --- | --- | --- | --- | --- | --- |
| Área aberta, anel livre | (38,39) | (156,120) | (156,120),(157,120) | 860/861 | [Norte](evidencias/stonekeep-table1-prototipo/mif38-39-norte.png) · [Sul](evidencias/stonekeep-table1-prototipo/mif38-39-sul.png) |
| Junto à parede leste | (32,13) | (174,42) | (174,42),(175,42) | 862/863 | [Norte](evidencias/stonekeep-table1-prototipo/mif32-13-norte.png) · [Sul](evidencias/stonekeep-table1-prototipo/mif32-13-sul.png) |
| Sequência, mesa leste | (48,38) | (126,117) | (126,117),(127,117) | 864/865 | [Norte](evidencias/stonekeep-table1-prototipo/mif48-38-norte.png) · [Sul](evidencias/stonekeep-table1-prototipo/mif48-38-sul.png) |
| Sequência, mesa central | (49,38) | (123,117) | (123,117),(124,117) | 866/867 | [Norte](evidencias/stonekeep-table1-prototipo/mif49-38-norte.png) · [Sul](evidencias/stonekeep-table1-prototipo/mif49-38-sul.png) |
| Sequência, mesa oeste | (50,38) | (120,117) | (120,117),(121,117) | 868/869 | [Norte](evidencias/stonekeep-table1-prototipo/mif50-38-norte.png) · [Sul](evidencias/stonekeep-table1-prototipo/mif50-38-sul.png) |

Os IDs860–869 só existem na cópia RAM e não estão reservados na campanha. O adaptador exige 860 slots de origem para recusar uma base incompatível, em vez de sobrescrever eventos. A cópia conserva integralmente os eventos 0–859 e os seis planos de tiles. Não altera o JSON original nem seus metadados em disco.

Na parede leste, a célula176,42 já é sólida: não existe aproximação leste. Foram testadas as cinco bordas acessíveis da base, norte/sul/oeste, e o contorno em U; a parede permaneceu sólida. Nos demais casos há seis bordas de entrada testadas, cobrindo os quatro lados. Área aberta significa anel adjacente livre, não ausência de qualquer parede no restante da sala.

Na sequência, centros lógicos distam 3 tiles e bases ocupam 2: ficam livres as colunas **122 e 125**, uma célula de 48 px entre cada par, sem propagação de bloqueio ao espaço intermediário. [Passagem122](evidencias/stonekeep-table1-prototipo/sequencia-intervalo-122.png) · [passagem125](evidencias/stonekeep-table1-prototipo/sequencia-intervalo-125.png). O rótulo do topo identifica o caso selecionado; essas duas capturas centralizam o conjunto para mostrar o intervalo.

Portas/objetos próximos constam do contrato; nenhum coincide com as novas bases ou foi movido. Os testes locais respeitam o estado nativo dos obstáculos. Não foi repetido o percurso de todas as 70 portas nem a campanha.

## Acesso técnico local

Na worktree desta branch, executar com Node:

    node tools/serve-stonekeep-table1.cjs

Se o alias node do sistema não estiver configurado, o binário já disponível neste ambiente pode ser usado no PowerShell:

    & 'C:\Users\hplea\.cache\codex-runtimes\codex-primary-runtime\dependencies\node\bin\node.exe' tools/serve-stonekeep-table1.cjs

Abrir http://127.0.0.1:8781/ em perfil descartável. O servidor liga somente em loopback; não ocupa nem modifica o servidor canônico 8774. TABLE1_PORT permite escolher outra porta técnica explicitamente. Ctrl+C encerra apenas essa instância.

Acesso pelo hub existente: **Testes / Debug → Campanha e mapas → Stonekeep · TABLE1 aprovada / protótipo RAM**. A barra desta página oferece entrada equivalente, cinco pontos de inspeção, Guardar/Carregar RAM, Reentrar e Título. Não é um novo sistema de laboratório ou de saves: utiliza ArenaContinuation. Não usar Novo Jogo para esta inspeção.

O servidor injeta contrato/adaptador apenas no HTML servido para este ensaio. index.html, plugins.js e perfil público continuam iguais. Com debug=false, a barra/entrada não são disponibilizadas e a tentativa de iniciar é recusada. Nenhuma ligação foi acrescentada à campanha ou ao mapa mundial.

Ao entrar, Map015 é **clonado em RAM**, para manter paredes, portas e geometria reais. Só cinco mesas são acrescidas nessa cópia; isso não é distribuição na campanha. Inimigos existentes ficam congelados para a inspeção local, sem alteração de espécie, recompensa ou estado persistente. O protótipo não é uma prova de combate.

Slots normais ficam bloqueados pelo laboratório já existente. Guardar/carregar é exclusivamente RAM. Sair ao título descarta a sessão; recarregar o mapa sem o modo técnico recebe o Map015 original, com 860 slots e sem mesas. Não há acesso ou migração de saves pessoais e não se limpa armazenamento.

## Verificações e correções do adaptador

Reprodução automatizada: node tools/test-stonekeep-table1-prototype.cjs, com Playwright/Chrome. Servidor próprio em porta livre e contextos descartáveis; não usa o perfil pessoal.

Resultado combinado:
- Cinco colocações, bloqueio dos dois tiles por tentativas nativas de movimento, anéis/contorno acessíveis e retorno. Nenhum bloqueio fora da base declarado ou passagem através da peça.
- Intervalos 122/125 percorridos nos dois sentidos. Escala/frame 96×96 e offset exato 24 px conferidos; canvas/apoio alinhados sem reamostrar o desenho.
- Ordenação nativa dos sprites verificada ao norte e ao sul. O jogador ao norte fica antes da mesa na ordenação; ao sul fica depois. Com a imagem aprovada, o topo opaco começa 3 px dentro da base, sem cobrir artificialmente o personagem no tile norte; a sobreposição sul respeita a prioridade normal.
- Dez fixtures sintéticas, uma sobre cada célula da base, com os eventos técnicos ausentes: hidratação recria exatamente 10 eventos e move o personagem por um passo legal para piso adjacente. Não há duplicação na reentrada. Recursos, inventário, recibos e estados da fixture mantidos.
- Saves normais recusados, descarte ao título, armazenamento persistente inalterado, ausência de adaptação ao carregar Map015 fora da sessão e entrada recusada com debug desabilitado.
- Duas compilações da cópia idênticas; origem/tiles/eventos anteriores preservados. Sem erros ou recursos faltantes na execução combinada final.

Uma execução inicial detectou erro real do adaptador na saída: o sprite sintético era solicitado após a sessão ser descartada e o loader tentava img/characters/!$__StonekeepTable1Technical.png. Correção localizada: manter o bitmap reservado desse nome técnico durante o teardown. Os demais nomes usam o loader nativo; nenhum PNG foi adicionado ou redesenhado. O reteste focal de isolamento passou, seguido de nova verificação combinada completa.

Durante a instrumentação do teste houve também ReferenceError de process no contexto da página, sem defeito da campanha: uma variável de ambiente do runner foi inserida por engano no callback do navegador. Foi corrigida no teste, sem enfraquecer expectativas, e a execução combinada foi repetida. Resultados interrompidos não são contados como aprovação.

Capturas identificadas como técnicas foram inspecionadas na escala real quanto a apoio, margens, pernas, parede e jogador. Automação/inspeção técnica não representam aprovação manual do contrato pelo responsável.

## Limites e recomendação

A imagem continua aprovada e íntegra. A base 2×1 com offset +24 é tecnicamente viável nestes cinco casos e não exigiu mudança artística. **Não extrapolar automaticamente para as 32 ocorrências.** Nenhum evento de mesa foi adicionado à campanha: cobertura segue 18/194 adereços representados, com TABLE1 pendente de colocação.

Após a avaliação deste contrato, a futura distribuição deve passar pelo cadastro/gerador M02 com células físicas explícitas e enquadramento compatível, conferindo cada posição antes de reservar IDs. O adaptador de servidor/laboratório não deve ser copiado automaticamente para o runtime público. Onde houver conflito com parede, porta ou outro objeto, registrar a ocorrência; não mover o ponto lógico, abrir geometria ou regenerar a imagem por conveniência. Não produzir TABLE3 ou outra orientação por associação.

Main/develop, mapas, assets ativos, dados/formatos de save, recompensas, 180 encontros, 70 portas, 22 tesouros, seis refúgios, sete tochas, oito barris, três bagagens, chave/cinco fechaduras/Forçar e MQ02 permanecem preservados. Os objetos de Fang Lair não receberam alteração. Diagnósticos bloqueados não foram reabertos. Demais propostas e seleção do mapa mundial separadas; Claude pausado.

Pages congelado em mq02-test-42bd59e, fonte 42bd59eeae94b13a634d9976557a75d0b357252f. Sem integração em develop/main, publicação no Pages, tag/release, fechamento de Stonekeep/M02 ou início de outra tarefa. Avaliação manual do contrato e testes integrados continuam pendentes, sem aprovação presumida.
