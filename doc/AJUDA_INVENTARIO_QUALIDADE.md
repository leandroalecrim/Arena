# Ajuda do inventário: nome, descrição e continuação

Origem: develop `759e6ab`. Diagnóstico: `97b70e5`. Revisão técnica integrada com evidências abaixo; avaliação manual/visual continua adiada, sem aprovação presumida.

**Causa.** `lines()` separava o texto por qualquer espaço, inclusive a quebra entre nome e descrição, e descartava tudo após a terceira linha. A terceira linha também era cortada na base, pois as três somavam 72 px em um quadro de 68 px.

**Solução.** Só a janela de ajuda da cena passou de `Note` para `Help`, derivada dela em `Arena_Inventory.js`. `lines()`, `Note` e `Comparison` não mudaram.

- A primeira linha de "nome + quebra + descrição" recebe a cor de destaque. Mensagens sem quebra ficam na cor normal.
- As quebras da descrição são respeitadas e palavras maiores que a linha são divididas.
- Fonte 20 mantida; três linhas de 22 px cabem no quadro.
- Texto com mais de três linhas vira páginas. Uma coluna reservada mostra "Continua ▸", a página e "Shift ou clique"; na última, "◂ Início". Mudar a seleção volta à primeira página. O modal aberto bloqueia a paginação.

Entre os itens atuais, só a Poção de resistência ao fogo usa duas páginas (estimativa pela largura da fonte para os itens não capturados).

**Reprodução.** `node tools/test-inventory-help.cjs --base 759e6ab` gera `doc/evidencias/qualidade-ajuda-inventario`. No jogo: título, Inventário técnico, aba Inventário, setas entre os itens.


## Integração técnica e verificações

Origem remota conferida: `feature/qualidade-ajuda-inventario`, `423f55033fc1c9c17d9f897d15a3b79ee95289e0`, filho de develop `759e6ab`. Somente essa entrega reunida em `feature/integracao-ajuda-inventario`, com o ajuste focal de revisão `9f4bc20`; branch de seleção do mapa mundial e propostas visuais continuam separadas.

**Ajuste localizado de revisão:** os testes fornecidos passaram, mas a inspeção reproduziu uma linha vazia descartada por Help.rows. A implementação final conserva uma linha vazia para cada parágrafo vazio, sem modificar wrap compartilhado, Note ou Comparison. Acrescentados ao teste somente o parágrafo vazio e o clique na ajuda com modal aberto. Nome/descrição continuam separados, CRLF e quebras respeitadas, fonte20 e paginação por Shift/clique mantidas. Nenhum redesenho ou regra de uso/transação alterada.

[Manifesto da integração](evidencias/ajuda-inventario-integracao/verificacao.json), [teste fornecido antes do ajuste](evidencias/ajuda-inventario-integracao/ajuda-original.json), [ajuda final](evidencias/ajuda-inventario-integracao/ajuda-final.json), [regressão do inventário](evidencias/ajuda-inventario-integracao/inventario.json), [reprodução controlada](evidencias/ajuda-inventario-integracao/quebra-vazia-antes.json) e [controle final CRLF](evidencias/ajuda-inventario-integracao/quebra-vazia-depois.json). Capturas do caso novo: [primeira página](evidencias/ajuda-inventario-integracao/depois-quebras-vazias-640x520.png), [segunda](evidencias/ajuda-inventario-integracao/depois-quebras-vazias-p2-640x520.png). Evidências do Claude acima preservadas como resultado da versão de origem.

- `test-inventory-help.cjs --base 759e6ab`: oito verificações resumidas finais, nas janelas816×624 e640×520. Casos de nome longo, descrição excedente, palavra sem espaços, texto real longo, quebra explícita e parágrafo vazio; todo conteúdo consultável, dentro do quadro e sem sobreposição. Seleção diferente reinicia página; Shift e clique avançam/ciclam, preservam índice e ficam bloqueados com modal visível. Setas/Tab/slots/equipamentos continuam atualizando a ajuda.
- Comparação de equipamento e confirmação de livro continuam idênticas à base **pixel a pixel** nas duas janelas; ler/paginar conserva o conteúdo serializado do save. Fora da classe Help e da troca de sua instanciação na cena, Arena_Inventory.js permanece igual à base. Atalhos PgUp/PgDn/Tab e transações não foram alterados.
- `test-inventory.cjs`:18cenários existentes passaram na árvore final, com servidor próprio e perfil descartável. Incluem confirmações/cancelamentos, arrasto, restrições e estoque obsoleto, trocas sem duplicação, consumo único de poções/livros, proteção de item de quest, salvar/carregar a fixture nova e equipamento em combate controlado. Nenhum teste amplo de campanha repetido.
- Contextos descartáveis do Chrome159 headless e portas locais livres. Textos sintéticos só em memória; fixture de save criada no próprio teste, não save histórico nem pessoal. Comparadores antigos `validate-inventory.cjs`/`test-inventory-touch.cjs` não foram reexecutados ou reparados; os registros históricos deles não contam como aprovação desta integração. Sem declaração de suíte completa aprovada ou teste de aparelho físico.

O formato dos saves, MV_EquipmentTransaction, persistência, recuperação, habilidades/atalhos, dados e lista de plugins permanecem preservados. Rihad/diário e demais integrações anteriores não foram tocados. Não há novo asset, comportamento comercial, atalho de campanha ou melhoria de outro estudo.

Roteiro manual futuro: na campanha, abrir Itens, escolher a Poção de resistência ao fogo e consultar todas as páginas com Shift/clique; trocar a seleção e conferir retorno à primeira página. Abrir/cancelar comparação ou confirmação de livro e conferir que a ajuda não pagina por trás do modal. Avaliação do responsável permanece adiada. Pages congelado em `mq02-test-42bd59e`, fonte `42bd59eeae94b13a634d9976557a75d0b357252f`, sem workflow disparado. Sem tag/release ou fechamento de marco.

Para repetir a revisão sem sobrescrever evidências autorais, definir `ARENA_EVIDENCE_DIR=tmp/inventory-help-current` e executar `node tools/test-inventory-help.cjs --base 759e6ab` com Playwright disponível em NODE_PATH. O servidor usado pelo teste escolhe uma porta livre.
