# Spellsword masculino — caminhada de mapa v01

Estado: **candidata aguardando avaliação visual**. Somente caminhada; nenhum cadastro funcional.

## Aprovações e base

O responsável aprovou nesta conversa as duas poses de `feature/opcional-hammerfell39-spellsword-v02`, commit `c653c9d63dc43d55e3611b937e3ecf05e2c1f27e`: espera de combate e mapa ao sul. A aprovação vale para essas imagens e identidade, não para esta caminhada. Os registros históricos da v02 permanecem preservados.

Branch desta entrega: `feature/opcional-hammerfell39-spellsword-caminhada`, baseada em develop `4a81915f96eac6f88f3a949152117edd51d11475`. O [briefing](arte/spellsword-walk-v01/briefing.json) e o [contrato de escopo](../tools/delivery-contracts/spellsword-walk-v01.json) foram registrados antes da geração, em `910f36a`. Não foi incorporada a branch inteira da v02: apenas referências aprovadas, byte a byte, para comparação e quadro central sul.

## Referências e adaptação

Referência principal: mestre de mapa aprovado; mestre de combate para rosto e materiais. Homem adulto, cabelo louro curto, malha de aço escuro, couro vinho, botas escuras e espada com guarda simples de latão. Sem raça atribuída pela região. Nenhum equipamento novo.

Consultados o [catálogo humano](referencias/CATALOGO_HUMANOS_MAGE_SPELLSWORD.md), o [inventário de extrações](referencias/INVENTARIO_EXTRACOES_ORIGINAIS.md) e a [distinção CHN/LTR](SPELLSWORD_FAMILIA_LTR_CHN.md). Os caches existentes CHN forneceram postura e alternância de passos; LTR foi contraste de armadura, não outra variante produzida. Cinco vistas originais não equivalem às quatro direções ortogonais adaptadas. A espada visível durante a caminhada é continuidade da identidade aprovada; não se afirma que a caminhada original desenhava essa camada. Malha CHN é uma variante possível, sem exclusividade.

O [registro de fontes](arte/spellsword-walk-v01/sources.json) identifica arquivos e hashes consultados. Pixels originais ficaram somente na prancha de estudo ignorada em `tmp/spellsword-walk/original-walk-reference.png`. Não foram copiados para os desenhos distribuíveis.

## Produção e contrato

Geração nativa de imagens: quatro mestres direcionais e duas poses corretivas de passo para os perfis. Uma tentativa intermediária de correção oeste foi descartada por alternância pouco clara e permanece apenas no cache da ferramenta. [Prompts iniciais](arte/spellsword-walk-v01/prompts.json) e [correções efetivas](arte/spellsword-walk-v01/generation-corrections.json) registram a sequência.

Folha PNG RGBA 192×320, três colunas e quatro linhas: sul, oeste, leste, norte. Células 64×80, corpo aproximadamente 52 px, apoio y76. Ciclo de prévia 0–1–2–1, 200 ms/quadro. É um timing de inspeção; nenhum parâmetro do jogo foi alterado.

O quadro sul central reutiliza exatamente os pixels aprovados. Os demais são pinturas geradas. Isolamento por componentes alfa>16 com `battle_components.cutouts`, escala proporcional por mestre, Lanczos com alfa pré-multiplicado, alinhamento pelo pivô superior da cabeça e apoio dos pés. Os mestres corretivos têm resolução própria, portanto escala própria até a mesma altura corporal; não foram deformados, espelhados ou pintados por código. Transformações, recortes, hashes e bounding boxes constam no [manifesto](arte/spellsword-walk-v01/walk-exports.json).

Espada na direita anatômica: à esquerda da imagem ao sul, à direita ao norte, braço distante no oeste e próximo no leste. Os perfis foram desenhados separadamente. Não se usou espelhamento automático.

## Avaliação isolada

