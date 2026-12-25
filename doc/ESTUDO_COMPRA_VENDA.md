# Estudo — compra e venda de itens no Arena original

25/12/2026. Pesquisa atribuída pelo Análise/PO. Branch `feature/qualidade-estudo-compra-venda`, origem develop `0552c8d`. **Sem implementação; aguarda avaliação do responsável.**

Fontes e endereços: [manifesto](referencias/estudo-compra-venda-fontes.json). Reprodução: `tools/check-shop-original.py`.

## Como ler as evidências

- **[Dado]** texto, tabela ou imagem dos arquivos originais.
- **[Código]** leitura estática do executável. O jogo não foi executado.
- **[Manual]** Player Guide ou Codex Scientia.
- **[Secundária]** páginas da UESP salvas em PDF.
- **[Projeto]** estado atual do Arena.
- **[Proposta]** sugestão deste estudo, sem efeito até ser aprovada.

**Comportamento observado: nenhum.** Não há captura ou partida do original nesta etapa. Tempo de resposta, som, rolagem e aparência das telas montadas continuam por observar.

## Resumo

O original mostra o preço já na lista, mas só avisa que falta ouro depois de o preço ser negociado. Cada operação trata um item, passa por oferta do lojista e termina em confirmação. O projeto ainda não tem comércio; portanto, as propostas são escopo futuro, não correções.

## Fluxo no original

### Abertura e seleção

1. Dentro da loja, o menu oferece Buy, Sell, Repair, Steal e Exit, com as letras B, S, R, T e E. **[Dado]**
2. Em Buy, se há armas e armaduras no estoque, o jogo pergunta qual tipo listar (W ou A). Se há só um tipo, abre a lista direto. **[Código]**
3. Em Sell, abre a lista dos itens da mochila, incluindo os equipados. **[Código]**
4. Ao concluir ou cancelar uma operação, volta ao menu da loja. Exit ou cancelar nesse menu encerra. **[Código]**

O estoque é guardado por loja e reaproveitado por menos de 1.440 minutos de jogo; depois é refeito. **[Código]** O manual confirma compra, venda e reparo como as três funções da loja. **[Manual]**

### Informações antes da decisão

| Tela | Mostra | Não mostra |
|---|---|---|
| Compra, armas | nome, mãos ocupadas, peso e preço | dano, comparação com o equipado, ouro disponível |
| Compra, armaduras | nome, parte do corpo, peso e preço | proteção, comparação com o equipado, ouro disponível |
| Venda | somente o nome | valor, condição, se está equipado, se a loja aceita |

As colunas vêm dos formatos de texto e das tabelas do executável. **[Dado] [Código]** “Não mostra” vale para a linha da lista; outros elementos da tela não foram observados. O manual manda consultar a condição pelo botão direito no inventário. **[Manual]**

### Preço e quantidade

- Cada operação trata **um item**. Não foi encontrado campo de quantidade nesse fluxo. **[Código]**
- Na venda, itens comuns partem de valor × condição atual ÷ condição máxima. Poções e acessórios mágicos partem de um quarto do valor; poção sem valor usa 100 como base, o que dá 25. O mínimo é 1. **[Código]** A UESP também registra 25 de ouro por poção. **[Secundária]**
- Esse é o valor de referência, não a primeira oferta. O lojista abre abaixo dele na venda e acima dele na compra. **[Código]**
- Alguns feriados reduzem o preço por tipo de item. Na tabela, um deles corta armas e armaduras pela metade e outro só armas. **[Dado] [Código]** Isso combina com o Merchants Festival e o Warriors Festival. **[Manual]**

### Confirmação e cancelamento

1. O lojista faz a oferta. Os botões são **Accept**, **Counter** e **Reject**. **[Dado] [Código]**
2. Counter abre “Enter counter offer :”. **[Dado]**
3. As rodadas são limitadas, no máximo oito. **[Código]** A UESP fala em seis, às vezes oito. **[Secundária]**
4. Havendo acordo, uma última pergunta usa **Yes**, **No** e **Cancel**. Só depois dela o ouro muda. **[Dado] [Código]**
5. Quando o preço é 1, não há contraproposta: aparece direto Yes, No e Cancel. **[Código]**
6. Recusar em qualquer etapa mantém ouro e itens. **[Código]**

