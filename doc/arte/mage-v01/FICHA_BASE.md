# Mage 0MAG — ficha-base v01 (antes da geração)

**Atualização posterior — integração técnica:** queda `aa07867` aprovada explicitamente pelo responsável, completando as sete aprovações. Assets anteriores intactos; Mage disponível exclusivamente no piloto RAM (Enemy19/Troop20). Estado, parâmetros, testes e limites em [HAMMERFELL_DUNGEON39_PILOTO.md](../../HAMMERFELL_DUNGEON39_PILOTO.md#estado-operacional--mage-masculino-integrado-tecnicamente). Os estados de candidata e escopos das entregas abaixo são registros históricos, sem reescrita de geração/exportação. Avaliação manual funcional e balanceamento seguem adiados.

22/12/2026. Ficha fixada antes da geração, conforme a [direção de arte](../../DIRECAO_DE_ARTE.md#referências-e-continuidade). **Espera/identidade `40e93c6`, mapa `0eb7f7e`, caminhada `a8ad2fb`, ataque `75115c0`, conjuração `a95c367` e reação ao dano `ff04d69` aprovados explicitamente pelo responsável.** A aprovação da reação foi dada no pedido de queda, sem reescrever seus registros históricos de candidata nem revisar assets anteriores. **Queda candidata aguardando avaliação visual**; não há cadastro funcional. Fontes: [pesquisa](../../MAGE_HAMMERFELL39_PESQUISA.md). Históricos: [espera](generation.json), [mapa](map-generation.json), [caminhada](walk-generation.json), [ataque](staff-attack-generation.json), [conjuração](cast-generation.json) e [reação](hurt-generation.json); queda: [prompt](fall-generation.json), [chamadas](fall-calls.json) e [exportação](fall-exports.json). Produção pelo Codex.

## Escopo

Um personagem. Todos os assets anteriores aprovados permanecem intactos. Esta entrega autoriza somente uma queda de combate desde a postura à esquerda até a acomodação imóvel. Sem regra de derrota, remoção, respawn, corpo para mapa, sangue, efeitos, variante ou cadastro. A feminina (1MAG) é possibilidade futura, dependente de decisão do responsável.

## Referências por papel

| Papel | Arquivo | O que vale | O que não vale |
| --- | --- | --- | --- |
| 1. Original (identidade) | `tmp/mage-amostra/consulta-identidade.png` e `consulta-masculina.png`, recriáveis com `tools/check-mage-hammerfell39-sources.py`; ignoradas, não distribuíveis | Silhueta, capuz, capa, faixas, cores, barba, cajado | Resolução baixa e pixels: não copiar |
| 2. Estilo | `img/enemies/Arena_Combat_orc_v01.png` (combate aprovado) e `img/enemies/Arena_Combat_warrior_v01.png` (avaliação visual adiada) | Pintura, desgaste, luz, escala | Anatomia, espécie, placas, elmo, escudo, cores |
| 2b. Câmera do mapa | `img/characters/$Arena_warrior_walk_v01.png` (avaliação visual adiada) | Câmera superior e formato | Todo o resto |
| 3. Continuidade | Esta ficha; mestre de mapa aprovado como referência principal da caminhada e mestre de combate aprovado para detalhes | Identidade, roupa e proporções; câmera conforme a categoria | Não converter a câmera de batalha em câmera de mapa |

**Não usar:** Spellsword v01 (reprovado), Spellsword v02 (aguardando avaliação), Thelen Kaarn e NPCs de Winterhold (outras identidades).

## Identidade fixa

| Item | Fato do original | Interpretação permitida |
| --- | --- | --- |
| Corpo | Homem idoso, proporções naturais, corpo coberto pelo manto | Magro, ereto, sem corcunda |
| Pele | Clara segundo a UESP; nos pixels, tom médio e quente | Pele clara envelhecida, sem marcar raça ou região |
| Rosto | Barba branca curta e cheia, bigode branco | Traços severos, olhos fundos, sem cicatriz ou olhos brilhantes |
| Cabelo | Branco, visível só na borda interna do capuz | — |
| Capuz e capa | Azul-petróleo escuro, peça contínua; capa longa e aberta na frente, até perto dos pés | Lã pesada, barra gasta, forro quase preto-azulado |
| Manto | Vermelho-escuro, até os pés; mangas largas com ponta caída no punho | Tecido fosco, desbotado, com dobras pesadas |
| Faixas | Azuis, cruzadas em V no peito e descendo em duas tiras verticais até a barra | Tecido canelado, sem símbolo ou runa |
| Cintura | Faixa escura e estreita | Couro ou tecido escuro, sem fivela chamativa |
| Pés | Calçado marrom-avermelhado, quase sempre coberto | Bota simples de couro |
| Mãos | Nuas | — |
| Cajado | Vara longa, reta, fina e escura, sem ponteira | Madeira gasta, na mão direita anatômica |
| Ausências | Sem armadura, escudo, chapéu pontudo, gema, livro, joias, insígnia ou efeito mágico | — |

O broquel é equipamento possível apenas com a adaga e não aparece nos sprites: não desenhar.

Paleta de direção (não rígida), com os tons medidos em `01MAGWLK` quadro 0: capa #192D41–#1C4B68, forro #181E2D, manto #410E15–#6A0507, cinto #262632, barba e cabelo #8894A3–#AEBECD, pele #9C6854–#BB9477. Cajado #5C4232 escurecido, da paleta do projeto. Reduzir levemente a saturação do vermelho, sem levá-lo ao marrom.

## Contratos de saída do Mage (conferir o consumidor, não copiar medidas do Warrior)

| Uso | Célula | Apoio | Altura do corpo |
| --- | --- | --- | --- |
| Combate, espera, voltado à esquerda | 192×160 | y=152 | ~88 px, do topo do capuz à barra |
| Mapa, parado, voltado ao sul | 64×80 | y=76 | ~52 px, do topo do capuz à barra |
| Caminhada aprovada, quatro direções | 64×80 por quadro; folha 192×320 | y=76 | 51–52 px ocupados, escala proporcional comum por linha |
| Ataque com cajado aprovado à esquerda | 192×160 por quadro; faixa 768×160 | y=152 | Densidade de corpo em repouso 88 px; leve flexão no golpe, sem escala pelo cajado |
| Conjuração aprovada à esquerda | 192×160 por quadro; faixa 768×160 | y=152 | 87–88 px ocupados, densidade comum; cajado na direita e gesto na esquerda |
| Reação ao dano aprovada à esquerda | 192×160 por quadro; faixa 768×160 | y=152 | 87–88 px ocupados; densidade comum, base fixa e recuo articulado |
| Queda candidata desde a esquerda | 192×160 por quadro; faixa 1152×160, seis fases | y=152 | Densidade comum de corpo ereto88px; deitado não é reescalado à altura da célula |

**Atenção na exportação:** o exportador do Spellsword escala pela altura total da silhueta. Se o cajado passar do capuz, o corpo encolhe. Por isso o prompt mantém a ponta do cajado abaixo do topo do capuz; se ela passar, escalar pelo corpo, não pelo cajado.

Transparência real, sem piso, sombra projetada, texto ou moldura. Mestres em `art/masters/mage-v01/` e candidatos em `art/candidates/mage-v01/`, fora de `img/` até aprovação.

## Correções anteriores que valem aqui

1. Pintura digital figurativa gerada por imagem; **nunca desenho por código**.
2. Materiais legíveis: lã, tecido e madeira com desgaste, não superfícies lisas. A malha do Spellsword v01 parecia tecido; aqui o risco é o manto virar uma mancha única.
3. Volume pintado, com luz suave da parte superior esquerda; sem preto uniforme.
4. Pose com peso e pega firme; câmera de mapa superior, não frontal chapada.
5. Ficha, estilo fixo e três referências antes de gerar; papel de cada imagem declarado no prompt.
6. Informar o estado real das referências: Orc aprovado, Warrior adiado. Conferência técnica não é aprovação.
7. Pranchas em 1:1, sem cortar o topo da figura e com ampliação proporcional.
8. Uma amostra por vez; não iniciar variantes antes da avaliação.

A direção Redguard dos NPCs de Hammerfell não se aplica: o original não dá identidade regional a este inimigo.

## Critérios de aceite

- Reconhecível em 1:1 como o mago de capuz azul e manto vermelho do original.
- Capuz, capa, faixas em V e manto separados por valor e cor em 88 px.
- Acabamento equivalente ao do Orc na mesma escala, sem leitura de vetor, pixel art ou cartoon.
- Barba visível dentro do capuz; rosto não some na sombra.
- Cajado reto, inteiro, preso à mão direita anatômica e acima da linha de apoio.
- Não confundível com Thelen Kaarn nem com um mago genérico de chapéu pontudo.
- Espera, mapa, caminhada, ataque, conjuração e reação aprovados separadamente. Queda exige avaliação própria na prancha 1:1 e prévia externa; nenhuma aprovação implica cadastro, derrota, corpo de mapa ou loot.

## Caminhada candidata — contrato conferido

Linhas nativas 2/4/6/8 = sul/oeste/leste/norte. Três padrões 0/1/2; ciclo do MV 0→1→2→1; parado usa 1. O sul central reutiliza **os pixels exatos** do candidato estático aprovado. Os dois contatos sul e os nove quadros das demais direções vieram de pintura gerada, sem espelhamento, interpolação, deformação de poses ou deslocamento de uma imagem rígida para fingir passos. Cajado sempre à direita anatômica: sul à esquerda da imagem; norte à direita; oeste no braço distante; leste no braço próximo.

O cajado durante a caminhada é **adaptação de continuidade**, pois os recursos `MAGWLK` originais têm mãos vazias. Nada foi novamente observado no DOS. Não atribuir raça ou identidade regional. [Processo, prévias e limitações](../../MAGE_HAMMERFELL39_PESQUISA.md#caminhada-candidata--quatro-direções).

## Ataque com cajado — candidata

Uma sequência de quatro fases: preparação, aceleração, contato e retorno. `MAGSTF` orienta o golpe com duas mãos, sem copiar sua câmera frontal; não produz gesto de conjuração. Mão direita conserva o cajado, esquerda ajuda durante o golpe e solta no retorno. Sem broquel: a pesquisa só o permite com adaga. As poses e registros históricos da caminhada acima continuam intactos; sua aprovação posterior está no topo.

A espera aprovada é usada **sem alteração** nos extremos das prévias. Tempos demonstrativos 12/12/10/14 atualizações, derivados do contrato ativo do Warrior; não são timing original confirmado do Mage nem cadastro. [Processo, pranchas e limitações](../../MAGE_HAMMERFELL39_PESQUISA.md#ataque-com-cajado--candidata-isolada).

## Conjuração — candidata, adaptação deliberada

Gesto próprio autorizado pelo responsável: preparação, concentração, palma de liberação e retorno. `MAGSPL` é referência visual de gesto, **não comportamento original confirmado**; câmera frontal, pixels e efeitos não são transferidos. Cajado permanece na mão direita anatômica; apenas a mão esquerda livre gesticula, passando à frente da direita quando necessário. Sem projétil, brilho, explosão ou elemento mágico no personagem.

Ponto proposto de liberação: **quadro 2, atualização 22, palma na célula (69,83)**. É registro visual externo; `impact:null`, sem pausa de lançamento, habilidade ou efeito funcional. Tempos demonstrativos 10/12/10/12 atualizações. [Processo e limites](../../MAGE_HAMMERFELL39_PESQUISA.md#conjuração--candidata-isolada). Arquivos e rótulos históricos do ataque permanecem intactos; sua aprovação posterior está no topo.

## Reação ao dano — candidata, adaptação deliberada

Uma reação breve à frente: início do impacto, recuo moderado, recuperação e retorno. Voltado à esquerda, tronco/cabeça recuam para a direita mantendo quadril e pés apoiados; o braço esquerdo vazio se recolhe e relaxa. Cajado segue preso à direita anatômica durante todo o ciclo. Não há translação acumulada, queda, perda da arma ou efeito de dano incorporado.

As famílias originais examinadas não têm quadros próprios dessa reação; trata-se da adaptação autorizada em [HUM-F02](../../HUMANOS_DANO_DERROTA_ORIGINAL.md#backlog-futuro-das-adaptações--sem-marco-atribuído), somente sua parcela visual do Mage. Timings candidatos 5/7/8/10 atualizações (~500ms), `impact:null`; sem interrupção, invulnerabilidade ou regras de dano. [Processo e limites](../../MAGE_HAMMERFELL39_PESQUISA.md#reação-ao-dano--candidata-isolada). Manifestos e pranchas anteriores seguem como histórico; aprovações posteriores estão no topo.

## Queda — candidata de combate, adaptação deliberada

Uma queda em seis fases: perda de apoio, descida, apoio da mão esquerda, contato lateral, acomodação e pose imóvel. Cajado mantido na direita até o chão; não há soltura nem corpo de mapa produzido. Sem quadro próprio do original nas famílias examinadas, a coreografia é adaptação autorizada, não reprodução literal.

Um único fator88/498 para as seis pinturas; envelopeX42–134 cabe em192px sem reduzir o corpo. O suporte a larguras maiores foi conferido e não precisou ser ativado. Perfil parcial externo não repetido, `impact:null`; prévia toca uma vez e mantém o último quadro por3s, sem retornar à espera. [Processo, referências e limitações](../../MAGE_HAMMERFELL39_PESQUISA.md#queda--candidata-isolada). A aprovação posterior da reação está no topo; seus registros históricos permanecem intactos.
