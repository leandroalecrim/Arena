# Spellsword — alinhamento e sincronização da camada SWORD

24/12/2026. Branch `feature/opcional-hammerfell39-spellsword-alinhamento`, base `4fcf0dec06753fae63f8660c20a0a3ea9f49a8e2` (origin/develop). Restrito a `SWORD` com os corpos de ataque CHN e LTR. Complementa a [pesquisa da arma](SPELLSWORD_ARMA_ORIGINAL.md).

**Conclusão:** pela leitura do código, corpo e espada usam o **mesmo índice de quadro**, e a espada é desenhada **depois** do corpo. As origens X/Y entram na posição, com dois ajustes fixos: **+4** na horizontal e **+14** na vertical. O mecanismo é igual em CHN e LTR. Nada foi observado em jogo.

## 1. Valores dos arquivos

| Arquivo | Tamanho | Origem X, Y | Quadros |
| --- | --- | --- | ---: |
| `01SWORD` | 72×61 | 125, 38 | 3 |
| `01CHNATT` e `01LTRATT` | 60×103 | 125, 50 | 3 |
| `11SWORD` | 44×78 | 128, 0 | 3 |
| `11CHNATT` | 56×106 | 130, 43 | 3 |
| `11LTRATT` | 57×105 | 129, 43 | 3 |

Os arquivos não dizem como as origens são usadas. Hashes, bytes e endereços estão no [manifesto](evidencias/spellsword-sword-alinhamento.json).

## 2. Interpretação estática do código

### Quadros

A mesma rotina, `0x1CB0`, cria o registro do corpo e o da espada e grava em ambos `quadro - 6`.

| Quadro do inimigo | Índice do corpo | Índice da espada |
| ---: | ---: | ---: |
| 6 | 0 | 0 |
| 7 | 1 | 1 |
| 8 | 2 | 2 |

É uma relação de **ordem**. Duração e momento do dano não foram examinados aqui.

### Posição

O corpo recebe deslocamento zero. O da espada é calculado em `0x1C03`, com `s` para a espada e `c` para o corpo:

- `dx = Xs - Xc + 4`
- `dy = (Ys + Hs) - (Yc + Hc) + 14`

`dx` separa os **centros** das duas imagens, porque o desenho parte do centro (`0xC5C7`). `dy` separa as **bases**; negativo é para cima.

| Corpo | dx | dy |
| --- | ---: | ---: |
| `01CHNATT` | 4 | -40 |
| `01LTRATT` | 4 | -40 |
| `11CHNATT` | 2 | -57 |
| `11LTRATT` | 3 | -56 |

São unidades do mundo, não pixels finais de tela. O valor é o mesmo nos três quadros.

### Escala, gênero e direção

- **Perspectiva:** `dx` e `dy` são projetados junto com a imagem e diminuem com a distância (`0xE032`).
- **Altura:** as duas imagens têm a altura multiplicada por 200/256 (`0xC55C`, `0x229A1`). `dx` e `dy` não passam por esse fator.
- **Escala do inimigo:** o registro da espada copia a do corpo. Se existir, muda as imagens, mas não `dx` e `dy`. Seu valor nos encontros não foi verificado.
- **Gênero e família:** não há ajuste próprio. Só mudam os números dos arquivos.
- **Direção:** a camada existe só de frente. O código inverte `dx` se o registro estiver espelhado; não se verificou se isso ocorre neste ataque.

### Ordem de desenho

O corpo é registrado primeiro e a espada depois (`0x1BC1`, `0x1C03`). Os dois ficam na mesma posição do mapa, cuja lista é desenhada na ordem de entrada (`0xBFEE`, `0xC0CE`). A espada fica, portanto, **por cima** do corpo.

### CHN e LTR

Não há desvio por família. No masculino, o resultado é idêntico. No feminino, a diferença de uma unidade em cada eixo vem dos arquivos.

## 3. OpenTESArena

No commit `db340fcd27dd`, `ArenaAnimUtils.cpp` não seleciona camada de arma. Não oferece comparação para o alinhamento. Outros pontos do programa não foram examinados.

## 4. Pontos não confirmados em jogo

1. **Alinhamento feminino.** Tratar X como borda esquerda daria centros em -8 (CHN) e -7,5 (LTR), não em 2 e 3. No masculino seria 6, não 4. É uma comparação aritmética desta pesquisa: não se sabe se a diferença é visível ou intencional.
2. **Motivo do +4 e do +14.** O código não o explica. O +14 fica próximo da compensação pela redução de altura, mas isso é hipótese.
3. **Aparência final.** Falta ver, no DOS, os três quadros de frente nos dois gêneros.
4. **Duração, dano, espelhamento e escala efetiva** continuam em aberto.

| Afirmação | Grau |
| --- | --- |
| Tamanhos, origens e quantidade de quadros | Comprovado por arquivo |
| Mesmo índice, fórmulas, ordem e ausência de desvio CHN/LTR | Interpretação estática sólida |
| Resultado visual | Não confirmado |

Esta pesquisa não autoriza produção nem implementação, e não recomenda alterar a v02, que segue pendente. A instalação e as extrações foram apenas lidas. Os testes manuais continuam adiados.

## Revisão e integração documental

Origem confirmada no remoto em `248cf16c623e165d14689d842e6df37dd8429ea8`. Revisão na feature `feature/integracao-spellsword-alinhamento-docs`, base develop `6402a26f39ff3b7881f2f2db6e516eda17445425`. [Evidência focal](evidencias/revisao-alinhamento-spellsword.json).

As duas fontes conferem por SHA-256; os16 trechos registrados coincidem byte a byte com o derivado local já existente; índice, hashes, dimensões, origens e quadros dos6 CFA coincidem com o GLOBAL.BSA e o catálogo integrado. Os4 cálculos conferem com os cabeçalhos. A verificação reaproveitou o leitor do índice BSA, sem extrair/decodificar pixels, compor personagens, desmontar novamente ou executar o original. Os significados atribuídos às rotinas permanecem **interpretação estática do autor**; conferir bytes não comprova o resultado visual em jogo. A leitura do OpenTESArena foi preservada como resultado registrado pelo autor, sem reprodução independente aqui.

Catálogo, inventário e consolidação atualizados, mantendo contagens e histórico. Nenhuma regra de runtime ou arte alterada. O Spellsword v02 continua candidato separado, sem autorização de produção, animação ou cadastro. Os testes manuais continuam adiados.
