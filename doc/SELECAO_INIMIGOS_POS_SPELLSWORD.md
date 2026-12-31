# Próximo recorte de inimigos após Spellsword

## Base e alcance

Seleção documental sobre `origin/develop` **8abb19240582cc93599bbf31e4e1c89d7a17c71c**, com referências remotas atualizadas. Branch de avaliação `review/proximo-inimigo-pos-spellsword`; contrato de escopo definido antes da análise em `d4c7689`. Nenhuma produção ou integração autorizada por este relatório.

Mage e Spellsword têm conjuntos visuais completos e integração técnica no piloto opcional, conforme [integração do Spellsword](HAMMERFELL39_SPELLSWORD_INTEGRACAO.md). Poses `c653c9d`, caminhada `03f1d76`, ataque `f52b23d`, conjuração `0dde536`, dano `56f1d51` e queda v02 `bb046de` não são candidatos à regeneração. Queda v01 continua reprovada. Testes manuais e balanceamento pendentes não constituem falta de arte. A frase antiga sobre Spellsword candidato na direção de arte é histórica frente a essas aprovações e à integração; não é uma nova pendência visual.

## Pendências relevantes

Fontes principais: [matriz de nove espécies de Stonekeep](STONEKEEP_M02_04.md#matriz-operacional-de-assets--nove-espécies), [inventário M03 por dungeon](FANG_CELAS_M02_06A.md#preparação-de-assets-do-m03--01122026). Stonekeep registra 180/180 encontros e nove famílias com combate/caminhada disponíveis. Não se identificou ali uma imagem necessária realmente ausente. Disponibilidade não amplia as aprovações documentadas de cada família.

| Prioridade / família | Estado e fonte | Dependência e recomendação |
| --- | --- | --- |
| **1. Lobo da Neve / M03** | Conjunto já produzido e preparado em RAM; avaliação visual adiada. [Pesquisa e contratos](LOBO_DA_NEVE_M03.md). `feature/m03-lobo-neve-assets`, `33024af77a57a4f7da4fd1825527845adda9d772`. | **Avaliar o candidato existente**, sem gerar versão nova. Configuração de Ice Bolt, recompensas e distribuição são pendências funcionais distintas. |
| 2. Golem de Gelo / M03 | Conjunto disponível, avaliação visual adiada. [Pesquisa](GOLEM_DE_GELO_M03.md). `feature/m03-golem-gelo-assets`, `2b67f74f9781b1ca993bf6a60c3c411f8dfd37b9`. | Avaliação futura do existente. Requisito de arma/resistências/distribuição não são falta de PNG. Não gerar variantes. |
| 3. Warrior / M03 | Combate/caminhada preparados; avaliação visual adiada. [Pesquisa](WARRIOR_M03.md). `feature/m03-warrior-assets`, `972d4630025feac454d283e584c1dce6c4c9aee8`. | Avaliar depois; Warrior e Knight são classes distintas, com possível reuso PLT. Cadastro de Knight não prova falta de imagem nem autoriza nova armadura. |
| Aranha / M02 | Visual ativo e comparação de qualidade já produzida, decisão pendente. `feature/qualidade-aranha-geracoes`, `899b71a77cdd940ae0baa44f8945f84d47a30c97`, documento `doc/ARANHA_GERACOES_QUALIDADE.md` nessa branch. | Revisão futura de qualidade; preservar ambos. Preview `doc/evidencias/aranha-geracoes/detalhe-batalha.png`. Primeira composição tem ressalva de seis pernas legíveis em algumas poses; preferência estética não aprova essa falha. Não produzir alternativa nem substituir o ativo. |
| Servo de Tharn / M02 | Identidade original indefinida; Esqueleto provisório já representa o encontro. [Registro da adaptação](FANG_CELAS_M02_06A.md). | Referência/decisão indispensável ausente. Bloqueado para arte definitiva; não inventar espécie nem reabrir investigação extensa. |

Wraith, Zumbi, Troll e Golem de Ferro também estão preparados no inventário M03, com avaliação visual/configuração/distribuição pendentes. Não são quatro lacunas de geração. A lista acima limita a priorização; não inicia essas entregas. O Lobo da Neve foi escolhido pela reutilização comprovada nas duas dungeons M03 e pelo conjunto existente diretamente apresentável; não por uma deficiência visual presumida. M03 não é iniciado funcionalmente por essa seleção.

## Única próxima etapa recomendada: avaliação visual do Lobo da Neve existente

Mostrar ao responsável o conjunto **sem modificá-lo**, na branch e commit `feature/m03-lobo-neve-assets` / `33024af77a57a4f7da4fd1825527845adda9d772`. Os mesmos arquivos permanecem no develop-base; conferir [integridade dos dois mestres e dois atlases](evidencias/selecao-inimigos-pos-spellsword/snow-wolf.json). O arquivo estar em `img/` significa disponibilidade técnica, não aprovação artística.

- [Prancha de combate 1:1](arte/snow-wolf-v01/battle-scale.png), [prancha de mapa 1:1](arte/snow-wolf-v01/walk-scale.png) e [vídeo já registrado de patrulha/combate](evidencias/snow-wolf-v01/patrulha-combate-normal.webm). As pranchas são montagens; o vídeo é evidência histórica do exemplar técnico, não execução feita nesta seleção.
- [Fontes e hashes originais](arte/snow-wolf-v01/sources.json): Snow Wolf, índice4, padrão `swolf0@.cfa`; SWOLF01–06.CFA. ACD.EXE SHA-256 `40dfed48a66154feeda2dc33b9549570b4392874750101f264e7de25ece98a7d`, nomes em `0x36DBE`, animações em `0x3E7FF`. Esta seleção verifica os manifestos versionados; não reextrai nem observa o executável DOS.
- [Prompts e referências realmente usados](arte/snow-wolf-v01/generation.json), [exportações](arte/snow-wolf-v01/exports.json), [descritor](arte/snow-wolf-v01/profile.json). Referência original registrada em `tmp/assets-m02-m03/snow-wolf-original.png`; não duplicada, não distribuída e não exigida como novo insumo de geração.

### Briefing da avaliação, sem produção

**Objetivo:** decidir a identidade e a apresentação do exemplar já preparado de Snow Wolf antes de qualquer revisão, animação adicional ou distribuição.

**Identidade demonstrável nas fontes:** pelagem branca/cinza-azulada, olhos azuis, focinho escuro, corpo longo, rufo forte, cauda baixa. Sem armadura, arma ou adereço. Não é uma simples recoloração do lobo comum. Volume pintado, densidade do pelo, câmera superior/lateral e encenação intermediária são adaptações artísticas; os arquivos originais não comprovam por si só a fluidez dessas interpolações.

**Câmera/orientação e formato existentes:** combate lateral, fonte voltada à direita e espelhamento único pelo consumidor para olhar à esquerda; atlas 768×512, 4×4 quadros de 192×128, apoio y120. Quatro fases em espera/ataque físico/dano/derrota. Mapa ortogonal, atlas 192×256, células 64×64, apoio y62; sul/oeste/leste/norte, três fases por direção. Manter escala aparente do conjunto e compará-la ao lobo comum/personagem nas evidências existentes, sem impor escala humana ou redimensionar os PNGs nesta etapa.

**Critérios humanos:** identidade própria; anatomia e patas nas quatro vistas; articulação real da caminhada; apoio/retorno do ataque; continuidade corpo/cauda entre ações; leitura da pelagem sobre claro/escuro; contraste em escala nativa; ausência de efeito visual confundido com magia implementada. As pranchas existentes usam fundo diagnóstico, não demonstram encaixe num mapa definitivo de neve. Registrar aprovação ou observações por componente; não presumir aprovação conjunta pelo resultado dos hashes.

**Fora do escopo da próxima avaliação:** gerar versões, corrigir arte por antecipação, Ice Bolt/animação de magia, parâmetros, loot, imunidades, distribuição, MQ03, testes completos ou integração. A pesquisa registra Ice Bolt, mas o piloto só tem ataque físico: é pendência funcional e eventual ação visual futura, não autorização para gerá-la agora.

## Consulta mecânica reutilizável e limites

Não existe fonte estruturada geral que certifique aprovações dos sete conjuntos. O catálogo humano não cobre essas espécies. A classificação acima é leitura humana dos documentos citados, não extração por regex. Para reduzir a repetição de existência/hash, o auxiliar pequeno [check-enemy-art-manifest.cjs](../tools/check-enemy-art-manifest.cjs) lê **os manifestos de exportação existentes**, sem criar outro inventário de aprovação:

```powershell
node tools/check-enemy-art-manifest.cjs --root . --ref 8abb19240582cc93599bbf31e4e1c89d7a17c71c --manifest doc/arte/snow-wolf-v01/exports.json --json
```

Aceita os mesmos parâmetros para `ice-golem-v01` e `warrior-v01`; não executa exportadores nem código do commit consultado. Somente blobs Git, caminhos internos, hashes e dimensões de cabeçalho PNG; saída stdout, sem rede, saves, gravações ou reconstrução. `documentaryApproval=unknown` é intencional mesmo quando todos os arquivos passam. Não verifica alfa real, qualidade visual, sincronização ou gameplay. Não lê frases para decidir aprovação. Nenhuma informação ambígua é elevada a aprovação automática.

O contrato [selecao-inimigos-pos-spellsword.json](../tools/delivery-contracts/selecao-inimigos-pos-spellsword.json) permite somente este documento, evidências próprias, auxiliar e contrato. Dados, runtime, imagens/arte e propostas estão protegidos. Resultado em [verificação local](evidencias/selecao-inimigos-pos-spellsword/verifier.json); detalhes de execução em [checks](evidencias/selecao-inimigos-pos-spellsword/checks.json). Distribuição, movimento no navegador, save/load e reconstrução são **não aplicáveis/não executados** nesta seleção documental.

Pages permanece `mq02-test-42bd59e`, fonte `42bd59eeae94b13a634d9976557a75d0b357252f`, sem publicação. Propostas/seleção mundial separadas; WARDROBE indistribuído, nichos pendentes. Claude pausado; testes manuais integrados e M02-BAL adiados. Uma worktree sparse para documentação/ferramentas/dados, sem copiar dependências ou caches; reter durante revisão. Nenhuma limpeza geral, tag/release ou fechamento de marco. **Parar na seleção; aguardar orientação antes de qualquer produção.**
`verify-delivery` inicialmente recusou `audio/**` como alvo protegido inexistente na árvore Git. A referência foi retirada, sem ampliar a allowlist: qualquer alteração de áudio continua fora do escopo e seria recusada. A declaração local do Pages foi conferida; consulta online não requerida e não executada.
