# Saída STAIRUP — amostra V01

Status: **proposta única, sem aprovação visual**. Uso restrito ao evento `Saída · escada` do Map026.

## Referência

- **Confirmado.** `GLOBAL.BSA/STAIRUP.IMG` é uma textura de parede 64×64 sem cabeçalho; o hash está em [exports.json](exports.json). Ela é a textura do voxel `*LEVELUP` do `RD1.INF`. Em `RANDOM1.MIF` há um único voxel de subida, em MIF (42,10), que é a entrada e a saída deste nível; não há `LEVELDOWN`.
- **O que a textura mostra.** Um vão retangular com cantos superiores arredondados, emoldurado por blocos de pedra cinza: três no lintel e blocos empilhados em cada ombreira. Dentro, degraus de pedra sobem para o escuro.
- **Tradução ortogonal.** A textura de parede vira a face frontal da célula da escada, com 3×2 tiles (144×96 px), como as portas do piloto. Os degraus aparecem como degraus em fuga vertical, cada vez menores e mais escuros. Não há perspectiva isométrica nem piso ou parede próprios.
- **Interpretação artística.** Quantidade de degraus, desgaste da pedra e tons ajustados à parede escura do piloto, com a pedra mais clara que a parede para marcar a saída.

## Reuso

`!$Arena_Fang_ExitFace_V01`, a escada de madeira de Fang Lair, é o único asset ativo de saída, mas diverge do arco de pedra. As escadas de `m03-circulation` são geometria de piso, não uma face de parede. Por isso foi feita uma proposta nova. A folha de Fang Lair continua igual e em uso pelos outros mapas.

## Produção e aplicação

- `python tools/export-hammerfell39-stairup.py` (Pillow e NumPy) pinta o mestre 1152×768 e exporta uma folha `!$` 432×576 com 12 quadros iguais. Cada quadro tem 144×144, e a arte ocupa os 96 px de baixo. A pintura é procedural e determinística, sem IA, e nenhum pixel original é usado ou distribuído.
- Só a `characterName` do evento mudou no gerador. Posição, âncora, três tiles de interação, prioridade, passagem, diálogo, cancelar e retorno ao título permanecem iguais.

## Limites

- No tile de entrada, a cabeça do personagem cobre 22 px da base do vão, desenhada à frente dele, como já acontecia com o marcador anterior.
- A pedra do arco é mais clara que a parede; vale avaliar o contraste.
- A dungeon não foi observada no DOS.

## Conferência

`node tools/test-hammerfell39-stairup.cjs`: [resultado e capturas antes/depois](../../evidencias/hammerfell39-stairup/resultado.json).

![Antes](../../evidencias/hammerfell39-stairup/antes-entrada.png)
![Depois](../../evidencias/hammerfell39-stairup/depois-entrada.png)
