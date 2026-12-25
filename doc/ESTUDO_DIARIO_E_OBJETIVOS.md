# Estudo: diário, registros e objetivos

Pesquisa de 25/12/2026, branch `feature/qualidade-estudo-diario`, origem `07ad1e3ecc44ddac6e38b4d67fee230f5d2d26bb` (develop). Nada foi implementado. O jogo original e o projeto não foram executados.

## Conclusão

O diário original é uma **lista de anotações com data**, não um sistema de quests. Ele guarda o que foi combinado e onde fica o lugar, mas não marca etapas, não informa conclusão e apaga os registros mais antigos.

O diário do projeto conserva a voz narrativa e acrescenta o que falta ao original: passo atual, passos concluídos, status e filtros. Essa direção já está aprovada e não precisa de mudança. A leitura dos textos encontrou dois problemas concretos em MQ02: um passo antecipa o ataque de Tharn, e a descrição da quest concluída ainda diz que falta sair da mina.

Marcas usadas: **[Dado]** arquivo ou recurso existente; **[Código]** interpretação estática; **[Manual]**; **[Secundária]** wiki; **[Projeto]** código, documento ou captura existente; **[Proposta]**. **Comportamento observado no jogo: nenhum.** Do projeto, só o modelo de leitura do diário foi executado, isolado em Node.

## Original: onde cada informação fica

| Informação | Onde aparece | Fica guardada? |
| --- | --- | --- |
| Compromisso ou pista de destino | Diário, com data | Sim, até ser apagada por registros novos |
| Fala, visão e narrativa | Tela de texto no momento do evento | Não foi identificado registro no diário |
| Localização | Marca no mapa de viagem; província citada no diário | Sim |
| Prazo de missão aleatória | Fala de quem contrata e registro no diário | Sim |
| Progresso da campanha | Contagem de partes do cajado, em mensagem própria | Pelo inventário |
| Conclusão de missão | Fala e recompensa | Não no diário |

Fontes: [Dado] TEMPLATE.DAT e textos do executável; [Código] rotinas citadas abaixo.

## Original: a tela

- **Abrir.** [Código] A tecla L abre o diário (0x255EC). [Manual] O ícone do pergaminho com linhas faz o mesmo (guia, p. 33).
- **Aparência.** [Dado] LOGBOOK.IMG é um pergaminho de tela inteira com o título "Journal" e as palavras "print" e "exit". O manual chama a tela de Logbook.
- **Ler.** [Código] Os registros aparecem do mais antigo ao mais novo, com a data em outra cor. Cada página tem até 13 linhas. "More..." indica continuação, e um clique fora dos dois botões avança (0x2810A).
- **Voltar uma página.** [Código] Não foi identificado comando para isso, nem seleção, filtro ou busca. Para reler, é preciso fechar e abrir.
- **Fechar.** [Código] Esc ou exit. [Manual] O cartão de referência confirma Esc.
- **Vazio.** [Dado] Há um aviso próprio: "Your logbook is empty."
- **Imprimir.** [Código] "print" envia o texto à impressora. [Manual] O guia recomenda imprimir para não perder registros.

## Original: o que entra e o que sai

[Código] Quatro chamadas à rotina de registro foram identificadas:

| Momento | Texto usado | O que informa |
| --- | --- | --- |
| Missão aleatória aceita | TEMPLATE 0039 a 0045 e série iniciada em 1277 | Quem pediu, o que fazer, onde e, na maioria, até quando |
| Busca de artefato | 0502 e 0503 | Dungeon e província do mapa; depois, do artefato |
| Local intermediário da campanha | 0535 a 0542 | Quem marcou o mapa e o nome do local |
| Dungeon do cajado revelada | 0525 a 0532 | Nome do local e província |

- **Atualização.** [Código] Um registro novo entra no fim, com a data. Não foi identificada rotina que marque, edite ou retire um registro por conclusão. [Secundária] O FAQ e a página de missões aleatórias dizem o mesmo.
- **Limite.** [Código] Quando o arquivo chega a 2.000 bytes, o registro mais antigo é removido antes de entrar outro (0x27FDB). [Manual] O guia fala em 16 registros. [Secundária] A wiki trata os dois números como equivalentes aproximados.
- **Arquivo.** [Dado] Cada save tem um `LOG.0x`. [Secundária] A wiki relata registros trocados entre saves e textos corrompidos.

### Como o jogador reconhece o próximo passo

- **Nas missões aleatórias**, o registro costuma trazer tarefa, destino e prazo. É o caso mais claro.
- **Na campanha**, o registro costuma dar só o lugar. [Dado] O de Stonekeep (0535) diz que o governante marcou o local no mapa, mas não menciona o pergaminho. O de Selene's Web (0537) cita o objeto. A tarefa completa fica na fala de quem pediu.
- **O que já foi feito** precisa ser lembrado ou deduzido pelo inventário, pelo mapa e pelas falas.
- [Dado] Um aviso relacionado a itens de missão manda consultar o diário: "See your logbook...".

## Comparação com o projeto

