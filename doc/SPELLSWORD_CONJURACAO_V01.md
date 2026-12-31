# Spellsword — conjuração corporal v01

**Candidata aguardando avaliação visual.** Uma sequência, sem magia específica, efeitos ou cadastro funcional.

## Autorização e continuidade

O responsável autorizou continuar a produção após o ataque `f52b23d29520566a066d75e2b5ba4bb9bc47ae89`. Registra-se autorização para esta conjuração, sem inferir aprovação visual do ataque, integração ou testes funcionais. As poses v02 de `c653c9d63dc43d55e3611b937e3ecf05e2c1f27e` e a caminhada de `03f1d76f55177b61462013dd7ff5a6f8c3683a1d` continuam aprovadas. Todos os PNGs anteriores foram preservados.

Branch `feature/opcional-hammerfell39-spellsword-conjuracao-v01`, base explícita `f52b23d29520566a066d75e2b5ba4bb9bc47ae89`. O [briefing](arte/spellsword-conjuracao-v01/briefing.json) e o [contrato de entrega](../tools/delivery-contracts/spellsword-conjuracao-v01.json) foram fixados em `8f108b9`, antes da geração. Uma única worktree seletiva: `D:/RPG Maker MV/Projects/Arena-worktrees/spellsword-conjuracao-v01`.

## Evidência e adaptação

A [pesquisa de estados](MAGE_ESTADOS_ATAQUE_CONJURACAO.md) relata, por interpretação estática do executável original, que Spellsword possui sinal de conjurador e passa pela rotina compartilhada. A conjuração usaria o quadro0 da caminhada; CHN/LTR não possuem arquivo SPL. Isso sustenta a ação de conjurar, **não um gesto original próprio observado**. Não houve observação no DOS ou nova investigação do executável.

Consultados catálogo, pesquisas [CHN/LTR](SPELLSWORD_FAMILIA_LTR_CHN.md), [arma](SPELLSWORD_ARMA_ORIGINAL.md), [alinhamento](SPELLSWORD_ALINHAMENTO_SWORD.md) e extrações existentes: três quadros masculinos de CHNATT, LTRATT e SWORD, além de CHNWLK0/LTRWLK0. A prancha existente de `01MAGSPL` foi referência limitada de gesto; seu uso no caminho original não foi encontrado e não se afirma impossível. Nenhum pixel, roupa, câmera frontal ou efeito luminoso do Mage foi transferido. [Fontes e hashes](arte/spellsword-conjuracao-v01/sources.json).

Este pedido autoriza expressamente adaptar o gesto corporal lateral do Spellsword. Não é extensão automática da antiga decisão de gesto próprio do Mage. A mão esquerda livre prepara, concentra e estende uma palma vazia para o jogador à esquerda; a mão direita anatômica segura a mesma espada em guarda baixa diagonal. A lâmina permanece abaixo do antebraço do gesto, sem atravessar a mão livre ou as pernas. Não se atribuiu magia, habilidade, projétil, elemento, custo, efeito ou inteligência de combate.

## Imagens e contrato candidato

- [Sprite sheet](../art/candidates/spellsword-conjuracao-v01/Arena_Combat_spellsword_cast_v01.png): quatro células192×160, folha768×160 RGBA.
- [Prancha 1:1 e2×](arte/spellsword-conjuracao-v01/prancha-conjuracao-1x1-2x.png), com espera aprovada antes/depois.
- [Preview animado](arte/spellsword-conjuracao-v01/preview.gif): preparação, concentração, liberação visual e recuperação, retornando à espera aprovada.
- [Mestre gerado](../art/masters/spellsword-conjuracao-v01/source.png), [prompt efetivo](arte/spellsword-conjuracao-v01/prompts.json), [exportações](arte/spellsword-conjuracao-v01/exports.json) e [descritor](arte/spellsword-conjuracao-v01/motion.json).

Uma chamada à ferramenta nativa de imagens, com mestre de combate aprovado como referência principal de identidade, escala, materiais e câmera. Conservados cabelo louro curto, rosto sem barba, malha de aço escuro, couro vinho, botas, joelheiras e espada com guarda simples de latão. Sem raça deduzida pela região, novo equipamento ou variante.

Organização técnica: componentes alfa>16 por `battle_components.cutouts`, recorte, escala proporcional única88/593 com Lanczos/alfa pré-multiplicado e pivôs fixos por coluna. Âncora de célula96/160, apoio152, corpo ocupado87,85–88px; eixo aparente estimado da lâmina28,54–28,86px. Nenhum desenho procedural, espelhamento, deformação ou interpolação. A espada não determina a escala do corpo. As medidas são indicadores para inspeção, não certificação de anatomia, comprimento real, pega ou fluidez.

