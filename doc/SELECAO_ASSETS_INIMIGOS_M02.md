# Seleção de próxima pendência de inimigos

Base explícita: develop `4a81915f96eac6f88f3a949152117edd51d11475`; main `37b955b`. Branch própria `feature/arte-inimigos-selecao-m02`, na única worktree seletiva `m02-nbones1`. Referências remotas atualizadas antes da seleção. [Contrato de escopo](../tools/delivery-contracts/inimigos-selecao-m02-v1.json) declarado antes das alterações em `f6ab726`.

**Resultado: seleção concluída; produção visual bloqueada por referência/decisão de identidade. Nenhuma imagem gerada.** A autorização prevê esse resultado quando as prioridades dependem de decisão visual ou referência indispensável. Não se inventou outra espécie, variante ou nova versão para preencher a entrega.

## Pendências curtas, em ordem de prioridade

| Pendência | Imagem/animações | Cadastro e integração | Avaliação/dependência | Decisão desta entrega |
| --- | --- | --- | --- | --- |
| **Servo de Tharn definitivo, MQ02** | Não existe identidade definitiva estabelecida; reaproveita o Esqueleto aprovado, não uma nova espécie confirmada | Funcional na campanha: `ArenaFangCells.retaliation.encounter`, enemy4/troop5. Retaliação e conclusão110 existentes | Espécie/regra de seleção desconhecida; falta referência que associe recurso gráfico ao atacante, ou orientação artística explícita para a adaptação definitiva | **Pendência selecionada**, por pertencer à campanha/marco atual. Briefing visual não finalizável; não gerar anatomia/equipamento por suposição |
| Spellsword masculino do piloto opcional | v02 contém somente espera de combate e pose sul **candidatas**; v01 reprovada. Não há aprovação das duas poses nem animações autorizadas por associação | Cinco ocorrências continuam sem cadastro funcional; piloto fora da campanha e dos requisitos M02 | Aprovação/feedback da v02 existente, não nova geração | Preservar `c653c9d63dc43d55e3611b937e3ecf05e2c1f27e`; não animar, regenerar nem criar couro/variante |
| Aranha, revisão de qualidade | Conjunto ativo aprovado com ressalva; comparação de gerações permanece separada | Ativa em Stonekeep/Fang; não há conjunto ausente | Decisão sobre a proposta já existente, sem novo defeito técnico demonstrado nesta conferência | Não substituir a ativa ou produzir terceira alternativa |
| Criaturas preparadas para M03 | Combate/caminhada já disponíveis para os15tipos/14conjuntos dos registros levantados; novas sete famílias têm avaliação visual adiada | Exemplares técnicos e recursos preparados; distribuição/configuração funcional MQ03 pendente | Avaliação/implementação futura, não falta genérica de arte | Não duplicar assets nem ampliar para outro marco |

**Mage não é pendência de produção selecionável agora:** espera, mapa, caminhada, cajado, conjuração, reação e queda aprovados; conjunto masculino tecnicamente integrado ao piloto debug/RAM. Testes manuais e balanceamento continuam pendentes. Corpos/loot no corpo/reset pertencem ao backlog futuro, não autorizam reabrir arte do Mage ou produzir corpo de mapa nesta tarefa.

## Fundamentação e estado real

