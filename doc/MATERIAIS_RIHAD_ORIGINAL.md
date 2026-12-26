# Materiais dos edifícios de Rihad: original e contrato atual

Pesquisa de 26/12/2026, continuação do caso R5 da auditoria de perspectiva e colisão (commit `77b985f`, branch `feature/qualidade-auditoria-rihad`). Branch `feature/qualidade-materiais-rihad`, origem `759e6abe554790177b2353f908f51547bbbe0567` (develop). Nada foi corrigido: mapa, contrato, gerador e arte estão como no develop.

## Conclusão

**O erro existe, mas está no contrato de materiais, e não no gerador.** A letra `a` é uma família legítima, a das lojas de equipamento (`DMEQUIP`). A [matriz de materiais](mapas/RIHAD_MATERIAIS_M02.json) também a usa para tudo que não recebeu letra própria, inclusive todas as portas. O gerador apenas obedece à letra.

No original, cada porta traz na própria imagem a parede do edifício a que pertence. A informação que falta no contrato existe e é inequívoca.

| Situação das 2.638 células `a` | Células | Portas |
| --- | --- | --- |
| Corretas: são mesmo de equipamento | 386 | 16 |
| **Erradas, e a família certa já existe no atlas** | **218** | **211** |
| Sem família própria no contrato: casas `DMBS3`, tavernas e Guilda dos Magos | 2.023 | 153 |
| Varais de roupa tratados como parede | 11 | 0 |

A correção menor troca 218 letras e resolve 211 portas, sem arte nova. O terceiro grupo não aparece como remendo, porque porta e parede estão erradas por igual. Ele pede uma decisão separada.

## Como o original identifica o material

A cidade foi recomposta a partir da instalação, somente leitura. O SHA-256 do MAP1 resultante é igual ao registrado na planta do projeto, `5d224c5e…`.

- Cada célula sólida do MAP1 repete um byte: `0x1F1F` é a textura 0x1F − 1 = 30 da lista de `DCN.INF`, que é `DBS1D.IMG`.
- `DCN.INF` organiza as texturas em grupos `*MENU`. Cada grupo começa pela folha da porta e segue com a parede do mesmo edifício.
- A porta ocupa uma célula inteira. Sua imagem de 64×64 já inclui a parede em volta da folha.

| Folha | Parede do grupo | Portas | Letra atual | Letra correta | Pixels iguais aos da parede do grupo | Maior valor em outra parede |
| --- | --- | --- | --- | --- | --- | --- |
| DBS1D | DMBS1 | 121 | a | b | 54,1% | 4,6% |
| DBS2D | DMBS2 | 59 | a | p | 58,7% | 3,2% |
| DNB1D | DMNOBLE | 25 | a | n | 57,3% | 4,5% |
| DTEPD | DMTEMPLE | 6 | a | t | 34,2% | 1,8% |
| DEQD | DMEQUIP | 16 | a | a | 18,9% | 3,6% |
| DBS3D | DMBS3 | 139 | a | não existe | 51,3% | 3,6% |
| DTAVD | DMTAVERN | 13 | a | não existe | 45,2% | 10,8% |
| DMUD | DMMUGUIL | 1 | a | não existe | 51,3% | 4,5% |

A comparação é pixel a pixel, na mesma posição, com o melhor quadro de cada parede. Nas 380 portas, sem exceção, há ao lado uma célula de parede do mesmo grupo.

## Exemplos rastreáveis

MIF é a coordenada da cidade original; Map009 é a do projeto, em tiles. As quatro primeiras são as amostras da auditoria, uma por orientação.

