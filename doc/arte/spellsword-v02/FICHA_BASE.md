# Spellsword 0CHN — ficha-base v02 (antes da geração)

21/12/2026. Ficha de continuidade fixada antes da geração, conforme a [direção de arte](../../DIRECAO_DE_ARTE.md#referências-e-continuidade). **Estado atual: v02 candidata, aguardando avaliação visual.** A v01 foi [reprovada](../../SPELLSWORD_HAMMERFELL39_AMOSTRA.md#reprovação-da-v01-e-correção-proposta) e não entrou como referência. Preparação: [prompts.json](prompts.json); execução efetiva: [generation.json](generation.json). Mestres e exportações: [exports.json](exports.json).

## Escopo da v02

Um personagem, dois contextos, uma pose cada: espera de combate lateral voltada à esquerda e pose parada no mapa voltada ao sul. Sem ataque, conjuração, dano, derrota, caminhada, variante feminina ou outra classe.

## Referências por papel

| Papel | Arquivo | O que vale | O que não vale |
| --- | --- | --- | --- |
| 1. Original (identidade) | Decodificação de `01CHNWLK.CFA`–`05CHNWLK.CFA`, `01CHNATT.CFA` e `01SWORD.CFA` com PAL.COL, em `tmp/spellsword-amostra/ref/` (ignorado, não distribuível) | Silhueta, roupa, cores, cabelo, ausência de elmo e escudo, ângulos frontal/lateral/costas | Resolução baixa e pixels: não copiar |
| 2. Estilo ativo e estados distintos | `img/enemies/Arena_Combat_orc_v01.png` (combate aprovado) e `img/enemies/Arena_Combat_warrior_v01.png` (avaliação visual adiada); `img/characters/$Arena_warrior_walk_v01.png` (câmera e formato, avaliação adiada) | Pintura, desgaste, luz, densidade de detalhe, escala | Anatomia, espécie, armadura de placas, escudo, cores |
| 3. Continuidade | Esta ficha; mestre de combate v02 gerado primeiro, conferido tecnicamente e fornecido à geração do mapa conforme autorização desta entrega | Tudo da seção seguinte | Não representa aprovação visual do responsável |

O Warrior está com avaliação visual adiada; entra só como referência de acabamento e câmera, como o Orc entrou no Warrior.

## Identidade fixa

| Item | Fato do original | Interpretação permitida |
| --- | --- | --- |
| Corpo | Humano adulto, proporções naturais, porte médio | Atlético, sem musculatura exagerada |
| Pele | Clara (UESP Monsters p.26) | Sem marcar raça |
| Rosto | Barbeado, sem traços distintivos no original | Rosto anguloso adulto, ~30 anos, expressão séria; sem cicatriz ou pintura |
| Cabelo | Loiro, curto, franja | Loiro escuro envelhecido, não dourado saturado |
| Cabeça | Sem elmo, sem capuz, sem coifa | — |
| Malha | Cota de malha cobrindo tronco, braços até os punhos e pernas até os joelhos; barra da cota no meio da coxa | Aço escurecido, anéis legíveis, brilho contido, oxidação leve |
| Couro | Braçadeiras e cinto bordô escuro | Couro fosco, gasto, costuras simples |
| Pernas e pés | Botas escuras até o joelho, joelheiras arredondadas escuras | Joelheiras de aço escurecido |
| Mãos | Nuas | — |
| Arma | Sobreposição genérica 01SWORD: espada reta, guarda curta, punho escuro, pomo redondo | Aço gasto, guarda de latão envelhecido; na mão direita anatômica |
| Ausências | Sem escudo, capa, manto, insígnia, joias, cajado ou efeito mágico | — |

Paleta de direção (não rígida): malha #3D464D–#9AA5A9, couro #5F2B23, botas #2B2522, latão #8F7442 (= Ornamento #A58A55 envelhecido), pele clara neutra, cabelo loiro escuro #B08A3E.

## Contratos de saída (iguais aos do Warrior)

| Uso | Célula | Apoio | Altura ocupada alvo |
| --- | --- | --- | --- |
| Combate, espera, voltado à esquerda | 192×160 | y=152 | ~88 px |
| Mapa, parado, voltado ao sul | 64×80 | y≈76 | ~52 px |

Transparência real, sem piso, sombra projetada, texto ou moldura. Mestres em `art/masters/spellsword-v02/`, fora de `img/`, até aprovação.

## Critérios de aceite da v02

- Acabamento pintado equivalente a Orc/Warrior na mesma escala, sem leitura de vetor, pixel art ou cartoon.
- Malha legível como metal em 1:1; desgaste visível em couro e botas.
- Mesma pessoa, roupa, espada e proporções nos dois contextos; espada na mão direita anatômica nos dois.
- Câmera de mapa superior como a do Warrior, não frontal chapada.
- Conferência nas pranchas 1:1 com jogador, Warrior e fundos existentes, antes de qualquer animação.