- [Matriz de Stonekeep](STONEKEEP_M02_04.md#matriz-operacional-de-assets--nove-espécies): nove espécies com combate/caminhada disponíveis. Mantidas aprovações individuais de Rato, Homem-lagarto, Lobo, Orc, Esqueleto, Minotauro, Ghoul e ressalvas/legado de Goblin/Aranha. Disponibilidade não cria aprovação artística nova.
- [Inventário M02 de Fang Lair](FANG_CELAS_M02_06A.md#inventário-de-criaturas-e-materiais-do-m02): onze espécies distintas, zero conjuntos de combate/patrulha ausentes. Fantasma e Hell Hound ativos; suas avaliações pendentes não autorizam nova versão. O Servo está expressamente fora do censo de espécie confirmada.
- [Pesquisa delimitada do Servo](FANG_CELAS_M02_06A.md#3-servo-de-tharn-após-o-fragmento): TEMPLATE#1392 e guia confirmam a ameaça/ataque, sem identificar criatura. Referências divergem no momento da ocorrência. A hipótese de encontro aleatório não basta para escolher uma espécie. O placeholder Esqueleto é adaptação funcional autorizada, não evidência da identidade original.
- [Catálogo Mage/Spellsword](referencias/CATALOGO_HUMANOS_MAGE_SPELLSWORD.md), [inventário de extrações](referencias/INVENTARIO_EXTRACOES_ORIGINAIS.md) e [consolidação Mage](referencias/CONSOLIDACAO_PESQUISAS_MAGE.md): MAG84 quadros, CHN/LTR72 por família, camadas36. Extração completa é referência, não arte produzida/aprovada. CHN/LTR não fornecem quadros próprios de dano/queda. Nenhum extrator foi reexecutado ou cache duplicado.
- Spellsword: conferido o texto vigente da branch remota `feature/opcional-hammerfell39-spellsword-v02`, que mantém “v02 candidata, aguardando avaliação visual”. Dois candidatos fora de img; nenhuma animação/cadastro funcional. Pesquisa de alinhamento não é aprovação visual.
- [Cobertura M03](GOLEM_DE_FERRO_M03.md#relação-consolidada-de-criaturas-preparadas-para-m03): Lobo da Neve, Golem de Gelo, Warrior, Wraith, Zumbi, Troll e Golem de Ferro já produzidos; reusos M02 disponíveis. Warrior/Knight compartilham visual PLT, com classes distintas. Não se confunde cobertura MAP1 com campanha MQ03 implementada ou aprovação humana.

## Briefing condicionado do Servo — sem geração

| Campo | Evidência/limite |
| --- | --- |
| Fonte original | TEMPLATE#1392 e pesquisa já integrada; nenhum sprite ligado com segurança ao atacante |
| Identidade/anatomia | **Indispensável e ausente**; Esqueleto provisório não autoriza nova criatura ou remodelagem |
| Câmera/orientação | Padrão futuro de combate lateral à esquerda, conforme direção de arte; mapa ortogonal se houver etapa posterior |
| Escala | A definir após identidade/porte; não atribuir corpo humano ou tamanho de Mage por analogia |
| Equipamento | Desconhecido; não adicionar espada, cajado, armadura ou símbolo sem orientação/fonte |
| Primeira etapa visual possível | Somente espera estática, depois de uma identidade/referência sustentada ou adaptação explicitamente orientada |
| Critérios futuros | Correspondência à referência escolhida, acabamento dark fantasy, silhueta legível, proporções/equipamento coerentes, alfa real e apoio/âncora compatíveis; avaliação humana separada |

Não há prompt de geração executado, mestre/candidato novo ou imagem para aprovação nesta entrega. Não se observou o original novamente, não se retomou emulador ou engenharia reversa e não se exigiu teste manual do responsável como condição automática. A lacuna concreta é a identidade visual, não o adiamento do teste integrado. A identificação pode resultar em reuso de um conjunto existente; não está demonstrado que o Servo precise de uma nova espécie ou nova pintura. Uma futura decisão pode usar evidência específica ou assumir uma adaptação artística explicitamente; esta seleção não toma essa decisão.

## Automação e verificações proporcionais

[Conferência estruturada](evidencias/selecao-inimigos-m02/conferencia.json): leitura de blobs Git da base,12 pares ativos de PNG (11espécies M02 + Mage), dimensões, alfa, hashes e contagem dos quadros/movimentos configurados. Todos os pares localizados e decodificados. Também conferidos as30 referências de PNG das15 entradas do catálogo M03 (14 conjuntos visuais segundo o inventário) na base atual, com dimensões/alfa/hash e comparação ao manifesto histórico; sem inferir aprovação. O contrato fixa os hashes/dimensões dos arquivos únicos encontrados. Isso **não mede qualidade visual, articulação, continuidade, aprovação nem comportamento em jogo**. Conferido também o placeholder enemy4/troop5 e o SHA/estado da proposta Spellsword.

A parametrização já existe: `ArenaBattleMotion.enemies` e os `mapVisuals`/catálogos permitem percorrer os recursos por ID, sem uma inspeção manual de caminhos para cada inimigo. Foi suficiente uma consulta de autoria em memória/Pillow sobre os blobs existentes; nenhum novo auxiliar/framework foi necessário. Não se alteraram extratores ou validadores. A proposta de revisão geral de código continua em sua tarefa própria.

```powershell
node tools/verify-delivery.cjs --root . --base 4a81915f96eac6f88f3a949152117edd51d11475 --delivery HEAD --contract tools/delivery-contracts/inimigos-selecao-m02-v1.json --format text
```

[Relatório do verificador](evidencias/selecao-inimigos-m02/verificacao-entrega.json): escopo documental, proteção binária de runtime/dados/img/art e fontes consultadas, propostas declaradas e declaração local do Pages. Não aplicáveis: asset novo, contrato físico, animação nova, cadastro/eventos, reconstrução, navegação/save/load. Não foram executados testes de campanha ou consulta online ao Pages. Ausência de geração não se apresenta como imagem aprovada.

## Preservação e encerramento

Somente esta branch documental publicada, sem merge em main/develop. Uma worktree existente reaproveitada; nenhuma cópia de projeto, perfil ou dependências por captura; zero capturas/extrações novas. Referências/cache local já protegidos permanecem retidos, sem limpeza geral. WARDROBE sem distribuição/nichos físicos pendentes; Spellsword e demais propostas/seleção mundial separados. Pages congelado em mq02-test-42bd59e, fonte42bd59eeae94b13a634d9976557a75d0b357252f. Claude pausado; testes manuais integrados e M02-BAL adiados. Sem deploy, tag/release, balanceamento ou cadastro funcional. Encerrar na seleção/bloqueio, sem iniciar outra criatura ou etapa por associação.