| Porta no Map009 | MIF e quarteirão | No original | Hoje no projeto | Esperado |
| --- | --- | --- | --- | --- |
| Casa ao sul (336,64) | (16,20), TPBD9C | `0x1F1F` DBS1D, entre paredes DMBS1 | `a`, equipamento | `b` |
| Casa a leste (307,21) | (26,6), TPBD11B | `0x2424` DBS2D, entre paredes DMBS2 | `a`, equipamento | `p` |
| Casa a oeste (323,21) | (20,6), TPBD9C | `0x1F1F` DBS1D, entre paredes DMBS1 | `a`, equipamento | `b` |
| Casa ao norte (351,53) | (11,17), TPBD9C | `0x1F1F` DBS1D, entre paredes DMBS1 | `a`, equipamento | `b` |
| Casa nobre (219,20) | (55,6), NBBD1C | `0x3636` DNB1D, entre paredes DMNOBLE | `a`, equipamento | `n` |
| Templo (345,94) | (14,30), placa em (13,30), TPBD8B | `0x1818` DTEPD, entre paredes DMTEMPLE | `a`, equipamento | `t` |
| Loja (126,46) | (85,14), placa em (86,14), TSBD6C | `0x0606` DEQD, entre paredes DMEQUIP | `a`, equipamento | `a`, já correto |
| Casa (117,14) | (89,4), TSBD6C | `0x2929` DBS3D, entre paredes DMBS3 | `a` na porta e na parede | família própria, a decidir |
| Pousada do portão (313,42) | (24,13), TPBD11B | `0x0B0B` DTAVD, entre paredes DMTAVERN | `a` na porta e na parede | família própria, a decidir |

As 380 portas estão em [comparacao.json](evidencias/rihad-materiais-v01/comparacao.json), com os mesmos campos.

## Fatos, hipóteses e pontos inconclusivos

**Confirmado nos dados**

