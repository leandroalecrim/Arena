# Raízes ROOTS2 — amostra V01

Status: **proposta única, sem aprovação visual**. Uso restrito às duas ocorrências de ROOTS2 no Map026. ROOTS1 e a coluna continuam com etiqueta nesta branch.

## Referência e diferenças

- `GLOBAL.BSA/ROOTS2.IMG`, 36×88; hash em [exports.json](exports.json). `RD1.INF` declara `roots2.img Y:-50`, sem `F:1`: pende do teto e não bloqueia, como ROOTS1.
- Não é ROOTS1 ampliado. ROOTS1 tem duas raízes separadas; ROOTS2 tem três. As duas da esquerda se cruzam e fecham um laço, e daí segue uma única cauda longa. A da direita é mais curta. A paleta média é a mesma.
- Ocorrências: MIF (55,1), logo abaixo da parede norte de um salão, e MIF (62,13), numa área aberta a oeste. Tiles (27,6) e (6,42).

## Reuso

Nenhum asset ativo representa raízes. A proposta de ROOTS1 está em outra branch, sem integração, e não foi copiada. Esta folha e seu script são independentes.

## Produção

`python tools/export-hammerfell39-roots2.py` (Pillow e NumPy) pinta o mestre 240×576 e a folha. A pintura é procedural e determinística, sem IA, com escala de 0,82 px por pixel original. Nenhum pixel do original é usado ou distribuído.

- Corpo 30×72 em célula 48×112, sem teto, piso ou fundo. Doze quadros idênticos.
- Âncora no tile de origem. O desenho ocupa de 37 a 109 px acima da base do tile.
- Mantém o evento da base: passável e acima do personagem.

## Dependência e limites

- **Sem transparência.** O develop não tem mecanismo para isso. A proposta de ROOTS1 traz um na sua branch; para não criar outro concorrente, esta entrega fica sem ele. Ao integrar as duas, basta acrescentar `overhead` a ROOTS2 no gerador da branch de ROOTS1.
- Sem transparência, com o personagem no tile de origem ou logo ao norte, as raízes passam por cima da cabeça e do tronco. São finas e não escondem o personagem por inteiro.
- O teto não é desenhado, então as raízes parecem soltas no ar. Em (27,6) a ponta superior encosta na face da parede norte.
- O contraste com o cascalho é baixo, e o desenho das radículas é interpretação artística.

## Conferência

`node tools/test-hammerfell39-roots2.cjs`: [resultado e capturas antes/depois](../../evidencias/hammerfell39-roots2/resultado.json). A comparação com o original não é versionada.

![Antes](../../evidencias/hammerfell39-roots2/antes-2-ao-lado.png)
![Depois](../../evidencias/hammerfell39-roots2/depois-2-ao-lado.png)
