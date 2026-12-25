# Diagnóstico dos menus: personagem, inventário e equipamentos

25/12/2026. Primeira etapa do estudo dos menus de The Elder Scrolls: Arena, **somente documental**. Base: `origin/develop` em `6402a26f39ff3b7881f2f2db6e516eda17445425`. Branch: `feature/qualidade-diagnostico-menus`.

Este documento não autoriza implementação, não atribui marco nem prioridade e não altera propostas pendentes. Fontes, páginas e hashes estão em [diagnostico-menus-fontes.json](referencias/diagnostico-menus-fontes.json).

## 1. Conclusão

- **O inventário atual já resolve boa parte do que o original tinha de difícil.** Tudo fica numa cena, a descrição aparece ao focar o item e a troca de equipamento mostra o antes e o depois.
- **O original ainda é mais direto em dois pontos:** usar um item durante a exploração (uma tecla abre a lista) e ver os dados do personagem (uma tecla abre a ficha).
- **Há quatro correções pequenas de requisitos vigentes:** texto de ajuda sem separação, confirmação de livro redundante, seleção de personagem com um só ator e texto técnico visível em Status.
- **A comparação de equipamentos aprovada não precisa ser reaberta.** Nenhum problema concreto foi encontrado nela. Só os rótulos HP/MP, que vêm do banco de dados, divergem do painel.

## 2. Como ler as evidências

| Marca | Significado |
| --- | --- |
| **[F]** | Comportamento comprovado por fonte: manual, guia, README, wiki, código ou captura do projeto |
| **[I]** | Interpretação ou contagem derivada das fontes |
| **[A]** | Adaptação já aprovada ou decisão vigente do projeto |
| **[P]** | Proposta nova, sem aprovação |

"Comprovado por fonte" não significa observado no jogo: **o original não foi executado nesta tarefa**. Manual e guia são fontes oficiais da época. A wiki é secundária e aparece identificada.

## 3. Personagem e informações do jogador

