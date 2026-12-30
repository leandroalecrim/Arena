# Stonekeep — protótipo isolado NBONES1

**Imagem de `c5e7ab96f020c08d6bf3bae1bc35b990316c2dde` aprovada pelo responsável.** Aprovação restrita à imagem/proporções/transparência96×96, desenho80×32. [Decisão registrada](evidencias/stonekeep-nbones1-prototipo/aprovacao-imagem.json). A amostra anterior mantém seu registro histórico; não foi reexportada, espelhada, recortada ou regenerada. **Contrato físico/transitabilidade e distribuição não aprovados.** Esta branch termina aguardando essa decisão.

Branch `feature/m02-stonekeep-nbones1-prototipo`, base inicial explícita `c5e7ab96f020c08d6bf3bae1bc35b990316c2dde`. Mesma única worktree seletiva `m02-nbones1`, retida para avaliação; fonte aprovada e demais branches preservadas. Main/develop não recebem ferramentas, documentação ou eventos deste protótipo.

## Evidência e adaptação

Original: NBONES1.IMG51×24, flat3/MAP1`0x8003`,16 ocorrências confirmadas no inventário e camadas em cache. A linha no INF consultado é `nbones1.img`, sem marcador ITEM específico nessa definição. A extração identifica uma pilha irregular de ossos e áreas verdes; não demonstra altura física, colisão ou travessia no executável original. A falta de um marcador não é prova de ausência de colisão. Não se repetiu investigação do emulador nem se deduziu física por textura/alfa.

A proposta de chão transitável preserva circulação e leitura dos personagens na adaptação em grade. SKEL01/SKEL03 ativos fornecem contratos técnicos de desenho inferior/frame único, **não aprovação herdada da física NBONES1 nem comprovação do original**. O volume pintado da pilha é interpretação artística já aprovada; tornar o adereço não sólido continua decisão separada para avaliação.

## Contrato efetivamente testado

[Contrato técnico RAM](prototipos/STONEKEEP_NBONES1_PROTO.json):

- PNG aprovado96×96, desenho80×32/bbox alfa`[8,62,88,94]`, escala1 e âncora local `(48,96)`.
- Coordenada MIF projetada em **tile lógico oeste `(x,y)`**: `x=3+3*(89−MIF.X)`, `y=3+3*MIF.Y`. A coordenada não foi movida.
- Offset visual **(+24,0)px** resolve a largura par. Âncora mundial `(48*(x+1),48*(y+1))`; origem do canvas `(48*x,48*(y−1))`.
- O desenho ocupa de `48*x+8` a `48*x+88`, e de `48*y+14` a `48*y+46`: dois tiles visuais `(x,y),(x+1,y)`, com8px laterais e2px inferiores livres. Apoio inferior y94; último pixel y93.
- **Nenhuma célula sólida**, por hipótese explícita, não por máscara alfa/retângulo. Um evento visual no tile oeste, prioridade0/abaixo dos personagens (`z=1`), through=true, sem collider na segunda célula.
- Frame inteiro96×96, sem animação/movimento autônomo; comandos somente terminador0. Sem mensagem, coleta, loot ou concessões. Não é sistema de corpos.

O alfa foi usado somente para enquadramento/limites visuais. Ordenação, física e posição lógica são parâmetros independentes.

## Casos e resultados

[Preflight estático das16 origens](evidencias/stonekeep-nbones1-prototipo/preflight.json): nenhuma célula visual com região incompatível, bloqueio de piso estático ou evento existente na própria extensão2×1. Isso **não certifica visualmente as16 colocações**. Onze origens ficam sem travessia/inspeção de navegador, identificadas no contrato técnico. Não foram reservados eventos da campanha.

