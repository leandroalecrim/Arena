# Hammerfell · dungeon 39 — amostra visual do Spellsword

21/12/2026. Branch `feature/opcional-hammerfell39-spellsword-amostra`, origem `5664fde03cf5bf9334fd175becf820e4d3b22363` (origin/develop). Entrega de **referências e uma amostra visual candidata**.

> **v01 reprovada pelo responsável em 21/12/2026**: não atende a direção de arte. A identificação da família CHN permanece válida. Os arquivos da v01 ficam só como registro e **não podem servir de referência de estilo ou continuidade**. Próximo passo: [ficha-base e prompts da v02](arte/spellsword-v02/FICHA_BASE.md), sem geração ainda. Não há inimigo funcional, animação, cadastro, encontro ou regra nova. **Avaliação visual pendente do responsável**; testes manuais continuam adiados.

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

## Amostra produzida

Um único personagem, 0CHN masculino, em dois contextos:

| Contexto | Arquivo | Contrato |
| --- | --- | --- |
| Combate lateral, espera, voltado à esquerda | `art/candidates/spellsword-v01/Arena_Combat_spellsword_idle_v01.png` | 192×160, apoio y=152, altura ocupada 90 px (Warrior 88, jogador 87) |
| Mapa ortogonal, parado, voltado ao sul | `art/candidates/spellsword-v01/$Arena_spellsword_south_v01.png` | 64×80, apoio y=76, altura ocupada 53 px (Warrior 52, jogador 52) |
| Mestres | `battle-master-8x.png`, `map-master-12x.png` na mesma pasta | Supersample 8× e 12×, fundo transparente |

Os arquivos ficam fora de `img/` porque não estão aprovados nem integrados. Mesmo personagem, roupa, equipamento e proporções nos dois contextos; luz superior esquerda; transparência real, sem piso embutido.

**Interpretações artísticas:** escolha do gênero masculino entre as duas variantes; espada reta da sobreposição genérica 01SWORD (não deduzida do nome da classe); rosto, paleta dark fantasy, câmera de três quartos e pose de guarda; vista frontal ao sul no mapa.

**Processo:** desenho procedural autoral em `tools/draw-spellsword-sample.py` (formas, sombreamento e textura de malha calculados), sem copiar pixels originais e **sem gerador de imagem**, que não estava disponível neste ambiente. O acabamento é mais simples e mais liso que o dos inimigos pintados (Warrior, Orc). Se a identificação for aprovada mas o acabamento não, a mesma ficha pode orientar uma geração pintada.

## Pranchas descartáveis (escala real)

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

## Conferência da família por armadura equipada — 22/12/2026

Leitura estática do ACD.EXE, detalhes em [familia-por-armadura.json](arte/spellsword-v02/familia-por-armadura.json). **Corrige a identificação anterior:** a família CHN vinha da regra do OpenTESArena (armadura *permitida*); o executável usa a armadura *equipada*.

| Ponto | Situação |
| --- | --- |
| O sprite segue o material com 3+ peças equipadas incluindo couraça (`0x26D19`) | Comprovado no código |
| O inimigo humano sempre recebe 4 peças do mesmo material forçado (`0x252B3`, `0x202E6`) | Comprovado no código; coincide com UESP Monsters p.26 |
| Spellsword parte de couro e passa a malha se `rand%100 <= nível×10` (`0x1955D`, tabela `0x5D78`) | Comprovado no código |
| Códigos 0 placas, 1 malha, 2 couro | Inferência sólida: ordem da lista de famílias e frase do UESP |
| Spellsword nível 2 do piloto: **LTR (couro) em 79–89%**, CHN em 11–21%, nunca PLT ou MAG | Cálculo; o nível efetivo do registro (2 ou contado de zero) não foi confirmado |
| Warrior e Knight partem de malha e só passam a placas com a mesma chance | Achado lateral; o Warrior v01 (PLT) não foi alterado |

**0LTR masculino (consulta, não distribuível):** loiro, cabelo até a nuca; gibão de couro marrom texturizado de mangas longas, gola escura e abertura no peito com camisa vermelha e azul; cinto marrom com fivela de latão; meias-calças listradas verticalmente de vermelho e azul; botas escuras altas de cano dobrado; sem elmo e sem escudo. A variante 1LTR feminina usa roupa preta justa.

**Impacto na v02 se a base passar a LTR:** trocar na ficha e nos prompts a cota de malha e as braçadeiras bordô pelo gibão de couro, a camisa visível, as meias listradas e as botas de cano dobrado; trocar a referência 1 para `01–05LTRWLK`/`01LTRATT`; os critérios de "malha legível como metal" passam a "couro gasto legível". Contratos, câmera, espada, ausências e processo não mudam. A malha poderia ficar como variante futura de 11–21%.

**Decisão do responsável em 22/12/2026:** a v02 mantém a malha (CHN), como na ficha e nos prompts atuais, representando o caso de 11–21% dos sorteios. LTR fica registrado como o visual mais frequente, sem amostra.

## v02 — estado em 22/12/2026

**Geração pintada não executada: limitação do ambiente.** O ambiente do agente de qualidade não tem gerador de imagem, e a direção de arte não admite substituir a pintura por desenho procedural (motivo da reprovação da v01). Não há mestre nem candidato v02; nada foi apresentado como v02.

Pronto para quando houver mestres pintados:

- Prompts e referências por papel: [prompts.json](arte/spellsword-v02/prompts.json), [FICHA_BASE.md](arte/spellsword-v02/FICHA_BASE.md). Gerar primeiro o combate; conferir com a ficha; usá-lo como continuidade do mapa.
- Salvar os mestres com alfa real em `art/masters/spellsword-v02/battle-source.png` e `map-source.png`.
- `python tools/export-spellsword-v02.py`: recorta, escala às alturas do contrato (88 e 52 px), alinha o apoio (y=152 e y=76), grava em `art/candidates/spellsword-v02/` e monta as pranchas descartáveis de combate 1:1, mapa 1:1 e identidade. Recusa mestre sem transparência ou que não caiba na célula. Testado só com entradas fictícias, fora do repositório.

## Pendências para animação e implementação

1. Aprovação visual da identidade e do acabamento (ou pedido de versão pintada).
2. Decidir se a variante feminina 1CHN entra e como o gênero é sorteado.
3. Confirmar qual sobreposição de arma o original usa para humanos não PLT.
4. Combate: ataque, conjuração, dano e derrota; a folha do Warrior (4 fases por estado, 768×640) é o contrato mais próximo.
5. Mapa: quatro direções com três passadas cada (contrato 64×80 do Warrior).
6. Cadastro em Enemies/Troops, parâmetros, magias, resistência e loot, só em entrega atribuída.
7. Conferir no jogo, com patrulha e encontro reais, antes de qualquer aprovação.
