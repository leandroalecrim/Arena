# Catálogo de referência: Mage e Spellsword

23/12/2026, atualizado no mesmo dia com as pesquisas recentes do Mage. Primeiro catálogo de inimigos humanos do Arena, somente com estas duas classes. Serve para localizar referências. Não define combate, atributos nem regras de jogo.

Os dados por arquivo (dimensões, quadros, cores, posição e hash) estão em [catalogo-humanos.json](catalogo-humanos.json). A localização das extrações está no [inventário](INVENTARIO_EXTRACOES_ORIGINAIS.md). As conclusões e dúvidas do Mage estão na [consolidação](CONSOLIDACAO_PESQUISAS_MAGE.md).

## Visão rápida

| | Mage | Spellsword |
| --- | --- | --- |
| Id de encontro | 24 | 25 |
| No sorteio de referência do piloto | 1 indivíduo | 5 indivíduos |
| No runtime técnico do piloto | 1 Mage ativo | 5 ocorrências pendentes; sem cadastro funcional |
| Família visual | `MAG` | `LTR` (couro) ou `CHN` (malha) |
| Armas permitidas | Cajado ou adaga | De Shortsword a Short Bow |
| Escudo | Broquel, só com adaga | Broquel, redondo ou kite, só com arma de uma mão |
| Extração disponível | Completa | `CHN` e `LTR` completas e reproduzíveis:14 arquivos/72 quadros por família |
| Arte do projeto | Conjunto masculino aprovado visualmente | v02 candidata; v01 reprovada |

**Três cuidados:**

- **`MAGSPL` existe, mas não há uso comprovado.** Não a apresente como a conjuração original.
- **`CHN` não é a única aparência do Spellsword.** O couro é o ponto de partida do gerador, e a malha depende de sorteio.
- **Escudo que não aparece não é escudo ausente.** Ele pode estar equipado sem ser desenhado.

## 1. O que existe nos arquivos

São 54 arquivos CFA em `GLOBAL.BSA`: 18 MAG, 14 LTR, 14 CHN e 8 camadas de equipamento.

| Família | Arquivos | Quadros | Decodificados |
| --- | ---: | ---: | ---: |
| `MAG` | 18 | 84 | 84 |
| `LTR` | 14 | 72 | 72 |
| `CHN` | 14 | 72 | 72 |
| Camadas | 8 | 36 | 36 |

**Leitura do nome:** em `01MAGWLK`, o primeiro dígito é o gênero (0 masculino, 1 feminino) e o segundo é a direção.

**Cores:** cada arquivo tem uma tabela própria que aponta para `PAL.COL`. A quantidade de cores está no JSON.

Nenhuma das três famílias tem arquivo próprio de espera, dor ou morte.

**Atualização CHN:** [extração completa](../SPELLSWORD_EXTRACAO_CHN.md), origem `aab9461`, reproduzida nesta integração com a ferramenta versionada. A referência anterior de14 quadros foi superada, mas continua em `extracaoHistorica` de cada recurso no JSON e no Git. Pixels somente em `tmp/spellsword-chn/`, ignorados; não são animações produzidas/aprovadas do projeto.

**Atualização LTR:** [extração completa](../SPELLSWORD_EXTRACAO_LTR.md), origem `22096f2`, reproduzida nesta integração. A antiga referência parcial permanece em `extracaoHistorica` e no Git. Pixels somente em `tmp/spellsword-ltr/`, ignorados; não autoriza variante em couro ou animação do Spellsword. Cinco vistas originais, ataque/arco frontais e ausência de quadros próprios de dano/queda permanecem. As mangas femininas são curtas na caminhada e longas no ataque/arco nos arquivos originais, sem correção ou uniformização.

### Caminhada

Seis quadros por direção. Dimensões em pixels.

| `MAG` | 1 frente | 2 diagonal frontal | 3 perfil | 4 diagonal traseira | 5 costas |
| --- | --- | --- | --- | --- | --- |
| Masculina | 57×101 | 76×101 | 70×102 | 62×109 | 47×110 |
| Feminina | 45×103 | 63×97 | 65×98 | 52×99 | 41×101 |