| MIF → Map015 | Evento só RAM | Caso distinto e resultado executado |
| --- | ---: | --- |
| (55,4) → (105,15) | 958 | Piso cinza mais claro, parede leste. Travessias e retorno nas duas células; desenho dentro do piso. Contraste menor que no piso castanho, sem alteração da imagem aprovada. |
| (13,8) → (231,27) | 959 | Piso escuro aberto. Passagem E/O e N/S nas duas células e ordenação sob o personagem preservadas. |
| (11,14) → (237,45) | 960 | Tesouro839 ao norte, inimigo804 ao sul. Aproximações/eventos preservados; pressionar ação sobre a peça não coletou nem concedeu nada. |
| (11,29) → (237,90) | 961 | Parede leste e SKEL03 ativa952 a noroeste. Não houve sobreposição entre adereços ou alteração de frame/offset da SKEL03. |
| (12,20) → (234,63) | 962 | Duas células secas junto à água leste. Desenho permaneceu no piso, sem invadir água nem alterar regiões/natação. Não foi testada uma nova regra de travessia aquática. |

IDs958–962 são temporários: fonte958slots, clone963slots. Não constituem reserva para distribuição futura. Somente cinco eventos técnicos foram adicionados à RAM; não foram colocadas16 ocorrências nem reconstruído Map015. Duas compilações RAM idênticas preservaram tiles, regiões e eventos anteriores.

[Resultado do navegador](evidencias/stonekeep-nbones1-prototipo/resultado.json), Chrome159.0.8154.113, contexto descartável:

- **60 passos nativos executados no navegador**, com uma chamada `moveStraight` por passo e espera da animação no loop normal do motor, sem through no jogador nem aceleração manual de `updateMove`. Cada caso percorreu E/O e retorno, e N/S e retorno nas duas colunas. Posicionamento técnico foi usado apenas no início de cada rota. Isso não é percurso legítimo da campanha ou teste completo de entrada por teclado.
- Norte, sobre a célula oeste, sobre a célula leste e sul: frame, âncora, offset, prioridade e ordenação conferidos. Fixture visual de inimigo também ficou acima do adereço, sem encontro, patrulha ou combate.
- Ação nas duas células sem mensagem/concessão. Itens, ouro, recursos, quests, fontes/recibos e self-switches preservados por caso. Registros normais de área/inimigo não foram confundidos com recompensa ou exigidos artificialmente iguais entre regiões.
- **10 cargas RAM**, uma sobre cada célula visual dos cinco casos: posição mantida, nenhum reparo e cinco eventos técnicos, sem duplicação. Reentrada também manteve cinco.
- Os74 adereços ativos mantiveram frames/offsets:32TABLE1, cincoTABLE3, dezSKEL01, noveSKEL03, sete tochas, oito barris e três bagagens.
- Save normal recusado na sessão; guardar/carregar apenas RAM. Saída ao título descartou ganho artificial de fixture, não gravou armazenamento e permitiu retomar a fixture normal anterior sem perda de estado. Hashes de localStorage e marcador IndexedDB do **perfil descartável** iguais antes/depois; nenhum save pessoal foi acessado.
- Debug desabilitado recusou a entrada. Nenhuma ligação com mapa mundial/campanha. Zero erro JavaScript ou recurso faltante na execução concluída; servidores/contextos encerrados em finally.

[Limites e tentativas preliminares do harness](evidencias/stonekeep-nbones1-prototipo/limites-harness.json): nome sintético inicialmente longo corrigido somente na fixture; uma espera por coordenada exata após tecla expirou. O protocolo final usa movimento nativo dirigido com animação normal. Não se atribuiu erro à geometria nem se alterou o jogo para aprovar o teste. **Teclado bruto, física original, testes manuais integrados, balanceamento e11 colocações restantes não foram certificados.**

## Evidências selecionadas

Capturas reais do canvas do navegador, identificadas como técnicas; não são montagens usadas como prova de movimento:

- [Piso claro e parede](evidencias/stonekeep-nbones1-prototipo/mif55-4-contexto.png).
- [Sobre o adereço no piso escuro](evidencias/stonekeep-nbones1-prototipo/piso-escuro-sobre-adereco.png).
- [Proximidade do tesouro](evidencias/stonekeep-nbones1-prototipo/mif11-14-contexto.png).
- [Composição com SKEL03](evidencias/stonekeep-nbones1-prototipo/mif11-29-contexto.png).
- [Borda de água preservada](evidencias/stonekeep-nbones1-prototipo/mif12-20-contexto.png).
- [Fixture visual de inimigo](evidencias/stonekeep-nbones1-prototipo/ordenacao-inimigo-fixture.png).

