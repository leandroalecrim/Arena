# Coluna NCOLUMN1 — amostra V01

Status: **proposta única, sem aprovação visual**. Uso restrito ao Map026 (piloto da dungeon 39, sessão RAM). Não expandir para outras colunas ou mapas sem orientação.

## Referência

- `GLOBAL.BSA/NCOLUMN1.IMG`, 56×130, hash em [exports.json](exports.json); `RD1.INF` a declara com `F:1`. Leitura da instalação, sem observação no DOS.
- Identidade: fuste canelado levemente alargado para baixo, capitel largo, anel, toro e plinto quadrado; pedra cinza com musgo.
- Posição: MIF (54,29), única ocorrência nos blocos. Fica no centro de um nicho 3×3 com abertura a leste, tile (30,90).

## Reuso

Os 23 atlas ativos de cenário e as folhas de objetos foram conferidos: nenhum tem coluna de pedra. O mais próximo, a escora de madeira da mina, é outro objeto e material. A superfície reutiliza a pedra de `art/masters/pedra-piso-parede-v01.png`.

## Produção

`python tools/export-hammerfell39-column.py` (Pillow e NumPy) pinta o mestre 368×856 e a folha final. É pintura procedural determinística, sem geração por IA. As proporções foram medidas no original; nenhum pixel dele é usado ou distribuído.

- Corpo 46×107 em célula 64×112, proporção original preservada, 2 px de margem sob o apoio.
- Transparência real; sem piso, parede ou sombra incorporados. Doze quadros idênticos, âncora nativa.
- Base visual dentro do tile que já bloqueava; nenhuma regra de colisão mudou.

## Limites

- No tile ao norte, o personagem fica totalmente encoberto: a coluna é mais alta que ele e o nicho não deixa outra leitura sem mudar regra ou proporção. A passagem continua livre.
- O capitel encosta 11 px na face da parede ao norte. É a altura proporcional, não um encaixe na alvenaria.
- Musgo, fissuras e desgaste são interpretação artística.

## Conferência

`node tools/test-hammerfell39-column.cjs`: [resultado e capturas antes/depois](../../evidencias/hammerfell39-coluna/resultado.json). A comparação lado a lado com o original não é versionada, pois contém arte original.

![Antes](../../evidencias/hammerfell39-coluna/antes-leste.png)
![Depois](../../evidencias/hammerfell39-coluna/depois-leste.png)
