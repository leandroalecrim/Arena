# Ajuda do inventário: nome, descrição e continuação

Origem: develop `759e6ab`. Diagnóstico: `97b70e5`. Aguardando revisão e avaliação visual; testes manuais adiados.

**Causa.** `lines()` separava o texto por qualquer espaço, inclusive a quebra entre nome e descrição, e descartava tudo após a terceira linha. A terceira linha também era cortada na base, pois as três somavam 72 px em um quadro de 68 px.

**Solução.** Só a janela de ajuda da cena passou de `Note` para `Help`, derivada dela em `Arena_Inventory.js`. `lines()`, `Note` e `Comparison` não mudaram.

- A primeira linha de "nome + quebra + descrição" recebe a cor de destaque. Mensagens sem quebra ficam na cor normal.
- As quebras da descrição são respeitadas e palavras maiores que a linha são divididas.
- Fonte 20 mantida; três linhas de 22 px cabem no quadro.
- Texto com mais de três linhas vira páginas. Uma coluna reservada mostra "Continua ▸", a página e "Shift ou clique"; na última, "◂ Início". Mudar a seleção volta à primeira página. O modal aberto bloqueia a paginação.

Entre os itens atuais, só a Poção de resistência ao fogo usa duas páginas (estimativa pela largura da fonte para os itens não capturados).

**Reprodução.** `node tools/test-inventory-help.cjs --base 759e6ab` gera `doc/evidencias/qualidade-ajuda-inventario`. No jogo: título, Inventário técnico, aba Inventário, setas entre os itens.
