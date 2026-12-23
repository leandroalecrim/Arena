# Mage 0MAG — ficha-base v01 (antes da geração)

22/12/2026. Ficha fixada antes da geração, conforme a [direção de arte](../../DIRECAO_DE_ARTE.md#referências-e-continuidade). **Combate e identidade visual de `40e93c6` aprovados explicitamente pelo responsável; mapa ao sul candidato aguardando avaliação visual.** Nenhuma animação ou cadastro foi aprovado ou produzido. Fontes: [pesquisa](../../MAGE_HAMMERFELL39_PESQUISA.md). Preparação: [prompts.json](prompts.json); combate histórico: [geração](generation.json) e [exportação](exports.json); mapa: [geração](map-generation.json) e [exportação](map-exports.json). Produção pelo Codex.

## Escopo

Um personagem. A espera de combate à esquerda foi aprovada em `40e93c6` e permaneceu intacta. A entrega seguinte autoriza somente uma pose parada de mapa ao sul, usando aquele mestre como continuidade principal. Sem ataque, conjuração, dano, derrota, caminhada ou variante feminina. A feminina (1MAG) é possibilidade futura, dependente de decisão do responsável.

## Referências por papel

| Papel | Arquivo | O que vale | O que não vale |
| --- | --- | --- | --- |
| 1. Original (identidade) | `tmp/mage-amostra/consulta-identidade.png` e `consulta-masculina.png`, recriáveis com `tools/check-mage-hammerfell39-sources.py`; ignoradas, não distribuíveis | Silhueta, capuz, capa, faixas, cores, barba, cajado | Resolução baixa e pixels: não copiar |
| 2. Estilo | `img/enemies/Arena_Combat_orc_v01.png` (combate aprovado) e `img/enemies/Arena_Combat_warrior_v01.png` (avaliação visual adiada) | Pintura, desgaste, luz, escala | Anatomia, espécie, placas, elmo, escudo, cores |
| 2b. Câmera do mapa | `img/characters/$Arena_warrior_walk_v01.png` (avaliação visual adiada) | Câmera superior e formato | Todo o resto |
| 3. Continuidade | Esta ficha; para o mapa, também o mestre de combate depois de avaliado | Tudo da seção seguinte | — |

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

## Contratos de saída (iguais aos do Warrior)

| Uso | Célula | Apoio | Altura do corpo |
| --- | --- | --- | --- |
| Combate, espera, voltado à esquerda | 192×160 | y=152 | ~88 px, do topo do capuz à barra |
| Mapa, parado, voltado ao sul | 64×80 | y=76 | ~52 px, do topo do capuz à barra |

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
- Avaliação pelo responsável em prancha 1:1 com jogador e fundos existentes, antes de mapa ou animação.
