# Ice Bolt do Lobo da Neve — efeito visual no original

## Revisão de integração — caminho examinado, sem implementação

Base develop `0d6956ed3d63ff888218a0d75677634bbba5a138`; origem fixada exclusivamente em `34d215efaeb629682a39220961ab9504c1081de9`. Os três arquivos da entrega foram incorporados por cherry-pick, sem outras pesquisas. Auxiliar reproduzido em modo somente leitura: **25trechos,3recursos,5buscas,0divergências**. [Resultado e limites](evidencias/m02-ice-bolt-fx-text0/revisao-pesquisa.json), [stdout](evidencias/m02-ice-bolt-fx-text0/reproducao.txt). O padrão da criatura, índice16 na lista em0x3E7FF, foi relido como `ice@.cfa`.

Preservam-se os vínculos do caminho examinado: **FX_ID.CFA → projétil; EXP_ID.CFA → impacto; ICE.CFA → carregamento no ramo de lançamento do jogador, não no do Lobo da Neve; ICE@.CFA → família do Golem de Gelo**. Esses dois últimos nomes não são equivalentes. Os recursos/hashes/cabeçalhos e nomes são dados; classificar seus papéis no fluxo depende da interpretação estática dos trechos. Não foram observados em execução, extraídos ou gerados novos efeitos.

A busca linear de padrões de opcode reproduz as posições registradas, mas não é um disassembler nem prova exaustiva de alinhamento de instruções ou grafo de chamadas. Endereços calculados e outros caminhos não examinados não são excluídos. Igualdade de bytes/cálculos **não valida integralmente a interpretação**. Não há conclusão nova sobre velocidade, escala, posição na tela, cadência, custo, dano ou efeito efetivamente percebido.