| Tema | Original | Projeto atual |
| --- | --- | --- |
| Organização | Anotações em ordem de data | Uma entrada por quest |
| Descrição | Uma ou duas frases por registro | Narrativa em primeira pessoa, revelada por etapa |
| Próximo passo | Deduzido do texto | Rótulo "Atual" |
| Já realizado | Não aparece | Passos marcados, com texto de conclusão |
| Status e filtros | Não há | Pendente ou Concluída; Pendentes, Concluídas e Todas |
| Data | Em cada registro | Não há; o calendário não faz parte da adaptação atual |
| Perda de registros | Os mais antigos são apagados | Não há |
| Navegação | Só avança | Rolagem nos dois sentidos, teclado, mouse e toque; mantém filtro, seleção e posição |
| Abertura | Tecla L ou ícone | Menu, opção Diário |
| Aviso de progresso | Não identificado no diário | Etapa concluída e quest concluída |
| Tela menor | Tamanho único | Abas em janela reduzida |

Fontes: [Projeto] `Arena_QuestJournal.js`, `MV_JournalModel.js`, `Arena_QuestNotices.js`, `ArenaQuestJournal.json`, `REVISAO_DIARIO_M01_16_R02.md`, `AVISOS_QUESTS_QUALIDADE.md` e capturas em `doc/evidencias/m01-16-r02`.

### Avaliação do projeto

- **Fidelidade: boa.** Local, quem pediu e motivo estão nos textos de MQ02. O projeto ainda explicita a tarefa de Stonekeep, que o registro original omite.
- **Próximo objetivo: claro.** O primeiro passo aberto recebe "Atual", e a lista abre nele. A exceção é a etapa 100 de MQ02, descrita abaixo.
- **Consulta e navegação: boas.** Atendem aos pontos de NAV01 examinados: foco, retorno, lista vazia, texto longo e toque.
- **Avisos: já implementados.** `Arena_QuestNotices` está ativo em `plugins.js`. Os testes automatizados estão registrados; a avaliação manual segue pendente.

### Dois problemas de texto em MQ02

1. **Antecipação.** Na etapa 100, com o fragmento recolhido e **antes** da visão, o diário já mostra "Superar a retaliação de Tharn e sair com o primeiro fragmento." O passo é revelado na mesma etapa que "Levar o fragmento à saída". Requisito: `BACKLOG_M02.md`, item Obrigatório: "Preservar conhecimento do jogador, sem spoilers futuros".
2. **Final desatualizado.** Na etapa 110, com status Concluída, a descrição termina em "Ainda preciso sair da mina com ele." Requisito: a fala 20 de `CAMPANHA_PRINCIPAL.md`, prevista para "Interface / diário", encerra com a retaliação superada e o retorno a Rihad. Esse texto não foi encontrado em `data/` nem em `js/`.

Os dois casos foram reproduzidos no modelo de leitura, sem abrir o jogo. O status e os passos concluídos estão corretos.

## Preservar e modernizar

**Preservar pela identidade:** a voz de anotação pessoal; o nome de quem pediu, o lugar e a província; o conhecimento limitado ao que o personagem descobriu.

**Manter como modernização aprovada:** descrição geral, etapas, status, filtros, avisos, rolagem e registro sem perda.

**Não copiar:** limite de registros, leitura só para a frente, ausência de conclusão e impressão. Data e prazo dependem de calendário e não são propostos.

## Recomendações

1. **Já atendido:** próximo passo, passos realizados, status, filtros, navegação e avisos de conclusão. Manter o design aprovado; falta só a avaliação manual dos avisos.
2. **Possível correção, com requisito identificado:** ajustar os dois textos de MQ02. O passo da retaliação deve aparecer só depois da visão, e a descrição precisa de um encerramento na etapa 110. O segundo ponto é só de dados. O primeiro pode exigir uma condição nova de revelação, porque a visão ocorre dentro da etapa 100 e o modelo hoje revela apenas por etapa.
3. **Melhoria futura:** abrir o diário direto do mapa pela tecla L, como no original. Hoje é preciso passar pelo menu. Nenhum plugin do projeto atribui função a L. Base: NAV01, "Caminhos curtos".

Nenhum marco ou prioridade foi atribuído.

## Reprodução e limitações

```powershell
python -I tools/check-logbook-original.py <pasta ARENA> <tmp/warrior/exe-unpacked.bin> <tmp/original-review/index.json> tmp/diario
```

Os dois problemas de MQ02, a partir da raiz do repositório:

```powershell
node -e "const M=require('./js/plugins/MV_JournalModel.js'),d=require('./data/ArenaQuestJournal.json').quests[1];for(const s of [100,110])console.log(M.entry(d,{stage:s,completed:s===110,objectives:{}}))"
```

- A ferramenta requer Pillow, o executável já descompactado e o índice do BSA, existentes no `tmp/` do repositório principal. A única extração nova é LOGBOOK.IMG, salva em `tmp/`, fora do Git.
- Endereços referem-se ao executável descompactado. As quatro chamadas são as chamadas diretas encontradas; acesso indireto não foi descartado.
- Os dez `LOG.0x` da instalação são idênticos, com quatro registros. Serviram para conferir o formato, não como prova de uma partida.
- A série de textos iniciada em 1277 foi conferida por amostra.
- Os três estudos anteriores (`97b70e5`, `788d850` e `b00c97f`) ainda não estão no develop.
- Fontes e hashes: [manifesto](referencias/estudo-diario-objetivos-fontes.json). Testes manuais continuam adiados.
