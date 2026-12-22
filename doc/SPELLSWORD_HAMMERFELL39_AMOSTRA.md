# Hammerfell · dungeon 39 — amostra visual do Spellsword

21/12/2026. Branch `feature/opcional-hammerfell39-spellsword-amostra`, origem `5664fde03cf5bf9334fd175becf820e4d3b22363` (origin/develop). Entrega de **referências e uma amostra visual candidata**.

> **v02 candidata, aguardando avaliação visual.** Foram produzidos dois mestres pintados por geração de imagens: espera lateral à esquerda e pose parada ao sul. Estão fora de `img/`, sem cadastro funcional. A **v01 foi reprovada pelo responsável em 21/12/2026** e ficou apenas como histórico, sem ser usada como referência de estilo ou continuidade. Identificação CHN e incertezas continuam válidas. [Produção e pranchas v02](#produção-v02--dois-desenhos-estáticos). Testes manuais continuam adiados.

## Ocorrências no piloto

`data/ArenaHammerfellDungeon39.json`, `sample.rolls` 1, 3, 4, 5 e 6: id 25, "Spellsword (humano)", nível 2, um indivíduo cada, estado "pendente de asset". Nada foi alterado no arquivo, nas posições ou na contagem. O Mage (rolagem 8) ficou fora desta entrega.

## Identificação da família visual

| Ponto | Situação | Fonte |
| --- | --- | --- |
| Spellsword é a classe 1 de 18 | Confirmado | ACD.EXE `0x3E462` (lista de classes) |
| Armadura permitida: valor 1 = couro e malha, sem placas | Confirmado | ACD.EXE `0x36404`; UESP Arena:Classes p.3 e p.15 ("Best Armor: Chain") |
| Famílias de sprite humanas: `plt chn ltr una mag mnk bar` | Confirmado | ACD.EXE `0x4239A`, modelos `0@XXXwlk/att/bow.cfa` em `0x423B6` |
| Spellsword usa a família **CHN** (cota de malha) | Interpretação técnica sólida | Regra do OpenTESArena (`getHumanEnemyProperties`, commit db340fc): placas → PLT, malha → CHN, couro → LTR. A mesma regra dá PLT ao Warrior, como já documentado em [WARRIOR_M03](WARRIOR_M03.md). Sem observação de um Spellsword no DOS |
| CHN é compartilhada | Confirmado pela mesma regra | Spellsword, Sorcerer, Healer, Bard, Rogue, Archer e Barbarian. O Barbarian possui arquivos BAR próprios que a regra não alcança: divergência registrada, não resolvida |
| Raça | Não atribuída | UESP Arena:Monsters p.26: inimigos humanos podem ter qualquer raça e aparecem sempre como humanos de pele clara, em qualquer província. Aparecer em Hammerfell não faz dele Redguard |

Detalhes, hashes e valores por classe: [sources.json](arte/spellsword-v01/sources.json). Extrações decodificadas ficaram fora do repositório.

### Classe, identidade visual, equipamento e combate

- **Classe:** Spellsword, mago-guerreiro do original. Nada de atributos, magias, resistências ou loot foi configurado.
- **Identidade visual (0CHN, masculina):** pele clara, cabelo loiro curto, sem elmo; cota de malha no tronco, braços e pernas; braçadeiras e cinto de couro bordô; botas escuras com joelheiras; mãos nuas. Sem escudo, capa, insígnia ou uniforme regional.
- **Variante feminina (1CHN):** existe e é diferente (cabelo longo, ombreiras vermelhas, saia longa de malha). Não foi desenhada.
- **Equipamento:** a arma é uma sobreposição separada. Para não placas existem 01SWORD, 01AXE e 01MACE, e não há escudo fora da família PLT. Qual sobreposição cada inimigo usa não foi verificado.
- **Combate:** fora desta entrega.

## Reaproveitamento

Nenhum asset ativo representa um humano de cota de malha. Warrior v01 é PLT (placas, elmo, escudo), os NPCs de Rihad/Winterhold têm identidade regional e os sprites do jogador dependem da raça escolhida. Por isso foi produzida uma amostra nova.

## Amostra produzida — v01 histórica, reprovada

Um único personagem, 0CHN masculino, em dois contextos:

| Contexto | Arquivo | Contrato |
| --- | --- | --- |
| Combate lateral, espera, voltado à esquerda | `art/candidates/spellsword-v01/Arena_Combat_spellsword_idle_v01.png` | 192×160, apoio y=152, altura ocupada 90 px (Warrior 88, jogador 87) |
| Mapa ortogonal, parado, voltado ao sul | `art/candidates/spellsword-v01/$Arena_spellsword_south_v01.png` | 64×80, apoio y=76, altura ocupada 53 px (Warrior 52, jogador 52) |
| Mestres | `battle-master-8x.png`, `map-master-12x.png` na mesma pasta | Supersample 8× e 12×, fundo transparente |

Os arquivos ficam fora de `img/` porque não estão aprovados nem integrados. Mesmo personagem, roupa, equipamento e proporções nos dois contextos; luz superior esquerda; transparência real, sem piso embutido.

**Interpretações artísticas:** escolha do gênero masculino entre as duas variantes; espada reta da sobreposição genérica 01SWORD (não deduzida do nome da classe); rosto, paleta dark fantasy, câmera de três quartos e pose de guarda; vista frontal ao sul no mapa.

**Processo:** desenho procedural autoral em `tools/draw-spellsword-sample.py` (formas, sombreamento e textura de malha calculados), sem copiar pixels originais e **sem gerador de imagem**, que não estava disponível neste ambiente. O acabamento é mais simples e mais liso que o dos inimigos pintados (Warrior, Orc). Se a identificação for aprovada mas o acabamento não, a mesma ficha pode orientar uma geração pintada.

## Pranchas descartáveis da v01 — histórico reprovado

- [Combate 1:1](arte/spellsword-v01/prancha-combate-1x1.png): cópia da captura `12-combate-goblin.png`, goblin coberto por piso vizinho e janela de mensagem recortada; Spellsword na posição e linha de apoio do inimigo, jogador inalterado.
- [Mapa 1:1](arte/spellsword-v01/prancha-mapa-1x1.png): cópia da captura `11-encontro-goblin.png`, goblins cobertos; Spellsword dois tiles à direita do jogador.
- [Poses](arte/spellsword-v01/prancha-poses.png): 1:1 ao lado do jogador e do Warrior, 3× e 2× sobre fundo e piso existentes.

São montagens de imagem, não execução do jogo. Nenhum mapa, encontro, plugin ou dado foi alterado. Reprodução: `python tools/draw-spellsword-sample.py` (usa só arquivos versionados). Registro de exportação: [exports.json](arte/spellsword-v01/exports.json).

## Reprovação da v01 e correção proposta

Pontos da [direção de arte](DIRECAO_DE_ARTE.md) descumpridos:

1. Acabamento: exige pintura digital figurativa coerente com os assets de referência; a v01 é vetorial lisa, de leitura cartunesca, misturando linguagens entre categorias.
2. Materiais: malha lê como tecido em 1:1; couro e botas sem desgaste; falta o tom antigo, austero e ameaçador.
3. Luz e valores: sem volume pintado, valores achatados, silhueta menos legível que a do Warrior.
4. Anatomia e pose: proporções rígidas, torso sem rotação, pega fraca; mapa frontal sem a câmera superior do Warrior.
5. Processo: faltaram a ficha-base e o prompt com estilo fixo e três referências antes da produção; o desenho por código substituiu a geração pintada.

Correção: [ficha-base e prompts da v02](arte/spellsword-v02/FICHA_BASE.md) no formato obrigatório. A geração pintada depende de um ambiente com gerador de imagem e de nova autorização.

## Preparação v02 — bloqueio autoral em 22/12/2026, histórico

**Na preparação do Claude, a geração pintada não foi executada por limitação daquele ambiente.** A direção de arte não admite substituir a pintura por desenho procedural (motivo da reprovação da v01). Esse registro permanece como histórico de `d62b0d6`; a geração autorizada foi realizada depois, na branch própria descrita abaixo.

Pronto para quando houver mestres pintados:

- Prompts e referências por papel: [prompts.json](arte/spellsword-v02/prompts.json), [FICHA_BASE.md](arte/spellsword-v02/FICHA_BASE.md). Gerar primeiro o combate; conferir com a ficha; usá-lo como continuidade do mapa.
- Salvar os mestres com alfa real em `art/masters/spellsword-v02/battle-source.png` e `map-source.png`.
- `python tools/export-spellsword-v02.py`: recorta, escala às alturas do contrato (88 e 52 px), alinha o apoio (y=152 e y=76), grava em `art/candidates/spellsword-v02/` e monta as pranchas descartáveis de combate 1:1, mapa 1:1 e identidade. Recusa mestre sem transparência ou que não caiba na célula. Testado só com entradas fictícias, fora do repositório.

## Produção v02 — dois desenhos estáticos

**Estado: v02 candidata, aguardando avaliação visual.** Branch `feature/opcional-hammerfell39-spellsword-v02`, criada em worktree própria a partir da preparação remota do Claude **`d62b0d68b27b168b11f03b6374b64b8547c4ec89`**, sobre develop `5664fde03cf5bf9334fd175becf820e4d3b22363`. A dependência inclui a pesquisa CHN, ficha-base, prompts, exportador e o histórico reprovado da v01; nenhuma outra proposta visual foi incorporada. A branch/worktree do Claude e `review/hammerfell39-visuais-combinados` permanecem preservadas. Sem promoção a develop/main ou publicação no Pages.

Produção dos dois mestres e registro efetivo de geração: commit `eaa8a9c`. Exportações, pranchas e verificações são o passo técnico seguinte na mesma branch; continuam candidatos fora do runtime.

### Geração e referências efetivamente usadas

Foram feitas **exatamente duas chamadas à ferramenta integrada `image_gen`**, ambas com transparência solicitada. Modelo/seed não são expostos pela ferramenta e não foram inventados. Não foi usado o script de desenho procedural da v01 nem uma alternativa CLI.

1. **Combate:** primeiro mestre gerado com as decodificações já existentes de `01CHNWLK`, `02CHNWLK`, `03CHNWLK`, `01CHNATT` e `01SWORD` como referência de identidade. Uma prancha local de Orc/Warrior ativos forneceu somente acabamento e volume pintado. **Combate do Orc aprovado; Warrior com avaliação visual adiada.** Não foram copiados sua anatomia, placas, elmo ou escudo. As decodificações originais e as pranchas de consulta ficaram ignoradas em `tmp/`, sem distribuição dos pixels originais.
2. **Mapa:** após conferir a figura de combate e sua primeira exportação, esse mestre foi fornecido como referência primária de continuidade, junto da consulta CHN e de um recorte do Warrior ao sul para a câmera superior. A conferência técnica do mestre não foi descrita como aprovação visual do responsável.

Prompts preparados mantidos em [prompts.json](arte/spellsword-v02/prompts.json). Os **prompts efetivamente enviados**, ordem e papel das imagens, hashes das entradas, nomes dos resultados e ajustes de redação estão em [generation.json](arte/spellsword-v02/generation.json). Não se usou a v01 em nenhuma entrada.

| Uso | Mestre gerado | Exportação candidata | Contrato conferido |
| --- | --- | --- | --- |
| Combate, espera à esquerda | `art/masters/spellsword-v02/battle-source.png`, 1193×1319 | `art/candidates/spellsword-v02/Arena_Combat_spellsword_idle_v02.png` | 192×160; figura 78×88; apoio y=152 |
| Mapa, parado ao sul | `art/masters/spellsword-v02/map-source.png`, 1024×1536 | `art/candidates/spellsword-v02/$Arena_spellsword_south_v02.png` | 64×80; figura 26×52; apoio y=76 |

Mestres foram copiados **sem alteração** dos resultados da ferramenta, com alfa real. Exportação: recorte pela silhueta alfa >16, redução proporcional LANCZOS, alinhamento pelo corpo e pelos pés; nenhuma deformação, reflexão, repintura ou sequência de quadros. [Manifesto de hashes e transformações](arte/spellsword-v02/exports.json).

### Revisão do exportador e pranchas

Foi reutilizado o exportador do Claude. Ajustes localizados: recusa de figura inteiramente vazia; caminhos portáveis no manifesto; espaço adicional entre o candidato e o jogador na prancha de acabamento; recorte da prancha de mapa ampliado para preservar o topo das figuras; ampliação 2× proporcional. O recorte anterior cortava cabelo e ampliava 304×74 para 608×136, deformando a comparação. Esses ajustes afetam somente exportação/montagem, não os mestres ou o jogo.

![Prancha de combate, escala real](arte/spellsword-v02/prancha-combate-1x1.png)

![Prancha de mapa, escala real e 2×](arte/spellsword-v02/prancha-mapa-1x1.png)

![Continuidade entre as poses, 3×](arte/spellsword-v02/prancha-identidade.png)

São **montagens identificadas**, não um inimigo funcional em execução. Fundos e jogador vêm das capturas existentes do piloto; o goblin da prancha de mapa foi coberto com piso vizinho somente na montagem. Jogador e cenário do runtime não foram alterados. A prancha de combate inclui jogador, Warrior (avaliação adiada) e Orc como comparação de acabamento; a de mapa usa o jogador e o piso existente. A de identidade compara as duas poses geradas.

### Verificações e limites

- Alfa real, dimensões, margens, ausência de cortes, escala proporcional e linhas de apoio conferidos. Duas reexportações estáveis; hashes em `exports.json` e [verificação focal](arte/spellsword-v02/verificacao.json).
- Inspeção visual: mesma identidade de rosto/cabelo, cota de malha até a metade das coxas, braços e pernas superiores em malha, braçadeiras/cinto bordô, joelheiras escuras, botas e espada simples; mão direita anatômica nas duas poses (à esquerda da imagem na vista sul). Malha com anéis e volume metálico no mestre; couro e botas com desgaste. Face/tronco seguem a orientação de cada câmera.
- Na escala final, anéis individuais, dedos e traços do rosto se fundem; a decisão sobre legibilidade do metal, contraste e acabamento continua com o responsável. Não há garantia de continuidade animada a partir de duas poses estáticas.
- Raça continua não atribuída. A associação de Spellsword à família CHN é a interpretação técnica registrada, sem observação desse inimigo no DOS. A espada continua escolha entre sobreposições genéricas compatíveis; não é equipamento original definitivamente confirmado.
- Nenhum `data/`, `js/`, `img/`, mapa, encontro, rolagem, quest, recompensa, atributo, habilidade ou formato de save mudou. Os cinco sorteios de Spellsword continuam pendentes de asset funcional; Mage continua fora do recorte. Não houve teste de jogo ou acesso a saves porque não existe integração funcional nesta entrega.

Reprodução técnica, depois da geração dos mestres: `python tools/export-spellsword-v02.py` com Pillow. O exportador não gera desenhos. Aguardar avaliação destas duas poses antes de produzir animações, variantes, cadastro ou distribuição.

## Pendências para animação e implementação

1. Aprovação visual da identidade e do acabamento (ou pedido de versão pintada).
2. Decidir se a variante feminina 1CHN entra e como o gênero é sorteado.
3. Confirmar qual sobreposição de arma o original usa para humanos não PLT.
4. Combate: ataque, conjuração, dano e derrota; a folha do Warrior (4 fases por estado, 768×640) é o contrato mais próximo.
5. Mapa: quatro direções com três passadas cada (contrato 64×80 do Warrior).
6. Cadastro em Enemies/Troops, parâmetros, magias, resistência e loot, só em entrega atribuída.
7. Conferir no jogo, com patrulha e encontro reais, antes de qualquer aprovação.
