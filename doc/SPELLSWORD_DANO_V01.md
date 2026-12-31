# Spellsword — reação ao dano v01

**Candidata aguardando avaliação visual.** Uma reação corporal genérica; sem queda, cadastro ou regras de dano.

## Aprovações e base

O responsável aprovou explicitamente o ataque com espada `f52b23d29520566a066d75e2b5ba4bb9bc47ae89` e a conjuração `0dde53639a09314c501e12a937e2bd6afb179eab`. Permanecem aprovadas as duas poses v02 de `c653c9d63dc43d55e3611b937e3ecf05e2c1f27e` e a caminhada de `03f1d76f55177b61462013dd7ff5a6f8c3683a1d`. Essas aprovações são visuais; não autorizam cadastro, integração ou validação funcional por associação. Registros anteriores de pendência permanecem históricos e não são reescritos.

Branch `feature/opcional-hammerfell39-spellsword-dano-v01`, base explícita `0dde53639a09314c501e12a937e2bd6afb179eab`. [Briefing](arte/spellsword-dano-v01/briefing.json), aprovações e [contrato de escopo](../tools/delivery-contracts/spellsword-dano-v01.json) registrados em `cfe2314` antes da geração. Uma worktree seletiva: `D:/RPG Maker MV/Projects/Arena-worktrees/spellsword-dano-v01`.

## Fontes e adaptação

A [pesquisa existente de dano/derrota](HUMANOS_DANO_DERROTA_ORIGINAL.md) e seu [anexo estático](evidencias/humanos-dano-derrota.json) registram ausência de quadros próprios de dano nas famílias CHN/LTR consultadas. Pela interpretação estática, o humano manteria o quadro atual e o sangue seria um efeito separado. Não houve observação no DOS nesta tarefa; ausência de quadros não torna esta reação uma reprodução literal do original.

As extrações existentes CHN/LTR, SWORD e caminhada0 foram reutilizadas para postura, roupa e equipamento, não como quadros de reação inexistentes. Consultados inventário/catálogo e pesquisas integrados; nenhuma extração ou leitura nova do executável. [Fontes, proveniência e hashes](arte/spellsword-dano-v01/sources.json). Pixels originais permanecem nos caches existentes, fora do Git.

Mestre de combate aprovado como referência principal: mesmo rosto sem barba, cabelo louro curto, proporções, malha de aço escuro, bracers/cinto vinho, botas, joelheiras e espada simples de guarda de latão. Sem raça atribuída pelo local. O precedente do Mage fornece formato e apresentação, não anatomia ou movimento copiados.

**Adaptação autorizada:** impacto vindo da esquerda; tronco/cabeça recuam moderadamente à direita enquanto os pés continuam apoiados; recuperação controlada e retorno à guarda. A espada acompanha a mão direita anatômica em posição baixa à esquerda, sem soltar ou cruzar o corpo. A mão esquerda equilibra o movimento. Sem sangue, ferimentos persistentes, magia, som, equipamento novo, queda ou morte.

## Materiais de avaliação

- [Sprite sheet](../art/candidates/spellsword-dano-v01/Arena_Combat_spellsword_hurt_v01.png), quatro células192×160 em folha768×160 RGBA.
- [Prancha comparativa1:1 e2×](arte/spellsword-dano-v01/prancha-dano-1x1-2x.png).
- [Preview animado](arte/spellsword-dano-v01/preview.gif), com espera aprovada antes e depois da reação.
- [Mestre](../art/masters/spellsword-dano-v01/source.png), [prompt efetivo](arte/spellsword-dano-v01/prompts.json), [transformações/hashes](arte/spellsword-dano-v01/exports.json) e [descritor candidato](arte/spellsword-dano-v01/motion.json).

Os previews são **montagens externas**, sem execução funcional. Reutilizam exatamente a imagem de espera aprovada e um recorte de fundo existente. Não representam combate, efeitos de dano ou reposicionamento implementados no jogo.