As falas têm cinco grupos de 15 textos na compra e cinco na venda: oferta, acordo, proposta absurda, encerramento e nova oferta. É esse conjunto que dá personalidade ao lojista. **[Dado]**

### Restrições

| Situação | Quando avisa | Efeito |
|---|---|---|
| Mochila cheia | ao escolher Buy, antes da lista | não abre a compra |
| Ouro insuficiente | **depois do acordo** | compra desfeita |
| Peso acima do limite | depois do acordo e do teste de ouro | compra desfeita |
| Mochila vazia | ao escolher Sell | volta ao menu |
| Item que a loja não quer | depois de selecionado | recusa com fala, sem dizer o motivo |
| Item equipado | depois de selecionado | pergunta se deseja vender mesmo assim |

Todos os textos e a ordem dos testes foram localizados. **[Dado] [Código]** A loja recusa itens especiais e itens com condição zero. **[Código]** O Codex Scientia confirma que ela não compra artefatos. **[Manual]**

O item comum vendido entra no estoque com preço recalculado, não com o valor acordado. **[Código]** A UESP relata recompra por menos do que se recebeu e trata isso como erro do jogo. **[Secundária]** A ligação entre os dois fatos é provável, não comprovada.

### Navegação e retorno

- Menus aceitam letra. **[Dado]** Os botões da negociação têm faixas próprias para clique. **[Código]** Não foi confirmado se há tecla equivalente para eles.
- Depois de cada item, o retorno é ao menu da loja, não à lista. Vender cinco itens exige abrir Sell cinco vezes. **[Código]**

## Estado real do projeto

- **Não há loja jogável.** Nenhum mapa chama o processamento de loja, e as 16 portas de Equipamentos em Rihad continuam sem interior comercial. **[Projeto]**
- O ouro da equipe já existe e vem do loot. **[Projeto]**
- As quatro armas e as quatro armaduras têm preço 0. Só três poções têm preço: 50, 75 e 25. **[Projeto]**
- A cena de loja do motor ainda existe sem uso. Ela apaga itens que o ouro não paga, permite quantidade e volta à mesma lista. Também bloqueia a venda de qualquer item com preço 0; hoje, nenhuma arma ou armadura poderia ser vendida nela. **[Projeto]**
- `Arena_Inventory` já impede a venda de itens importantes, tanto na lista quanto na ação. **[Projeto]**
- A comparação de equipamentos do inventário já mostra atual, selecionado e variação. **[Projeto]**

`BACKLOG_M02.md` trata lojas completas como opcional e `QUALIDADE_01.md` as deixa fora. Nada disso é defeito.

## Recomendações

Três propostas para escopo futuro. **[Proposta]**

1. **Avisar antes de negociar.** Mostrar ouro, peso e espaço livres junto da lista, e marcar o que não cabe ou não pode ser pago. Preserva os limites do original e elimina a negociação que termina em “falta ouro”.
2. **Mostrar o que está em jogo no item.** Na compra, reutilizar a comparação com o equipado. Na venda, indicar equipado, condição, valor de referência e motivo da recusa. Manter a confirmação para item equipado e a proteção de itens importantes.
3. **Manter o lojista, encurtar o caminho.** Conservar oferta, fala e resposta Aceitar, Contrapropor ou Recusar, com teclado, mouse e toque. Voltar à mesma posição da lista após cada item e evitar a segunda confirmação quando o jogador aceita a primeira oferta sem mudança.

As três seguem NAV01. Preços, regras de oferta, feriados e estoque são decisões de economia e não fazem parte da proposta.

## Dependências registradas, sem investigação

Estalagens, reparo, identificação, roubo, cálculo completo da negociação, guildas, criação de magias, geração de estoque e economia por cidade. A rotina de negociação é compartilhada com guilda, taverna e reparo; mudá-la no futuro afeta os quatro usos.

## Limites

- Leitura estática, sem execução do original.
- O significado do valor que limita as rodadas e o cálculo exato das ofertas não foram fechados, por pertencerem à negociação completa.
- Os 75% de oferta inicial citados pela UESP não foram confirmados no executável.
- As falas originais não foram transcritas; o manifesto guarda contagem e hashes.
- Nenhum teste do projeto foi executado, pois não houve mudança de código, dados ou mapas.
