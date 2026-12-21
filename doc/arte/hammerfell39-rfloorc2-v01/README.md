# Piso RFLOORC#2 — amostra V01

Status: **proposta única, sem aprovação visual**. Uso restrito às 31 células com FLOR 8 do Map026.

## Referência e função

- `GLOBAL.BSA/RFLOORC.SET`, quadro 2 de 3, 64×64; hash em [exports.json](exports.json). Os quadros 0 e 1 são o piso áspero comum: 770 e 92 células abertas, representadas pelo cascalho.
- O quadro 2 é o mesmo piso com um painel quadrado de moldura de ferro e rebites. Dentro dele há tábuas avermelhadas, um crânio com chifres em relevo e, na borda sul, um ferrolho com argola.
- `RD1.INF` só lista a textura em `@FLOORS` (`*BOXCAP 2 rfloorc.set #3`, índice 8). Nenhuma das 31 células tem TRIG ou LOCK, e nenhuma fonte consultada atribui função a esse piso. **Aparência de alçapão não é evidência de função**: nenhuma queda, abertura, dano, interação ou transferência foi implementada.
- Uma das células, MIF (58,11), tem um braseiro em cima, como no original.

## Reuso

Nenhum tile ativo tem esse painel. O piso provisório mais claro (tiles 264–267 de Fang Lair) foi substituído pelo cascalho comum nessas células. As texturas compartilhadas continuam iguais.

## Produção e aplicação

- `python tools/export-hammerfell39-rfloorc2.py` (Pillow e NumPy) pinta o mestre 1152×1152 e exporta 3×3 tiles de 48 px com transparência. A pintura é procedural e determinística, sem IA, e nenhum pixel original é usado ou distribuído.
- Cada célula original vira 3×3 tiles. O painel ocupa a mesma fração da célula que no original e fica espelhado em X, como toda a planta. O ferrolho permanece na borda sul.
- Vai na camada 1 sobre o cascalho da camada 0, sem piso, parede ou fundo próprios. As flags são 0: não altera passagem nem prioridade.
- Para isso foi criado o **tileset 18**, cópia exata do 7 (flags, A1, B, C e D) com `Arena_Hammerfell39_RFloorC2_V01` no slot E. O gerador o acrescenta como última linha de `data/Tilesets.json`, sem reescrever os outros registros. O Map026 é o único mapa que o usa.

## Limites

- Na escala do jogo, crânio e chifres são legíveis de perto, mas o painel destaca-se bastante do cascalho. Vale avaliar o contraste.
- Se o tileset 7 mudar, é preciso reconstruir para que o 18 acompanhe.
- A orientação original do ferrolho no mundo não foi observada no DOS.

## Conferência

`node tools/test-hammerfell39-rfloorc2.cjs`: [resultado e capturas antes/depois](../../evidencias/hammerfell39-rfloorc2/resultado.json). O teste completo do piloto também passou com o tileset novo.

![Antes](../../evidencias/hammerfell39-rfloorc2/antes-1-sobre.png)
![Depois](../../evidencias/hammerfell39-rfloorc2/depois-1-sobre.png)