| `LTR` | 1 frente | 2 diagonal frontal | 3 perfil | 4 diagonal traseira | 5 costas |
| --- | --- | --- | --- | --- | --- |
| Masculina | 40×104 | 56×102 | 69×101 | 59×104 | 38×105 |
| Feminina | 42×105 | 63×102 | 69×102 | 56×104 | 43×105 |

| `CHN` | 1 frente | 2 diagonal frontal | 3 perfil | 4 diagonal traseira | 5 costas |
| --- | --- | --- | --- | --- | --- |
| Masculina | 40×102 | 55×101 | 69×100 | 56×102 | 38×104 |
| Feminina | 44×105 | 63×102 | 69×102 | 56×104 | 43×105 |

### Ataque

Três quadros por arquivo, somente de frente.

| Arquivo | Conteúdo | Masculina | Feminina |
| --- | --- | --- | --- |
| `MAGATT` | ataque genérico | 73×108 | 60×103 |
| `MAGSWD` | ataque com lâmina | 76×119 | 80×106 |
| `MAGSTF` | ataque com cajado | 166×110 | 131×123 |
| `MAGSPL` | magia, só pelo nome do arquivo | 82×117 | 86×100 |
| `LTRATT` | ataque genérico | 60×103 | 57×105 |
| `LTRBOW` | arco | 58×120 | 51×127 |
| `CHNATT` | ataque genérico | 60×103 | 56×106 |
| `CHNBOW` | arco | 58×120 | 51×128 |

### Camadas de equipamento

**Extração completa/reproduzível:** [SWORD, AXE, MACE e SHIELD](../HUMANOS_EXTRACAO_CAMADAS.md), origem `f5bb37f`, prefixos01/11:8 arquivos/36 quadros em `tmp/humanos-camadas/`, ignorados pelo Git. O estado anterior de18 quadros foi preservado em `extracaoHistorica` e no Git.

| Distinção | O que a evidência permite afirmar |
| --- | --- |
| Recurso existente | Dados/hashes comprovam os8 CFA/36 quadros; somente este nível é demonstrado pela extração |
| Equipamento do inimigo | Depende da geração e do estado do indivíduo; a imagem não comprova equipamento |
| Camada selecionada | Depende das rotinas descritas nas pesquisas de arma/escudo; não implica desenho |
| Camada efetivamente desenhada | Etapa distinta:na leitura estática examinada, o desenho de SHIELD é pulado; sem observação no original |

Somente vista frontal. SWORD é genérica para várias lâminas e não identifica arma individual. A existência de SHIELD não comprova exibição. A ordem dos quadros não determina função, duração ou sincronização com corpos. Origens do cabeçalho, recortes, vãos e irregularidades originais foram preservados sem compor personagens ou produzir animações. A [pesquisa de alinhamento](../SPELLSWORD_ALINHAMENTO_SWORD.md), `248cf16`, responde separadamente à ordem dos índices e à composição por leitura estática; não mede duração, impacto ou aparência no DOS. Contagens e extrações permanecem iguais.

| Arquivo | Quadros | Masculina | Feminina |
| --- | ---: | --- | --- |
| `SWORD` | 3 | 72×61 | 44×78 |
| `AXE` | 3 | 89×58 | 34×70 |
| `MACE` | 3 | 86×57 | 33×57 |
| `SHIELD` | 9 | 33×46 | 61×62 |

### Dano e derrota

- `BLOODEXP.CFA`: 5 quadros de 51×44. É um efeito visual, não um quadro do personagem.
- `DEADBODY.IMG`: imagem única de 90×34, igual para todos os humanos.

## 2. Uso inferido por leitura estática

São conclusões sobre o código do `ACD.EXE`, sem execução do jogo.