Geração nativa de imagens; código apenas para componentes alfa>16, recorte, escala proporcional única do atlas com alfa pré-multiplicado/Lanczos e organização de quadros. Pivôs fixos por coluna e apoio152 preservam o registro dos pés, sem recentrar a silhueta por quadro. Corpo próximo de88px, âncora de célula96/160. Arma não determina a escala. Sem pintura procedural, espelhamento, deformação ou interpolação.

O descritor externo adota o precedente de apresentação Mage5/7/8/10 atualizações, `loop:false`, `impact:null`; GIF arredondado80/120/130/170ms, com400ms na espera inicial/final. Somente timing da candidata: não altera interrupção de ações, invulnerabilidade, atributos, dano ou duração de turno.

## Automações e limites

```powershell
python tools/export-spellsword-dano.py
python tools/check-spellsword-dano.py
node tools/verify-delivery.cjs --root . --base 0dde53639a09314c501e12a937e2bd6afb179eab --delivery HEAD --contract tools/delivery-contracts/spellsword-dano-v01.json --format text
```

Reutilizados o procedimento recente de exportação, `battle_components.cutouts` e `sprite_candidate_checks.py`. O auxiliar compartilhado e seus consumidores anteriores não foram alterados, dispensando repetição dos checks anteriores por compatibilidade. Nenhum auxiliar, framework, daemon ou revisão geral novo. O checker específico é somente leitura; o exportador exige execução explícita e grava apenas candidata/documentação desta reação.

Automatizados arquivos/dimensões/grade, alfa/margens, quatro quadros distintos, hashes, referências anteriores fixadas, apoio, descritor, duração do GIF e retorno idêntico à espera, além de exportação determinística. Medidas de silhueta, altura corporal e eixo aparente da espada são indicadores para inspeção. Não aprovam anatomia, fluidez, pega ou comprimento físico da arma. Essas avaliações permanecem humanas; não há correção artística, aprovação, merge ou publicação automáticos.

Resultados: `arte/spellsword-dano-v01/technical-check.json`, `repeatability.json` e `delivery-check.json`. Verificador local certifica escopo e contratos declarados, não todos os bugs ou qualidade visual. Critérios de integração, distribuição, combate funcional e persistência são não aplicáveis. Sem bateria de campanha, alteração/acesso a saves pessoais ou aprovação manual presumida.

Resultado executado: checker `technical-pass_visual-pending`, onze arquivos originais disponíveis conferidos por hash, mestre aprovado e evidência estática conferidos. Duas exportações geraram os mesmos hashes de folha, manifesto, descritor, prancha e GIF. Sintaxe Python, JSON e vínculos documentais passaram. Altura corporal indicada85,53–88px, com flexão/recuo, e eixo aparente estimado da lâmina26,92–28,97px; escala única88/606 e apoio152. São medidas de inspeção, não aprovação de qualidade visual. Verificador `technical_pass`, zero divergências obrigatórias: escopo, arquivos protegidos, imagens fixadas, quatro propostas declaradas e declaração local do Pages preservados. Relatório versionado referente à produção `f9c9b92`; a revisão final após registrar evidências também executa o verificador. Runtime, dados, imagens anteriores e auxiliar compartilhado sem diff. Não houve consulta online do Pages, teste de campanha ou execução funcional.

## Isolamento e retenção

Todos os PNGs anteriores, runtime, dados, mapas, habilidades, parâmetros e recompensas permanecem intactos. Nenhum cadastro no piloto/campanha ou merge em main/develop. Propostas anteriores e seleção mundial preservadas separadamente. Pages congelado em `mq02-test-42bd59e`, sem deploy, tag ou release.

Uma worktree para toda a entrega; caches/extratos somente lidos, sem duplicação de dependências ou cópias por captura. Saída da ferramenta mantida em seu cache e mestre usado retido na proposta. Worktree permanece enquanto aguarda avaliação, sem limpeza geral. WARDROBE sem distribuição, nichos físicos pendentes. Claude pausado; testes manuais integrados e M02-BAL adiados. Nenhuma queda ou outra animação iniciada.
