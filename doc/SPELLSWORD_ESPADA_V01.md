# Spellsword — um ataque físico com espada v01

**Candidata aguardando avaliação visual.** Nenhum cadastro, integração funcional ou alteração de combate.

## Aprovações e escopo fixado

O responsável aprovou nesta conversa a caminhada de `03f1d76f55177b61462013dd7ff5a6f8c3683a1d`. Permanecem aprovadas espera de combate e pose de mapa ao sul em `c653c9d63dc43d55e3611b937e3ecf05e2c1f27e`. Esses PNGs não foram alterados; os registros históricos permanecem intactos. A aprovação não se estende a este ataque.

Branch `feature/opcional-hammerfell39-spellsword-espada-v01`, base explícita `03f1d76f55177b61462013dd7ff5a6f8c3683a1d`, develop integrado na origem dessa entrega: `4a81915`. Uma worktree seletiva em `D:/RPG Maker MV/Projects/Arena-worktrees/spellsword-espada-v01`. O [briefing](arte/spellsword-espada-v01/briefing.json) e o [contrato específico](../tools/delivery-contracts/spellsword-espada-v01.json) foram fixados em `a7ea9a8`, antes da geração: preparação, aceleração de um corte descendente, contato à esquerda e recuperação até a espera aprovada. Sem segundo golpe, magia ou equipamento novo.

## Referências efetivamente usadas

- Mestre de combate v02 aprovado, lido na worktree preservada `spellsword-v02`: rosto, cabelo louro curto, malha de aço, couro vinho, botas, joelheiras e espada simples de guarda de latão na direita anatômica.
- Extrações existentes masculinas `01CHNATT`, `01LTRATT` e `01SWORD`, três quadros de cada: nove imagens consultadas, sem nova extração. LTR foi contraste de família, não variante produzida.
- [Alinhamento/sincronização SWORD](SPELLSWORD_ALINHAMENTO_SWORD.md), [arma original](SPELLSWORD_ARMA_ORIGINAL.md) e [famílias CHN/LTR](SPELLSWORD_FAMILIA_LTR_CHN.md). As referências ainda descrevendo a v02 como pendente são registros históricos; o estado atual está acima, sem reescrevê-las nesta tarefa.
- Consumidores `Arena_BattleMotion.js` e `MV_MotionTimeline.js`, perfil de strike Warrior14 e precedente `export-mage-staff-attack.py` para formato, organização e montagem, sem copiar anatomia ou equipamento do Mage.

A pesquisa estática associa corpo e espada ao mesmo índice e desenha a camada SWORD depois do corpo. As fórmulas/origens e os três quadros frontais não comprovam a aparência final em jogo; duração/dano permanecem não confirmados pelo estudo. Não houve observação do DOS nesta tarefa.

**Adaptação:** quatro keyframes laterais pintados com corpo e espada juntos, golpe contra o jogador à esquerda e mão direita preservada. Não são reconstrução literal da câmera frontal nem cópia de pixels. A malha é a identidade aprovada, sem exclusividade original afirmada ou raça deduzida pela região. A mão livre apenas equilibra a ação.

## Entrega e exportação

- [Sprite sheet](../art/candidates/spellsword-espada-v01/Arena_Combat_spellsword_sword_attack_v01.png): 768×160 RGBA, quatro células de 192×160.
- [Preview animado](arte/spellsword-espada-v01/preview.gif): espera aprovada → preparação → aceleração → contato → recuperação → espera aprovada.
- [Prancha 1:1 e 2×](arte/spellsword-espada-v01/prancha-ataque-1x1-2x.png), identificada como montagem sobre fundo existente, sem execução no jogo.
- [Mestre gerado](../art/masters/spellsword-espada-v01/source.png), [prompt efetivo](arte/spellsword-espada-v01/prompts.json), [fontes](arte/spellsword-espada-v01/sources.json), [transformações/hashes](arte/spellsword-espada-v01/exports.json) e [descritor candidato](arte/spellsword-espada-v01/motion.json).