O descritor externo segue o precedente de apresentação do Mage:10/12/10/12 atualizações, `impact:null`. O ponto visual proposto na palma esquerda aparece no quadro2, após22 atualizações; não é comando de lançamento. GIF arredonda para170/200/170/200ms, com400ms de espera antes/depois. Timings são apenas da montagem candidata, sem alterar turno ou regras do jogo. A espera aprovada é reutilizada intacta. Todos os previews são **montagens externas**, não execução funcional.

## Automações e resultados

```powershell
python tools/export-spellsword-conjuracao.py
python tools/check-spellsword-conjuracao.py
python tools/check-spellsword-espada.py
node tools/verify-delivery.cjs --root . --base f52b23d29520566a066d75e2b5ba4bb9bc47ae89 --delivery HEAD --contract tools/delivery-contracts/spellsword-conjuracao-v01.json --format text
```

O novo exportador reaproveita o procedimento da espada e o precedente de conjuração do Mage. Checkers compartilham somente o pequeno auxiliar [sprite_candidate_checks.py](../tools/sprite_candidate_checks.py): hashes/dimensões de imagens e conferência de células, alfa, margens, apoio e unicidade. Extração localizada no checker da espada, sem alterar seu exportador ou expectativas; os demais protótipos não foram uniformizados. [Compatibilidade](arte/spellsword-conjuracao-v01/helper-compatibility.json): saída anterior idêntica, uma fixture válida em memória e rejeição de hash de quadro, apoio e pin de imagem incorretos. Não houve enfraquecimento para fazer a candidata passar.

Automatizados grade, quatro quadros distintos, arquivos/hashes, preservação das referências, descritor, ponto visual, GIF de seis quadros com retorno idêntico e exportação determinística. Eliminam conferências manuais repetidas de arquivos/células e montagem de cada preview; não há estimativa artificial de tempo economizado. Postura, mãos, anatomia, coerência da espada, legibilidade1:1 e fluidez continuam avaliação humana. Conferidos visualmente os quadros e a prancha; isso não representa aprovação do responsável.

Resultados estruturados: `arte/spellsword-conjuracao-v01/technical-check.json`, `repeatability.json` e `delivery-check.json`. O verificador local certifica somente escopo/contratos declarados, não todos os bugs nem qualidade visual. Sem testes amplos de campanha, sincronia funcional, save/load ou acesso a saves pessoais. Critérios de distribuição e execução funcional são não aplicáveis.

Resultado executado: checker `technical-pass_visual-pending`, onze arquivos originais disponíveis conferidos por hash, além do mestre aprovado e prancha de gesto existente. Duas exportações produziram hashes idênticos da folha, manifesto, descritor, prancha e GIF. Compatibilidade do checker anterior confirmada novamente após a extração do auxiliar; sintaxe Python, JSON e links documentais passaram. Verificador de entrega `technical_pass`, zero divergências obrigatórias: escopo, arquivos protegidos, assets, quatro propostas declaradas e declaração local do Pages preservados. O relatório versionado identifica o commit de produção `a634c58`; o commit final de evidências também é verificado antes da publicação da branch. Consulta online do Pages e execução funcional não realizadas. Diff de dados/runtime/imagens anteriores/política de pacote vazio.

## Isolamento e retenção

Ferramentas requerem execução explícita; exportador grava apenas caminhos próprios da candidata/documentação, checkers são somente leitura. Não corrigem arte, aprovam, mesclam ou publicam automaticamente. Fontes originais e caches existentes apenas lidos, sem nova extração ou cópia por captura; prancha MAGSPL reutilizada na worktree preservada do Mage, fora do Git. Saída original da ferramenta mantida em seu cache e mestre utilizado retido nesta proposta. Worktree mantida durante avaliação, sem limpeza geral.

Runtime, dados, mapas, parâmetros, habilidades, recompensas, saves e PNGs anteriores intactos. Sem cadastro no piloto ou campanha, merge em main/develop, deploy, tag ou release. Pages congelado em `mq02-test-42bd59e`. Demais propostas e seleção mundial separadas. WARDROBE sem distribuição, nichos físicos pendentes. Claude pausado; testes manuais integrados e M02-BAL adiados. Nenhuma outra animação iniciada.