Não se identificou impedimento técnico nos cinco casos. Recomenda-se o contrato acima como adereço transitável, sujeito à aprovação do responsável. Menor contraste no cinza é ressalva de leitura, sem reabrir a arte. A análise estática das outras11 posições não substitui sua futura conferência de distribuição.

## Automações e acesso técnico

```powershell
node tools/check-stonekeep-family.cjs --ref c5e7ab96f020c08d6bf3bae1bc35b990316c2dde --family NBONES1.IMG --expected 16 --state proposal
node tools/check-stonekeep-nbones1-prototype.cjs
node tools/check-stonekeep-nbones1-prototype.cjs --json
$env:NODE_PATH='C:\Users\hplea\.cache\codex-runtimes\codex-primary-runtime\dependencies\node\node_modules'
node tools/test-stonekeep-nbones1-prototype.cjs
node tools/serve-stonekeep-nbones1-prototype.cjs
```

Node e Playwright/Chrome já instalados foram reutilizados; não houve instalação ou cópia de dependências. O runner escreve somente em `tmp/stonekeep-nbones1-prototipo`; evidências selecionadas foram copiadas explicitamente para a pasta documental. Comandos de conferência estática escrevem somente stdout. Não fazem merge, publicação, aprovação ou agendamento.

Prévia: iniciar o servidor acima, abrir **http://127.0.0.1:8787/** em perfil descartável → **Testes/Debug → Campanha e mapas → Stonekeep · NBONES1 / protótipo RAM**. Barra técnica permite casos, Guardar/Carregar RAM, Reentrar e Título. `OBJECT_PROTO_PORT` pode escolher porta; Ctrl+C encerra somente essa instância. Não usar save pessoal nem Novo Jogo como acesso à peça. O teste encerrou seus servidores; não foi deixado serviço permanente.

Reuso explícito de SKEL03`b04f788`: adaptador de chão, clone RAM, hidratação, ArenaDebugHub/ArenaContinuation e padrão do runner; os protótipos anteriores não foram refatorados. O pequeno servidor serve o runtime de blobs Git fixados em `c5e7ab9`, evitando outra cópia completa na worktree seletiva. Injeta somente o adaptador `tools/prototypes/stonekeep-nbones1-object.js` no HTML servido; index/plugins/mapas ativos não mudam. Encontros ficam pausados apenas na sessão técnica, sem alterar seus dados.

[Contrato específico de verificação](../tools/delivery-contracts/stonekeep-nbones1-prototype-v1.json) declarado em `ff1f91b` antes das alterações. [Relatório local](evidencias/stonekeep-nbones1-prototipo/verificacao-entrega.json) identifica o commit avaliado. Uso:

```powershell
node tools/verify-delivery.cjs --root . --base c5e7ab96f020c08d6bf3bae1bc35b990316c2dde --delivery HEAD --contract tools/delivery-contracts/stonekeep-nbones1-prototype-v1.json --format text
```

Runtime, mapas, imagem/mestre aprovados, documentação histórica e caminhos declarados de propostas protegidos. Critérios de distribuição não aplicáveis; o relatório estático não executa nem certifica os testes de navegador descritos acima. Avaliação humana ainda decide transitabilidade/contrato, legibilidade e futuras colocações. Imagem aprovada não se converte em aprovação automática desses pontos.

Retenção: uma worktree retida enquanto aguarda decisão, com referência aprovada e cache focal anterior preservados. Uma pasta técnica de saídas, sem cópias de mapa/projeto por caso; nenhuma limpeza geral. WARDROBE continua sem distribuição/nichos físicos pendentes; demais propostas e seleção mundial separadas. Pages congelado em `mq02-test-42bd59e`, fonte `42bd59eeae94b13a634d9976557a75d0b357252f`. Claude pausado; testes integrados e M02-BAL adiados. Sem merge em main/develop, geração de arte, Pages, tag/release ou fechamento de Stonekeep/M02.