A antiga lacuna4 da [pesquisa cadastral](ICE_BOLT_M03_ORIGINAL.md#lacunas) foi atualizada preservando seu texto histórico; a qualificação anterior “ground/effect” do recurso auxiliar do Golem foi corrigida documentalmente, sem modificar recursos. As adaptações continuam backlog futuro. Nenhuma habilidade, animação, IA, atributo ou cadastro foi alterado por esta etapa.


01/01/2027. Branch `claude/project-thread-6nn52g`, base `74a6bbf68ea7cd98d4d70aea96e107ae627d83d0` (origin/develop). Entrega somente documental: nenhum dado, mapa, plugin ou imagem do jogo foi alterado.

**Conclusão**

- **Projétil:** `FX_ID.CFA`. **Impacto:** `EXP_ID.CFA`. O vínculo passa pelo elemento gravado no registro da magia, e não pelo nome dos arquivos.
- **`ICE.CFA` tem ligação com Ice Bolt, mas não no Lobo da Neve.** Ele é carregado quando **o jogador** lança magia de frio à distância ou centrada nele. No lançamento do inimigo, o código pula esse carregamento.
- **Lançamento do Lobo da Neve:** não foi encontrado efeito próprio antes do projétil.
- **`ICE@.CFA`** é o padrão da criatura Ice Golem (`ICE1` a `ICE6`) e não participa desse caminho.

Os arquivos, listas e tabelas são dado direto. A ligação entre eles é leitura estática do código. Nada foi observado no jogo em execução.

## O que já existia e o que é novo

| Origem | Aproveitado |
| --- | --- |
| Pesquisa de cadastro, `6e3e25b` | O Lobo da Neve lança somente a magia 12, Ice Bolt, com alvo 2 e elemento 1 |
| [Dano mágico do Mage](MAGE_DANO_MAGICO_ORIGINAL.md) | Lista de efeitos, tabela por elemento e troca do projétil pela explosão |
| [Recursos do Golem de Gelo](arte/ice-golem-v01/sources.json) | `ICE.CFA` separado de `ICE1` a `ICE6` |

É novo aqui: seguir o lançamento do **inimigo** até a escolha do efeito e descobrir onde `ICE.CFA` é usado. Isso responde à lacuna 4 da pesquisa `6e3e25b`, que não foi alterada.

## Cadeia de evidências

Endereços do `ACD.EXE` 1.07 descompactado. Bytes de cada trecho em [evidencias.json](evidencias/ice-bolt-efeito-visual/evidencias.json).

| Passo | Endereço | O que mostra | Nível |
| ---: | --- | --- | --- |
| 1 | `SPELLSG.65`, registro 12 | Ice Bolt: alvo 2, elemento 1 | Dado |
| 2 | `0x1F82` | O Lobo da Neve sorteia na própria lista e chama o lançamento `0x29E35` | Leitura estática |
| 3 | `0x29E35` | Com alvo maior que 0, segue para a criação do projétil, levando o endereço do inimigo | Leitura estática |
| 4 | `0x29FD2` | Se quem lança está na tabela de inimigos, marca 1; senão, 0 | Leitura estática |
| 5 | `0x2A5CA` | Lê o elemento da magia. Com a marca 1, **pula** a lista de `ICE.CFA` | Leitura estática |
| 6 | `0x43921` | Elemento 1: valores `08 09 08 09`. O sorteio escolhe entre o segundo e o quarto, ambos 9 | Dado, com a conta lida no código |
| 7 | `0x3F508` | Posição 9 = `exp_id.cfa`. Posição 9 + 12 = 21 = `fx_id.cfa` | Dado |
| 8 | `0x2A1FB` | No impacto, subtrai 12 da posição: `fx_id` vira `exp_id` | Leitura estática |

A tabela de inimigos tem 8 vagas, de `DS:0C57` até antes de `DS:0D37` (`0x1A013`). São os mesmos limites testados no passo 4.

A posição na lista não foi presumida: o carregador zera um contador, guarda cada nome na posição atual e soma 1 (`0xBFA5`, `0xBF0E`, `0xBF83`).

### Onde entra `ICE.CFA`

1. A lista em `0x43749` tem `fire.cfa`, `ice.cfa`, `acid.cfa`, `shock.cfa` e `magic.cfa`.
2. O início dessa lista aparece em um único ponto do código, dentro da própria escolha do efeito (`0x2A5E3`).
3. Nesse ponto, o código avança na lista o número de nomes igual ao **elemento da magia**. Elemento 1 dá `ice.cfa`.
4. O trecho só roda com a marca 0. As chamadas encontradas com essa marca são as do jogador: à distância (`0x29D4E`) e centrada nele (`0x29D0A`).
5. O recurso é desenhado duas vezes por quadro em uma rotina à parte (`0x2A718`), até o último quadro. O projétil do jogador espera esse número de quadros menos 1 antes de andar (`0x2A141`). Para o inimigo, a espera é zero.

Por isso, `ICE.CFA` é lido aqui como a **animação de lançamento do jogador para magias de frio**, e não como projétil, impacto ou parte do Golem de Gelo. As buscas feitas acham chamadas diretas; um endereço calculado em tempo de execução não pode ser excluído por completo.

## Arquivos

| Arquivo em `GLOBAL.BSA` | Papel | Posição no BSA | Quadros | Tamanho | SHA-256 |
| --- | --- | ---: | ---: | --- | --- |
| `FX_ID.CFA` | Projétil | 5139053 | 5 | 20 x 20 | `83439e83275ce998f1529ed46663faa9164c2133ff6fdbf41113a33bc7ace6ae` |
| `EXP_ID.CFA` | Impacto | 4126825 | 9 | 47 x 39 | `08204c8be3020b85f956aa764fd2df084a3d9b9b883ded72bd89c0bed80a9344` |
| `ICE.CFA` | Lançamento do jogador | 6364280 | 9 | 103 x 60 | `5f3270d172f52ea1c9e5c8f7c8bb7bb6713156cf0df8d2a0407b1c8e2f1f0714` |

Fontes: descompactado `8999c88aef7a55c7d45b0da7383457b2d81e1824509036a8f9032be80ae981ca`; `GLOBAL.BSA` `345385c1565d9ca73e2d59d71a422498135485e2d01d4df66355ed804209042d`; `SPELLSG.65` `25f50131451eb406ef7222a1839da9e1ba3326db17370a1ea2cfabd7052db364`.

Foram lidos só cabeçalhos e hashes. Nenhuma imagem foi extraída ou aberta.

## Separação por nível

| Nível | Conteúdo |
| --- | --- |
| Dado direto | Registro da magia, listas de nomes, tabela por elemento, arquivos e hashes |
| Interpretação estática | Caminho do lançamento, teste da tabela de inimigos, uso de `ICE.CFA` só pelo jogador |
| Fonte secundária | A wiki local classifica Ice Bolt como *Cold*, um alvo à distância (*The Known Spellbook*). Não foi encontrada nela informação sobre os arquivos visuais |
| Hipótese | `ID` e `IB` seriam variantes do mesmo efeito de frio. Não foi investigado |

## Contradições e lacunas

- **Nota anterior sobre `ICE.CFA`:** os recursos do Golem de Gelo o descrevem como quadros separados "ground/effect". A parte "effect" é compatível com esta leitura. Não foi encontrado apoio para "ground" neste caminho.
- **`FX_IB.CFA` e `EXP_IB.CFA`** estão na lista, nas posições 20 e 8, mas a conta lida nunca os escolhe. Outro uso não foi pesquisado.
- **Uso em cenários:** não foi verificado se algum arquivo de mapa também cita `ICE.CFA`.
- **Aparência na tela:** posição, escala, velocidade e visibilidade dos efeitos dependem de observação no DOS.
- **Lançamento do Lobo da Neve:** a pesquisa `6e3e25b` já registra que o quadro da criatura não muda durante a conjuração. O que o jogador percebe continua desconhecido.
- **Versão:** vale para o `ACD.EXE` 1.07 desta instalação.

Nada aqui trata de dano, custo ou cadência. Ver o projétil ou a explosão não prova perda de vida.

## Possibilidades futuras, não aprovadas

Se o projeto decidir dar Ice Bolt ao Lobo da Neve, as referências fiéis são `FX_ID` para o projétil e `EXP_ID` para o impacto. Usar `ICE.CFA` no lobo seria adaptação. Nenhuma decisão ou produção está autorizada por esta pesquisa.

## Reprodução

Somente leitura, a partir da raiz desta branch:

```powershell
node tools/check-ice-bolt-efeito-visual.cjs "D:\RPG Maker MV\Projects\Arena\tmp\warrior\exe-unpacked.bin" "D:\SteamLibrary\steamapps\common\The Elder Scrolls Arena\ARENA\GLOBAL.BSA" "D:\SteamLibrary\steamapps\common\The Elder Scrolls Arena\ARENA\SPELLSG.65"
```

O auxiliar confere hashes e trechos, busca as chamadas no executável, refaz a conta do elemento até os nomes e localiza os três arquivos no BSA. Ele comprova bytes e contas, não a interpretação do código.

Resultado em 01/01/2027: 25 trechos, 3 recursos e 5 buscas conferidos, nenhum divergente. Nenhum teste do jogo foi executado; os testes manuais continuam adiados.