**1. Organização no original**
- [F] A ficha tem duas páginas. A primeira reúne nome, raça, classe, atributos com modificadores, saúde, fadiga, ouro, nível e experiência, com os botões Done e Next Page (Player's Guide, pp. 13–15).
- [F] A segunda mostra a lista de equipamentos e a figura do personagem, com a proteção por parte do corpo (pp. 17–18).
- [F] Data, hora, condição e efeitos ativos ficam em outra consulta, a de status (p. 32).
- [F] A cor atrás do retrato indica a condição do personagem (Quick Reference Card).

**2. Navegação no original**
- [F] F1 ou clique no retrato abre a ficha. A tecla S ou o ícone de status abre a condição.
- [F] O Quick Reference Card avisa que o mouse é necessário para operar o jogo corretamente.
- [I] São 1 ação para ver a ficha, 2 para chegar ao equipamento e 2 para sair da segunda página.

**3. Mecânicas dependentes**
- [F] Atributos e modificadores, evolução, condição (veneno, doença), efeitos com duração, ouro e proteção por parte do corpo.

**4. Estado atual e registros**
- [F] Nível e EXP aparecem em Status. O ouro só aparece no menu principal. O Vigor aparece no inventário, mas não em Status nem no menu principal.
- [F] A evolução está dividida: Recursos / evolução no menu principal e Atributos no inventário.
- [F] Com um único personagem, Habilidade e Status ainda pedem um segundo Enter para escolhê-lo. Equipar já pula essa etapa.
- [F] Status mostra "Personagem técnico. Criação completa em M01-07." ao jogador ([captura](evidencias/qualidade-analise-menu/status.png)).
- Já registrado: REF15, decisões D1 a D7 em [ANALISE_MENU_PRINCIPAL_QUALIDADE.md](ANALISE_MENU_PRINCIPAL_QUALIDADE.md) e protótipo não integrado em `feature/qualidade-prototipo-menu` (`529350a`), que inclui uma tela Personagem.

**5. Preservar**
- [F] A ficha como lugar único da identidade do personagem: retrato, nome, raça, recursos, evolução e ouro.
- [A] Vida, Mana e Vigor como recursos; bônus raciais sem classes profissionais; um único personagem controlável.

**6. Modernizar**
- [P] Reunir nível, EXP, ouro e os três recursos num ponto só, aproveitando a proposta Personagem existente.
- [P] Não reproduzir a ficha em duas páginas nem a dependência do mouse.

## 4. Inventário e uso de itens

**1. Organização no original**
- [F] Lista única em texto, com rolagem e limite de 40 itens (p. 17). Segundo a wiki, itens de quest não contam nesse limite.
- [F] As cores comunicam estado: vermelho para o que não pode ser equipado, bege para o equipável, amarelo para o equipado e ciano para o mágico não identificado (pp. 17 e 31).
- [F] O clique direito abre as informações do item (pp. 17, 31 e 44). Uma captura da wiki mostra dano, peso e condição num painel inferior.

**2. Navegação no original**
- [F] Poções **não** são usadas pela ficha. O uso ocorre na exploração, pelo ícone da mão ou pela tecla U (p. 32).
- [F] Segundo a wiki, a lista de uso aparece no canto da tela e o item é usado com duplo clique.
- [F] Repetir a última magia tem atalho próprio: clique direito no ícone ou Shift+C (wiki).
- [I] São cerca de 2 ações para usar uma poção e 3 para consultar um item.

**3. Mecânicas dependentes**
- [F] Uso de poções e itens mágicos, identificação, peso, limite de itens, condição e reparo, descarte. Itens largados só permanecem no mesmo nível (FAQ da wiki).

**4. Estado atual e registros**
- [F] Grade de 3 por 3 com ícone, nome e quantidade, paginação, slots e recursos na mesma tela ([captura](evidencias/m01-17-r02/inventario-barras-depois.png)).
- [A] As três poções de recuperação têm uso direto, sem confirmação, com proteção contra acionamento duplo (M01-17).
- [A] Itens importantes são protegidos contra uso comum e descarte.
- [F] Livros e a poção de resistência ao fogo ainda passam por confirmação.
- [F] Atalhos numéricos e favoritos (REF01) funcionam somente em batalha. Não há atalho de item na exploração.
- Já registrado: acesso e uso de itens, destaque de raros no inventário e design das confirmações, como refinamentos futuros.

**5. Preservar**
- [F] A separação entre **usar rápido** na exploração e **organizar** no inventário.
- [F] O estado do item reconhecível na própria lista, sem abrir outra tela.
- [A] Ícones, quantidades, uso direto das poções e proteção dos itens importantes.

**6. Modernizar**
- [P] Lista curta de itens utilizáveis acessível no mapa, com teclado, mouse e toque.
- [P] Nome e descrição visualmente separados na ajuda.
- [P] Sinalizar o estado por mais de uma pista, nunca só por cor.

## 5. Equipamentos

**1. Organização no original**
- [F] A mesma lista do inventário, ao lado da figura do personagem, com proteção em sete regiões: cabeça, dois ombros, peito, mãos, pernas e pés (p. 18).
- [F] O item equipado permanece na lista, em outra cor.

**2. Navegação no original**
- [F] As fontes divergem. Manual e guia dizem que o clique esquerdo equipa; a wiki diz que um clique seleciona e o duplo clique equipa.
- [I] São 3 ou 4 ações desde a exploração, conforme a fonte.
- [I] Nenhuma fonte consultada descreve comparação lado a lado ou confirmação ao equipar. Isso é ausência nas fontes, não prova de que não existam.

**3. Mecânicas dependentes**
- [F] Restrição por classe, proteção por parte do corpo, peso, condição e itens mágicos equipados.

**4. Estado atual e registros**
- [F] Cinco slots: Arma, Escudo, Cabeça, Corpo e Acessório. É possível equipar por seleção ou arrasto.
- [A] A comparação mostra peça atual e selecionada, efeitos e oito parâmetros, com variação por cor, sinal e seta, e foco claro em Confirmar ou Cancelar ([captura](evidencias/qualidade-comparacao-equipamentos/depois-aumento-816x624.png)).
- [F] Quando só há uma opção no slot, a prévia abre direto.
- [F] A peça equipada sai da grade e aparece somente no slot.
- [F] Os rótulos da comparação são HP Máximo e MP Máximo, enquanto o painel ao lado usa Vida e Mana.
- [F] Equipar no menu principal abre a mesma cena do inventário em outra aba (D1 da REF15).

**5. Preservar**
- [F] Lista e personagem visíveis juntos.
- [A] Liberdade de equipamento, sem restrição por raça ou classe; arrasto; aparência ligada à armadura; comparação e confirmação aprovadas.

**6. Modernizar**
- [P] Alinhar os rótulos de vida e mana, após decisão sobre a nomenclatura.
- [P] Indicar na própria grade se a peça melhora ou piora o conjunto. É refinamento opcional: a comparação já traz essa informação.

## 6. Etapas para ações frequentes

Contagem **[I]** a partir das fontes e do código, sem cronometrar nem executar. Cada tecla ou clique vale 1. As setas para chegar ao item não entram na conta.

| Ação, partindo da exploração | Original | Atual, teclado | Atual, mouse |
| --- | --- | --- | --- |
| Usar poção | 2: U, escolher (3 com duplo clique) | 3: Esc, Enter em Item, Enter na poção | 3 |
| Consultar item | 3: F1, Next Page, clique direito | 2: Esc, Enter; a descrição segue o foco | 3 |
| Equipar peça | 3 ou 4, conforme a fonte | 4: Esc, Enter, Enter na peça, Enter em Confirmar | 4, ou arrasto e confirmação |
| Ver nível e experiência | 1: F1 | 3: Esc, Enter em Status, Enter no personagem | 4 |

A confirmação ao equipar explica a etapa adicional e é uma escolha aprovada. No menu principal, o primeiro clique num comando não selecionado apenas o seleciona; o segundo abre.

## 7. Temas pedidos

### Acesso rápido a itens
Em batalha, já atendido por atalhos e favoritos. Na exploração, usar uma poção exige abrir dois menus. A tecla U do original é uma referência direta para esse atalho. A diferença calculada é de uma ação, mas o ganho principal seria não sair do mapa.

### Descrições e informações redundantes
Foram encontrados três problemas concretos:
1. **Nome e descrição saem emendados.** A cena envia os dois em linhas separadas, mas o desenho da ajuda descarta a quebra. O resultado é "Poção de Vigor Restaura 50 de Vigor.", visível na [captura](evidencias/m01-17-r02/inventario-barras-depois.png). A função também corta o texto após três linhas sem avisar; nenhum item atual foi confirmado como cortado.
2. **A confirmação de livro repete o que a ajuda já mostra** e acrescenta outra frase sobre consumo. Para magia já conhecida, a tela pede confirmação antes de informar que nada acontecerá.
3. **"Operação concluída." após equipar** repete o que os slots e atributos já mostram.

### Comparação e confirmação de equipamentos
Já atendidas e aprovadas. Manter a confirmação: ela traz informação útil para decidir. Resta a divergência de rótulos HP/MP e Vida/Mana.

### Legibilidade em resoluções menores
A escala vem de [medição existente](evidencias/m01-17-r02/telas-menores.json); o tamanho final do texto é cálculo.

| Janela | Escala | Texto de 13 px (armadura) | Texto de 14 px (nome do slot) |
| --- | --- | --- | --- |
| 640 × 480 | 0,77 | 10 px | 10,8 px |
| 916 × 412 | 0,66 | 8,6 px | 9,2 px |

A [captura em 640 × 480](evidencias/m01-17-r02/janela-menor.png) não mostra cortes nem sobreposição, mas esses textos ficam muito pequenos. A tela inteira é reduzida em vez de reorganizada. Isso merece avaliação visual na REF14 e no MOBILE-01, não uma mudança isolada.

### Teclado, mouse e toque
- **Teclado:** todas as áreas do inventário são acessíveis por Tab, setas, Page Up e Page Down.
- **Mouse:** clique, arrasto e botão direito para cancelar.
- **Toque:** seleção e arrasto existem e devem ser mantidos. Abrir o menu com dois dedos já está na REF13.
- **Cuidado:** o clique direito para informações, usado no original, conflita com cancelar no projeto e não tem equivalente no toque. A descrição por foco atende melhor e não deve ser trocada.

## 8. Original, estado atual e proposta

Custo relativo: baixo é ajuste local; médio envolve uma tela ou entrada nova; alto exige regras, dados ou save.

| Tema | Original | Atual | Proposta | Benefício | Custo | Dependências | Classificação |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Descrição do item | Clique direito | Segue o foco | Manter | Consulta sem etapa extra | Nenhum | Nenhuma | Já atendido |
| Comparar e confirmar equipamento | Não descrito nas fontes | Comparação aprovada | Manter | Decisão informada | Nenhum | Nenhuma | Já atendido |
| Poções no inventário | Não usáveis pela ficha | Uso direto | Manter | Menos etapas | Nenhum | Nenhuma | Já atendido |
| Itens em batalha | Menu de uso | Atalhos e favoritos | Manter | Acesso imediato | Nenhum | Testes manuais adiados | Já atendido |
| Ajuda do inventário | Painel próprio | Nome e descrição emendados | Separar e sinalizar corte | Leitura imediata | Baixo | Arena_Inventory | Correção de requisito vigente |
| Livros | Não pesquisado | Confirmação repetida | Tirar repetição e avisar antes se a magia já é conhecida | Menos etapas vazias | Baixo | Arena_Inventory; decisão sobre manter a confirmação | Correção de requisito vigente |
| Habilidade e Status com um personagem | Ficha direta | Segundo Enter | Abrir direto | Uma etapa a menos | Baixo | REF15 | Correção de requisito vigente |
| Texto técnico em Status | Sem equivalente | Visível ao jogador | Remover ou substituir | Acabamento | Baixo | Autorização para alterar conteúdo | Correção de requisito vigente |
| Dados do personagem | Reunidos na ficha | Espalhados em telas | Um ponto único | Informação fácil de achar | Médio | D1 a D6 da REF15 | Melhoria futura |
| Itens na exploração | Tecla U | Só pelo menu | Lista rápida no mapa | Uso sem abrir o inventário | Médio | REF01, REF13, teclas e bloqueios de cena | Melhoria futura |
| Rótulos HP/MP | Health e Spell Points | Dois padrões | Escolher um só | Consistência | Baixo | Decisão de nomenclatura; banco de dados | Melhoria futura |
| Estado do item na grade | Cores | Sem destaque de raro ou melhoria | Marca com ícone e texto | Triagem rápida | Baixo a médio | Pendência de raros | Melhoria futura |
| Textos pequenos | Não avaliado | Até 8,6 px calculados | Avaliar reorganização | Legibilidade | Médio | REF14, MOBILE-01 | Melhoria futura |
| Identificação, condição e reparo | Existem | Não existem | Não propor agora | Fidelidade de regras | Alto | Dados, save, lojas, balanceamento | Expansão de escopo |
| Peso e limite de 40 itens | Existem | Não existem | Não propor agora | Fidelidade de regras | Alto | Balanceamento e proteção de quest | Expansão de escopo |
| Proteção por parte do corpo | Sete regiões | Slots e Resistência | Não propor agora | Fidelidade de regras | Alto | Combate, itens, artes | Expansão de escopo |

## 9. Recomendações para discussão

A ordem facilita a conversa e não define prioridade.

1. **Limpar textos e etapas vazias.** Separar nome e descrição, reduzir a confirmação de livros, abrir Habilidade e Status direto e remover o texto técnico. São correções pequenas, sem regra nova.
2. **Decidir a tela Personagem já proposta.** O original confirma o valor de reunir nível, experiência, ouro e recursos. A decisão cabe à REF15; este estudo só acrescenta a referência.
3. **Avaliar uma lista rápida de itens na exploração.** Inspirada na tecla U e reaproveitando a lógica dos favoritos. Antes, é preciso definir quais itens entram, a tecla e o acesso por toque.

## 10. Limitações

- O original não foi executado. O gesto exato para equipar e a aparência das telas na versão instalada continuam sem observação direta.
- O projeto também não foi executado. O estado atual vem de código, dados, documentos e capturas existentes, algumas anteriores à base, sempre comparadas com o código vigente quando sustentam um problema apontado.
- Contagens de etapas e tamanhos de texto são calculados, não testados com jogador.
- Battlespire não foi consultado; as fontes do Arena bastaram para este recorte.
- Não existe `AGENTS.md` no repositório. Foram seguidas as diretivas em `doc/`. `BACKLOG_M01.md`, `BACKLOG_M02.md` e `REFINAMENTOS_POS_INTEGRACAO_M01.md` foram consultados por busca nos temas do recorte, não lidos por inteiro.
- Os testes manuais continuam adiados e pendentes. Nada aqui equivale a aprovação visual ou funcional.

## 11. Próximos recortes possíveis

Lista sem pesquisa e sem ordem: magias e grimório; diário e registro de missões; mapa e viagem; lojas e serviços; descanso; saque; salvar, carregar e opções.