Geração nativa de imagens com o mestre aprovado e prancha de movimento original como referências; uma chamada, quatro poses. Scripts apenas isolam componentes alfa>16, recortam e aplicam uma escala proporcional global em Lanczos com alfa pré-multiplicado. Medição corporal separada da arma elevada: escala88/549; apoio152 e âncora de célula96/160. Pivô comum por coluna preserva o pequeno deslocamento de peso do contato, sem recentrar cada silhueta arbitrariamente. Não há desenho procedural, espelhamento, deformação, interpolação ou reconstrução da espada por código.

O descritor externo usa 12/12/10/14 atualizações e impacto visual proposto no índice2, conforme precedente ativo, apenas para inspeção. GIF arredondado para 200/200/170/230ms, com400ms na espera inicial/final. Nada foi registrado em dados de combate: dano, alcance, turno, custo e seleção de alvo continuam intocados. Um futuro processamento de impacto não foi implementado ou testado.

## Verificações e limitações

```powershell
python tools/export-spellsword-espada.py
python tools/check-spellsword-espada.py
node tools/verify-delivery.cjs --root . --base 03f1d76f55177b61462013dd7ff5a6f8c3683a1d --delivery HEAD --contract tools/delivery-contracts/spellsword-espada-v01.json --format text
```

Exportador reaproveita `battle_components.cutouts` e as convenções do ataque do Mage. Checker pequeno e específico, somente leitura: quatro quadros distintos, grade, alfa/margens, apoio, hashes, fontes disponíveis, referências aprovadas, timing/rects compatíveis e GIF com retorno visual idêntico. Não executa reparos, aprovação, merge ou publicação. Indicadores de altura corporal85,28–88px refletem flexão/inclinação; eixo aparente da lâmina estimado24,89–28,92px varia com pose/orientação. Esses números não são defeitos automáticos nem certificação de comprimento, anatomia ou fluidez. A pega pequena, a projeção da lâmina e a transição de volta à espera exigem inspeção humana. Revistos os quadros, mãos/arma, margens e composição; nenhum teste funcional ou aprovação manual presumidos.

Resultados técnicos e repetibilidade ficam em `arte/spellsword-espada-v01/technical-check.json` e `repeatability.json`; relatório de escopo em `delivery-check.json`. O verificador certifica somente contratos declarados, não todos os bugs nem qualidade artística. Critérios de distribuição, combate funcional, persistência e campanha são não aplicáveis a esta proposta. Sem bateria de campanha.

Resultado executado: checker `technical-pass_visual-pending`, nove referências originais disponíveis conferidas por hash, duas exportações com hashes idênticos da folha, descritor, manifesto, prancha e GIF. Sintaxe Python, JSON e links documentais passaram. Mestre aprovado de combate conservou o SHA-256 conhecido `56591ff8c9e3477794fbb52183e65c36bcbafd839f3fb939dd0b8a424077e3cb`. Verificador local `technical_pass`: escopo, arquivos protegidos, imagens e quatro propostas declaradas preservados; declaração local do Pages conferida, sem acesso público. O relatório identifica o commit de produção `af3cd5c`; a revisão final também executa o verificador após registrar as evidências. Diff de `data/`, `js/`, `img/`, workflow e política de pacote vazio. Não foram executados testes de campanha, sincronização funcional de impacto ou avaliação manual integrada.

## Preservação e retenção

Pixels originais somente na prancha temporária ignorada `tmp/spellsword-espada/original-attack-reference.png`; nenhuma instalação original, extração ou save foi modificado. Caches existentes reutilizados, sem duplicação de dependências ou cópias por captura. Mestre usado retido na proposta; saída original da ferramenta preservada em seu cache. Worktree única mantida enquanto aguarda avaliação. A caminhada e seus mestres permanecem protegidos em sua branch anterior; esta branch não os regenera.

Runtime, dados, mapas, parâmetros, recompensas e saves intactos. Sem cadastro no piloto/campanha ou merge em main/develop. Pages congelado em `mq02-test-42bd59e`; sem deploy, tag ou release. Propostas visuais e seleção mundial separadas. WARDROBE sem distribuição, nichos físicos pendentes. Claude pausado; testes manuais integrados e M02-BAL adiados. Nenhuma outra ação iniciada.
