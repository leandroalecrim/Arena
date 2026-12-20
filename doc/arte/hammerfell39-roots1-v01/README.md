# Raízes ROOTS1 — amostra V01

Status: **proposta única, sem aprovação visual**. Uso restrito às duas ocorrências de ROOTS1 no Map026. ROOTS2 continua com etiqueta.

## Referência

- `GLOBAL.BSA/ROOTS1.IMG`, 34×76; hash em [exports.json](exports.json). Mostra duas raízes finas e sinuosas, com radículas laterais.
- `RD1.INF` declara `roots1.img Y:-50`, como as correntes, e sem `F:1`. Portanto, o objeto pende do teto e não bloqueia. Não é raiz no chão.
- Ocorrências: MIF (2,10) no centro de uma área aberta e MIF (15,27) no fim de um corredor, tiles (186,33) e (147,84).

## Reuso

Nenhum asset ativo representa raízes. Nas Imperial Dungeons do M01, ROOTS1/2 ficaram sem implementação.

## Produção

`python tools/export-hammerfell39-roots1.py` (Pillow e NumPy) pinta o mestre 224×496 e a folha. É pintura procedural determinística, sem IA, com a mesma escala da coluna proposta (0,82 px por pixel original). Nenhum pixel do original é usado ou distribuído.

- Corpo 28×62 em célula 48×112, sem teto, piso ou fundo. Doze quadros idênticos.
- Âncora no tile de origem. O desenho ocupa de 47 a 109 px acima da base do tile: pende do teto até a altura da cabeça.
- Passável e acima do personagem, como no evento já existente. Com o personagem no tile de origem ou nos dois tiles ao norte, a opacidade cai para 150/255. O plugin do piloto faz isso só com a sessão ativa.

## Limites

- Na vista ortogonal não há teto desenhado. Por isso as raízes parecem soltas no ar, presas a um teto invisível.
- Marrom-escuro sobre o cascalho tem pouco contraste na escala real. Isso preserva o caráter discreto do original, mas a leitura merece avaliação.
- Em (147,84) a ponta superior encosta na face da parede ao norte.
- A forma exata das radículas é interpretação artística.

## Conferência

`node tools/test-hammerfell39-roots1.cjs`: [resultado e capturas antes/depois](../../evidencias/hammerfell39-roots1/resultado.json). A comparação com o original não é versionada.

![Antes](../../evidencias/hammerfell39-roots1/antes-2-ao-lado.png)
![Depois](../../evidencias/hammerfell39-roots1/depois-2-ao-lado.png)
