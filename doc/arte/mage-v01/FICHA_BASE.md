# Mage 0MAG — ficha-base v01 (antes da geração)

22/12/2026. Ficha fixada antes da geração, conforme a [direção de arte](../../DIRECAO_DE_ARTE.md#referências-e-continuidade). **Combate e identidade visual de `40e93c6` aprovados; pose de mapa ao sul de `0eb7f7e` também aprovada explicitamente pelo responsável no pedido de caminhada.** A caminhada desta branch é candidata aguardando avaliação visual; não há cadastro funcional. Fontes: [pesquisa](../../MAGE_HAMMERFELL39_PESQUISA.md). Preparação: [prompts.json](prompts.json); combate histórico: [geração](generation.json) e [exportação](exports.json); mapa histórico: [geração](map-generation.json) e [exportação](map-exports.json); caminhada: [prompts](walk-generation.json), [chamadas efetivas](walk-calls.json) e [exportação](walk-exports.json). Produção pelo Codex.

## Escopo

Um personagem. A espera de combate à esquerda de `40e93c6` e a pose parada ao sul de `0eb7f7e` permanecem intactas. Esta entrega autoriza somente caminhada sul/oeste/leste/norte, três quadros por direção, usando o mestre de mapa aprovado como continuidade principal. Sem ataque, conjuração, dano, derrota, variante feminina ou cadastro. A feminina (1MAG) é possibilidade futura, dependente de decisão do responsável.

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
| Caminhada candidata, quatro direções | 64×80 por quadro; folha 192×320 | y=76 | 51–52 px ocupados, escala proporcional comum por linha |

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
- Combate e pose de mapa ao sul aprovados separadamente. Caminhada exige avaliação própria nas pranchas 1:1 e prévias externas; nenhuma aprovação implica cadastro ou balanceamento.

## Caminhada candidata — contrato conferido

Linhas nativas 2/4/6/8 = sul/oeste/leste/norte. Três padrões 0/1/2; ciclo do MV 0→1→2→1; parado usa 1. O sul central reutiliza **os pixels exatos** do candidato estático aprovado. Os dois contatos sul e os nove quadros das demais direções vieram de pintura gerada, sem espelhamento, interpolação, deformação de poses ou deslocamento de uma imagem rígida para fingir passos. Cajado sempre à direita anatômica: sul à esquerda da imagem; norte à direita; oeste no braço distante; leste no braço próximo.

O cajado durante a caminhada é **adaptação de continuidade**, pois os recursos `MAGWLK` originais têm mãos vazias. Nada foi novamente observado no DOS. Não atribuir raça ou identidade regional. [Processo, prévias e limitações](../../MAGE_HAMMERFELL39_PESQUISA.md#caminhada-candidata--quatro-direções).