| Tema | Leitura | Pesquisa |
| --- | --- | --- |
| Família do Mage | `MAG`, porque não usa armadura e é conjurador | [Mage](../MAGE_HAMMERFELL39_PESQUISA.md) |
| Família do Spellsword | Começa em `LTR`. Passa a `CHN` se `rand % 100 <= nível × 10`; no piloto, valores até 20 | [Couro ou malha](../SPELLSWORD_FAMILIA_LTR_CHN.md) |
| Variante feminina | Escolhida quando `rand % 100 < 25`. É a condição do código, não uma frequência observada | [Mage](../MAGE_HAMMERFELL39_PESQUISA.md) |
| Arquivo de ataque do Mage | `MAGSWD` com adaga, `MAGSTF` com cajado, `MAGATT` somente sem arma | [Estados do Mage](../MAGE_ESTADOS_ATAQUE_CONJURACAO.md) |
| MAGSPL | O arquivo e o nome no executável existem, mas nenhum uso foi encontrado. A existência não comprova o uso | [Estados do Mage](../MAGE_ESTADOS_ATAQUE_CONJURACAO.md) |
| Conjuração | O corpo ficaria no quadro 0 da caminhada, com o efeito mágico separado | [Estados do Mage](../MAGE_ESTADOS_ATAQUE_CONJURACAO.md) |
| Magias do Mage | Nenhuma é atribuída na criação; a escolha ocorre no lançamento, em uma lista de 16. Com os pontos iniciais e nível bruto 2, cabem no máximo cinco | [Magias](../MAGE_MAGIAS_ORIGINAL.md) |
| Recuperação de magia | Recuperação espontânea não encontrada nos caminhos examinados | [Recuperação](../MAGE_RECUPERACAO_MAGIA_ORIGINAL.md) |
| Shield e Spell Shield | As duas se aplicam ao próprio Mage. Shield absorve dano de magia, mas não foi consultado no golpe de arma do jogador | [Defesas](../MAGE_MAGIAS_DEFENSIVAS_ORIGINAL.md) |
| Defesas após carregar | Shield é gravado por inteiro. A chance e o contador de Spell Shield só são gravados da 1ª à 3ª vaga de inimigo | [Defesas no save](../MAGE_DEFESAS_SAVE_ORIGINAL.md) |
| Dano mágico | Mostra o efeito da magia, sem `BLOODEXP`. Nenhuma interrupção da ação foi encontrada nos caminhos examinados | [Dano mágico](../MAGE_DANO_MAGICO_ORIGINAL.md) |
| Camada de arma em LTR e CHN | Ids 2–10 usam `SWORD`, 11–12 `MACE`, 13–15 `AXE`. Short Bow usa `LTRBOW` ou `CHNBOW`, sem camada | [Arma](../SPELLSWORD_ARMA_ORIGINAL.md) |
| Momento da arma | A camada só é desenhada no ataque frontal, quadros 6 a 8. Espera e caminhada ficam de mãos vazias | [Arma](../SPELLSWORD_ARMA_ORIGINAL.md) |
| Alinhamento SWORD/CHN/LTR | Mesmo índice do corpo, espada depois dele; deslocamentos entre centros/bases com ajustes+4/+14, antes da projeção. Interpretação estática, não aparência observada | [Alinhamento](../SPELLSWORD_ALINHAMENTO_SWORD.md) |
| Escudo do Spellsword | `SHIELD` é preparada, mas um salto incondicional pula o desenho. A ausência visual não comprova ausência de equipamento | [Escudo](../HUMANOS_ESCUDO_ORIGINAL.md) |
| Escudo do Mage | O broquel pode ser equipado, mas MAG não recebe camada | [Escudo](../HUMANOS_ESCUDO_ORIGINAL.md) |
| Dano e derrota | Sem quadros próprios: efeito `BLOODEXP` no golpe de arma e `DEADBODY` após a derrota | [Dano e derrota](../HUMANOS_DANO_DERROTA_ORIGINAL.md) |

## 3. Comportamento de outra implementação

Escolhas do OpenTESArena, commit `db340fcd`. As duas primeiras divergem da leitura do executável:

- Escolhe a família pela armadura permitida à classe; o Spellsword sai sempre em CHN.
- Usa sempre o ataque genérico, como MAGATT para o Mage.
- Trata o quadro 0 da caminhada como espera.
- Completa as outras três direções por espelhamento.
- Define DEADBODY diretamente no código.

Não use essas escolhas como prova do original. As comparações estão nas pesquisas de [Mage](../MAGE_HAMMERFELL39_PESQUISA.md), [couro ou malha](../SPELLSWORD_FAMILIA_LTR_CHN.md), [estados](../MAGE_ESTADOS_ATAQUE_CONJURACAO.md) e [dano](../HUMANOS_DANO_DERROTA_ORIGINAL.md).

## 4. Comportamento observado no original

**Nada até agora.** Não há captura, vídeo nem sessão registrada destes dois inimigos.

## 5. Adaptações e arte do projeto

Nada nesta seção é fonte original. **O conjunto masculino aprovado do Mage já foi integrado tecnicamente em develop/main**, com acesso exclusivo pelo debug/RAM; o Spellsword v02 permanece em branch separada. Os links abaixo preservam a proveniência por commit, sem incorporar suas propostas.

| Classe | Asset | Estado | Alcance |
| --- | --- | --- | --- |
| Mage | [Espera de combate v01](https://github.com/tjsp-lalecrim/Arena/blob/aa078677dca356eafa11f1e5bf3f6e8f7b23ebc6/art/candidates/mage-v01/Arena_Combat_mage_idle_v01.png) | **Aprovada visualmente** | Pose e identidade masculina |
| Mage | [Pose de mapa ao sul v01](https://github.com/tjsp-lalecrim/Arena/blob/aa078677dca356eafa11f1e5bf3f6e8f7b23ebc6/art/candidates/mage-v01/$Arena_mage_south_v01.png) | **Aprovada visualmente** | Pose parada |
| Mage | [Caminhada v01](https://github.com/tjsp-lalecrim/Arena/blob/aa078677dca356eafa11f1e5bf3f6e8f7b23ebc6/art/candidates/mage-v01/$Arena_mage_walk_v01.png) | **Aprovada visualmente** | Quatro direções no mapa |
| Mage | [Ataque com cajado v01](https://github.com/tjsp-lalecrim/Arena/blob/aa078677dca356eafa11f1e5bf3f6e8f7b23ebc6/art/candidates/mage-v01/Arena_Combat_mage_staff_attack_v01.png) | **Aprovada visualmente** | Quatro quadros; sem ataque com adaga |
| Mage | [Conjuração v01](https://github.com/tjsp-lalecrim/Arena/blob/aa078677dca356eafa11f1e5bf3f6e8f7b23ebc6/art/candidates/mage-v01/Arena_Combat_mage_cast_v01.png) | **Aprovada visualmente** | Quatro quadros; gesto criado pelo projeto |
| Mage | [Reação ao dano v01](https://github.com/tjsp-lalecrim/Arena/blob/aa078677dca356eafa11f1e5bf3f6e8f7b23ebc6/art/candidates/mage-v01/Arena_Combat_mage_hurt_v01.png) | **Aprovada visualmente** | Quatro quadros; criação do projeto |
| Mage | [Queda v01](https://github.com/tjsp-lalecrim/Arena/blob/aa078677dca356eafa11f1e5bf3f6e8f7b23ebc6/art/candidates/mage-v01/Arena_Combat_mage_fall_v01.png) | **Aprovada visualmente** | Seis quadros em combate; não é corpo para o mapa |
| Spellsword | [Espera de combate v02](https://github.com/tjsp-lalecrim/Arena/blob/c653c9d63dc43d55e3611b937e3ecf05e2c1f27e/art/candidates/spellsword-v02/Arena_Combat_spellsword_idle_v02.png) | **Candidata** | Versão CHN; aguarda avaliação visual |
| Spellsword | [Pose de mapa ao sul v02](https://github.com/tjsp-lalecrim/Arena/blob/c653c9d63dc43d55e3611b937e3ecf05e2c1f27e/art/candidates/spellsword-v02/$Arena_spellsword_south_v02.png) | **Candidata** | Versão CHN; aguarda avaliação visual |
| Spellsword | [Amostra v01, combate e mapa](https://github.com/tjsp-lalecrim/Arena/blob/c653c9d63dc43d55e3611b937e3ecf05e2c1f27e/art/candidates/spellsword-v01/Arena_Combat_spellsword_idle_v01.png) | **Reprovada em 21/12/2026** | Histórico; não usar como referência |

- **O conjunto masculino do Mage está aprovado visualmente, incluindo a queda.** A decisão é do responsável, em 23/12/2026. O [documento da queda](https://github.com/tjsp-lalecrim/Arena/blob/aa078677dca356eafa11f1e5bf3f6e8f7b23ebc6/doc/MAGE_HAMMERFELL39_PESQUISA.md) ainda diz "candidata" porque é anterior a ela.
- **Aprovação visual não é aprovação funcional.** Ela também não cobre variante feminina, ataque com adaga ou corpo para o mapa.
- **Integração técnica publicada no Git:** `main f33588f`, `develop 000bb24`, feature `fd1fe0c`. Mage Enemy19/Troop20 disponível somente no piloto RAM, origem MIF(59,28). A consulta local a `1519640` é histórica e foi superada. [Cadastro, repertório provisório e limites](CONSOLIDACAO_PESQUISAS_MAGE.md#estado-da-integração-funcional).
- **Arma na mão em repouso é adaptação**, tanto no cajado do Mage quanto na espada do Spellsword v02.

Decisões e pendências do responsável:

- **Gesto próprio de conjuração do Mage:** decidido em 22/12/2026; animação aprovada e integrada tecnicamente no piloto RAM em `f33588f`; teste manual e balanceamento pendentes. [Registro](../MAGE_ESTADOS_ATAQUE_CONJURACAO.md).
- **Reação ao dano e queda próprias:** decididas em 22/12/2026 para todos os humanos; somente as do Mage foram aprovadas e integradas no piloto RAM; não estender aos demais humanos. [Registro](../HUMANOS_DANO_DERROTA_ORIGINAL.md).
- **Corpo no mapa com loot:** decidido em 22/12/2026; backlog HUM-F, sem marco. Não há imagem de corpo para o mapa. [Registro](../HUMANOS_DANO_DERROTA_ORIGINAL.md).
- **Variante feminina do Mage:** não autorizada nem planejada; depende de decisão. [Registro](../MAGE_HAMMERFELL39_PESQUISA.md).

## Uso pelo Codex

Os caminhos abaixo são locais e temporários. Confira se existem antes de usar.

| Preciso de | Mage | Spellsword em malha | Spellsword em couro |
| --- | --- | --- | --- |
| **Identidade** | `consulta-identidade.png` e a [ficha](https://github.com/tjsp-lalecrim/Arena/blob/aa078677dca356eafa11f1e5bf3f6e8f7b23ebc6/doc/arte/mage-v01/FICHA_BASE.md) | `consulta-CHN.png` e a [ficha](https://github.com/tjsp-lalecrim/Arena/blob/c653c9d63dc43d55e3611b937e3ecf05e2c1f27e/doc/arte/spellsword-v02/FICHA_BASE.md) | `01LTRWLK` a `05LTRWLK` e `11LTRWLK` a `15LTRWLK`, completas em `tmp/spellsword-ltr/` |
| **Materiais** | `consulta-masculina.png` e [vestuário por variante](../MAGE_HAMMERFELL39_PESQUISA.md#vestuário-por-variante) | `01CHNWLK` a `05CHNWLK`, seis quadros em cada vista | LTR completa nos dois gêneros; manter a diferença original das mangas femininas |
| **Caminhada** | `01MAGWLK` a `05MAGWLK`, completas | Completa:cinco vistas, seis quadros cada, nos dois gêneros; não cria as três vistas ausentes | Completa:cinco vistas, seis quadros cada, nos dois gêneros |
| **Ataque** | `01MAGSWD` ou `01MAGSTF`, conforme a arma | `01CHNATT` com `01SWORD` | `01LTRATT`/`11LTRATT` completos; arma é camada separada |

- **Mage:** `C:/Users/hplea/.codex/worktrees/opcional-hammerfell39-mage-pesquisa/Arena/tmp/mage-amostra`
- **CHN vigente:** `tmp/spellsword-chn/` na worktree corrente, reproduzível por `python tools/extract-spellsword-chn.py`.
- **Camadas vigentes:** `tmp/humanos-camadas/` na worktree corrente; `python tools/extract-human-layers.py`. Recursos individuais, não composição com os corpos.
- **LTR vigente:** `tmp/spellsword-ltr/` na worktree corrente, reproduzível por `python tools/extract-spellsword-ltr.py`.
- **Spellsword histórico/extrações parciais anteriores:** `D:/RPG Maker MV/Projects/Arena/tmp/spellsword-amostra/ref`

Regras de consulta:

1. O original orienta identidade, roupa, materiais e movimento. Os pixels não devem ser copiados.
2. Para acabamento e câmera, siga a [direção de arte](../DIRECAO_DE_ARTE.md). O combate do Orc está aprovado. O Warrior serve só para câmera e formato, pois sua avaliação está adiada.
3. Não use a v01 do Spellsword como referência.
4. O gesto de conjuração do Mage é criação do projeto. `MAGSPL` serviu só de referência do movimento e não comprova o original.

## Dúvidas abertas

Tratam do original ou de escolhas futuras condicionais, não de lacunas automaticamente convertidas em tarefas. O repertório ativo do piloto é a adaptação provisória registrada na consolidação.

- Observar no DOS a camada de arma, a falta do escudo, a conjuração, as defesas e o dano mágico.
- Uso de MAGSPL por um caminho não localizado.
- Gênero, raça, arma, escudo e família de cada indivíduo do piloto.
- Como o projeto tratará couro e malha entre os cinco Spellswords.

## Consulta e reprodução

Para listar os arquivos de uma família, rode na raiz do repositório:

```powershell
node -e "const c=require('./doc/referencias/catalogo-humanos.json');console.table(c.recursos.filter(r=>r.familia==='CHN').map(r=>({arquivo:r.arquivo,estado:r.estado,vista:r.vista,quadros:r.quadros,extracao:r.extracao.estado})))"
```

Troque `CHN` por `LTR`, `MAG` ou `camada`.

Para conferir os hashes contra a instalação, somente leitura:

```powershell
node -e "const f=require('fs'),h=require('crypto'),c=require('./doc/referencias/catalogo-humanos.json'),b=f.readFileSync('D:/SteamLibrary/steamapps/common/The Elder Scrolls Arena/ARENA/GLOBAL.BSA');const r=[...c.recursos,...c.auxiliares],e=r.filter(x=>h.createHash('sha256').update(b.subarray(+x.offsetNoBSA,+x.offsetNoBSA+x.bytes)).digest('hex')!==x.sha256);console.log(r.length,'conferidos;',e.length,'divergentes')"
```

Os quadros `MAG` podem ser recriados com `tools/check-mage-hammerfell39-sources.py`; CHN agora dispõe de `tools/extract-spellsword-chn.py`, que reutiliza somente o decodificador, sem executar o fluxo do Mage. LTR agora dispõe de `tools/extract-spellsword-ltr.py`, que reutiliza o índice/proteções de CHN e o mesmo decodificador. As quatro camadas agora são reproduzíveis por `tools/extract-human-layers.py`, reutilizando os mesmos leitores. A disponibilidade dos PNGs não muda as conclusões sobre equipamento, seleção e desenho de SHIELD. As limitações não criam tarefas automaticamente; nenhuma arte ou animação é autorizada pela extração.