- [Folha candidata](../art/candidates/spellsword-walk-v01/$Arena_spellsword_walk_v01.png).
- [Prancha 1:1 e 3× com pose aprovada](arte/spellsword-walk-v01/prancha-caminhada-1x1-3x.png).
- Previews: [sul](arte/spellsword-walk-v01/walk-preview/south.gif), [oeste](arte/spellsword-walk-v01/walk-preview/west.gif), [leste](arte/spellsword-walk-v01/walk-preview/east.gif), [norte](arte/spellsword-walk-v01/walk-preview/north.gif).

São montagens externas sobre piso existente, não capturas de inimigo funcional. Revisados enquadramento, continuidade de roupa, equipamento e passos. A leitura da malha, da espada e do rosto em 1:1 é limitada pela escala; os perfis apresentam diferenças de inclinação e silhueta que precisam de avaliação visual. O apoio foi normalizado, mas esse alinhamento técnico não demonstra ausência perceptiva de deslizamento. Não há aprovação automática de fluidez, anatomia ou lateralidade.

## Automações e limites

```powershell
python tools/export-spellsword-walk.py
python tools/check-spellsword-walk.py
node tools/verify-delivery.cjs --root . --base 4a81915f96eac6f88f3a949152117edd51d11475 --delivery HEAD --contract tools/delivery-contracts/spellsword-walk-v01.json --format text
```

O exportador adapta o precedente da caminhada do Mage e reutiliza o auxiliar de componentes existente, sem modificar aquele protótipo ou copiar anatomia. Execução explícita; lê os mestres e grava apenas candidatos e documentação desta caminhada. O checker é somente leitura: grade, 12 quadros distintos, alfa, apoio/margens, arquivos/hashes, quadro aprovado intacto, quatro GIFs com paleta compartilhada e duração, ausência de espelhamento pixel a pixel entre perfis. Bounding boxes são indicadores para inspeção, não critérios de aprovação estética. Nenhum comando geral de revisão, serviço ou teste de campanha foi criado.

Resultados estruturados e repetibilidade estão em `arte/spellsword-walk-v01/technical-check.json` e `repeatability.json`; o verificador local registra escopo, arquivos protegidos e Pages em `delivery-check.json`. O verificador não encontra todos os defeitos e não equivale a avaliação visual ou testes manuais integrados.

Resultado executado: checker `technical-pass_visual-pending`; 12 células distintas, quatro GIFs, apoio y76, altura ocupada 51–52 px e 19 referências originais disponíveis conferidas por hash. Duas exportações explícitas produziram os mesmos hashes da folha, prancha, GIFs e manifesto. Sintaxe Python, JSON e vínculos documentais conferidos. Os dois mestres aprovados externos conservaram seus hashes conhecidos. Verificador de entrega: `technical_pass`, sem caminhos fora do escopo, imagens aprovadas intactas e quatro propostas declaradas preservadas. O relatório versionado identifica o commit de produção `a403d58`; a execução final após adicionar evidências também deve passar. Contagens de campanha e regras de distribuição são não aplicáveis a esta proposta visual. Não houve execução no navegador, movimento funcional, testes de campanha ou consulta/publicação do Pages; a proteção do Pages conferiu sua declaração local. O fetch inicial foi feito pela preparação do agente; o verificador é local e não atualiza referências remotas.

Uma única worktree reutilizada: `D:/RPG Maker MV/Projects/Arena-worktrees/m02-nbones1`, agora na branch de caminhada. Retida enquanto a proposta aguarda avaliação. Caches originais e mestres aprovados somente lidos; nenhum cache/dependência duplicado. Prancha original temporária em `tmp/spellsword-walk/` retida para rastreabilidade local, fora do Git/pacote. As imagens-fonte da ferramenta permanecem em seu cache; seis mestres usados ficam nos caminhos próprios desta proposta. Nenhuma limpeza geral.

Runtime, campanha, piloto, parâmetros e saves intactos. Sem incorporação em main/develop. Pages congelado em `mq02-test-42bd59e`; sem deploy, tag ou release. WARDROBE permanece sem distribuição e com nichos físicos pendentes. Outras propostas e seleção mundial separadas, Claude pausado. Testes manuais integrados e M02-BAL adiados. Ataque, conjuração, reação, queda e integração não foram iniciados.