- `a` reúne 17 recursos diferentes do original. As demais letras de parede de edifício (`b`, `p`, `n`, `t`) correspondem a um só recurso cada.
- As 380 portas estão em `a`, seja qual for o edifício.
- `a` não é um padrão aplicado pelo gerador: em `tools/rihad-city-route.cjs`, letra desconhecida vira `m`, a muralha. O `a` vem escrito no contrato.
- `DMBS3`, `DMTAVERN` e `DMMUGUIL` não estão entre as fontes do atlas em [sources-rihad.json](arte/m02-tilesets/sources-rihad.json), embora a tabela de famílias de [CHEGADA_RIHAD](CHEGADA_RIHAD_M02_03A.md#famílias-visuais-de-rihad) as dê como entregues.

**Hipóteses**

- O contrato foi preenchido por uma regra "o que não reconheço é `a`". O padrão dos dados indica isso, mas a ferramenta que o gerou não está no repositório.
- Não houve intenção artística. Não encontrei registro que justifique porta de equipamento em casa, templo ou casa nobre. Ausência de registro não prova.

**Inconclusivo**

- Que aparência dar a `DMBS3`, tavernas e guilda. No original são, nessa ordem, pedrisco claro bege-rosado, parede cinza com base vermelha e granulado cor de salmão. Nenhuma família atual os representa declaradamente.
- A fidelidade das famílias `p` e `t`. `DMBS2` parece telha cinza no original, e o atlas pede reboco de arenito; `DMTEMPLE` tem faixas amarelas, e `t` usa a mesma arte de `n`. Podem ser adaptações deliberadas; não foram avaliadas aqui.
- Os 11 varais (`LAUNDRYD`) são sólidos no projeto. O original os guarda como borda, e não como parede; se bloqueavam a passagem, não verifiquei.
- Não houve observação do jogo original em execução. As conclusões vêm dos arquivos.

## Menor correção possível

**Trocar 218 letras no contrato e recompor o Map009.** Não é preciso mudar gerador, plugin ou atlas.

| Recurso no original | Troca | Células |
| --- | --- | --- |
| DBS1D | `a` → `b` | 122 |
| DBS2D | `a` → `p` | 59 |
| DNB1D | `a` → `n` | 25 |
| DTEPD e a placa TTEPD | `a` → `t` | 6 + 6 |

A placa do templo entra porque o projeto desenha a fachada na célula dela. Uma das células DBS1D é uma porta fora das 380 cadastradas.

**Arquivos afetados:** `doc/mapas/RIHAD_MATERIAIS_M02.json`, editado, e `data/Map009.json`, gerado por `node tools/build-rihad-arrival.cjs`.

**Resultado simulado.** Executei o gerador atual com as letras trocadas, desviando toda gravação para a memória. Sem a troca, ele reproduziu os arquivos versionados sem diferença. Com ela:

- só o Map009 mudou: 1.962 tiles, todos na camada 0, e as referências de material de 211 portas;
- camadas 1 a 5, incluindo a das regiões de colisão, e eventos ficaram idênticos;
- as portas com vizinhança de outro material caíram de 214 para 12. Nessas 12, o vizinho é uma sebe, um varal ou outro edifício, e não a parede da própria porta.

**Por que não copiar a parede vizinha,** como sugeria a auditoria: o resultado seria parecido, mas exigiria mudar o gerador e escolher um lado nos cantos entre dois edifícios. O dado original dispensa a escolha.

### Riscos

- Mudança visível em 211 fachadas de uma cidade já avaliada. Precisa de aceite visual.
- Placas, toldos e postigos recentes ficam sobre algumas dessas portas; o contraste deles muda.
- As combinações de textura montadas pelo plugin de arquitetura passam de 16 para 66. São pequenas (duas de 144×144 cada), mas a entrada no mapa deve ser conferida.
- Testes de Rihad que comparam o Map009 com um commit antigo podem acusar os tiles trocados. A referência deve ser atualizada só para essa diferença.
- Conflito provável se outra branch regravar `data/Map009.json`. O certo é regerar, e não mesclar o arquivo.

### Verificações necessárias

1. Recompor duas vezes e obter o mesmo resultado, com diferença restrita ao Map009.
2. Confirmar camadas 1 a 5, eventos, dimensões e flags de passagem iguais aos anteriores.
3. Rodar `node tools/check-rihad-materiais-original.cjs` e esperar 0 trocas pendentes e 12 vizinhanças mistas.
4. Capturar uma porta por orientação e uma por família (`b`, `p`, `n`, `t`), com as placas próximas.
5. Percorrer portão, pousada e corte, conferindo carregamento e fluidez.
6. Avaliação manual do responsável, que continua adiada.

## Próximo passo recomendado

O Análise/PO autorizar o Codex a aplicar só as 218 trocas, junto do REF08. A aparência de `DMBS3`, tavernas e guilda deve ser decidida depois, em tarefa própria: são 2.023 células, e a escolha é artística.

## Evidências consultadas

- Instalação original, somente leitura: `CITYDATA.65`, `GLOBAL.BSA` (`CITYW1.MIF`, 32 quarteirões, `DCN.INF`, folhas e paredes) e as tabelas do `ACD.EXE` descompactado. Hashes em [comparacao.json](evidencias/rihad-materiais-v01/comparacao.json).
- Leitura do formato: cópias locais de OpenTESArena (`MapGeneration.cpp`, `ArenaCityUtils.cpp`), já usadas nas pesquisas anteriores.
- Projeto: contrato de materiais, [sinalização](mapas/RIHAD_SINALIZACAO_M02.json), [atlas](arte/m02-tilesets/rihad.json), `tools/rihad-city-route.cjs`, `tools/rihad-entrance-assembly.cjs`, `tools/rihad-architecture.cjs` e `data/Map009.json`.

As texturas originais foram vistas em uma prancha técnica temporária, fora do repositório. Nenhuma imagem do original foi versionada.

**Reprodução:** `node tools/check-rihad-materiais-original.cjs [saida.json]`. Precisa da instalação original e do executável descompactado (`ARENA_ORIGINAL` e `ARENA_EXE_UNPACKED`). Só grava o JSON indicado. A simulação do gerador foi feita com um script temporário, não entregue.
