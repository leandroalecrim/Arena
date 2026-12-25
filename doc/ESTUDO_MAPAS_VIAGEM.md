# Estudo: mapa local, mapa mundial e viagem

Pesquisa de 25/12/2026, branch `feature/qualidade-estudo-mapas-viagem`, origem `1e819e2004e222c82c3943213c5a17c96bf0c3b2` (develop). Nada foi implementado. O original e o projeto foram lidos, não executados.

## Conclusão

O original separa dois mapas: o **local**, para se orientar a pé, e o de **viagem**, que vai de Tamriel à província e dela ao destino. Antes de viajar, o jogador lê prazo, distância e data de chegada, e só parte ao clicar no cavalo.

O projeto já cobre o mapa de viagem e é mais claro ao distinguir local atual, destino disponível e indisponível. A leitura do código encontrou três falhas pequenas nele: a seleção se perde ao voltar, o destaque do mapa pode ficar no local anterior durante a confirmação e não há controle visível de Voltar para toque. O mapa local não existe no projeto e sua inclusão continua sem decisão.

Marcas usadas: **[Dado]** arquivo ou recurso existente; **[Código]** interpretação estática; **[Manual]**; **[Secundária]** wiki; **[Projeto]** código, documento ou captura já existente; **[Proposta]**. **Comportamento observado nesta pesquisa: nenhum.** A existência de um recurso não prova seu uso.

## Original: abrir os mapas

- [Código] M abre o mapa local; Shift+M abre o de viagem (0x2559F). No ícone da tela, os dois botões do mouse fazem a mesma separação. [Manual] Esquerdo abre o local, direito abre o de viagem (guia, p. 34).
- [Código] A viagem é recusada **antes** de o mapa abrir em três casos: fora de área externa, com inimigos próximos ou em certa condição a bordo de barco (0x257AF e 0x257FC). [Dado] Cada caso tem texto próprio, como "You cannot travel from here.". [Manual] É preciso sair do interior para viajar.

## Original: mapa local

- [Dado] AUTOMAP.IMG é um pergaminho com rosa dos ventos e a palavra Exit.
- [Código] O nome do lugar aparece no topo, e o personagem é uma seta que aponta para a direção em que olha (0x2CFE, 0x302F e 0x24129). A rosa dos ventos tem quatro áreas para rolar e uma no centro. Esc ou Exit fecham.
- [Manual] O centro da rosa volta ao personagem. O mapa mostra só o que já foi visitado e aceita anotações. Na região selvagem, mostra a área inteira e não aceita anotações (p. 34 e 56).
- [Código] Não foi identificada passagem direta do mapa local para o de viagem: são duas aberturas independentes.

## Original: de Tamriel ao destino

1. **Província.** [Dado] TAMRIEL.IMG mostra nove nomes. [Código] Cada um tem área de clique com contorno próprio, e a província atual recebe um rótulo de OUTPROV.CIF. [Manual] Esse rótulo é amarelo (p. 55).
2. **Locais.** [Dado] CITYDATA.65 traz 34 nomes em cada uma das oito províncias e um na Imperial Province. [Código] Cidades e vilas aparecem sempre; dungeons, só com um sinal de reveladas (0x272DF). [Dado] Nenhuma vem com esse sinal no arquivo inicial.
3. **Apontar.** [Código] O nome do local mais próximo do cursor acompanha o mouse; não é preciso acertar o ponto (0x27595).
4. **Escolher.** [Código] O clique abre um quadro com as informações da viagem, e o destino passa a piscar. O local atual tem contorno próprio e responde "You are already in…". [Manual] O contorno atual é amarelo; o do destino, vermelho.
5. **Viajar.** [Código] O cavalo inicia a viagem (0x2773D). Sem destino, um aviso pede a escolha. Não há outra confirmação, salvo um aviso de risco quando o personagem está em certas condições (0x27762).
6. **Buscar.** [Código] A luneta pede um nome; Enter sem nome abre a lista dos 32 povoados. Dungeons não entram na busca. [Manual] O guia chama esse ícone de sextante.
7. **Voltar.** [Código] Exit na província redesenha Tamriel; em Tamriel, Exit ou Esc fecham. A tabela dos três botões da província **não traz tecla própria**, nem Esc. [Secundária] A wiki descreve o mesmo caminho com Exit. [Manual] O cartão de referência avisa que o mouse é necessário.

### O que o jogador lê, e quando

| Momento | Informação |
| --- | --- |
| Ao clicar no destino | Nome, tipo e província; data atual; dias de viagem "com base no clima atual"; distância em km; data prevista de chegada |
| Ao clicar no cavalo | Aviso de risco, só em certas condições |
| Na chegada | Local, data e dias gastos |

Fonte: [Dado] textos em 0x3765F a 0x377D3 e 0x4251D; [Código] montagem em 0x273F3 e 0x27867.

Tempo e clima fazem parte da previsão. Não foi identificado texto de preço nem de encontro durante o trajeto **neste fluxo**; isso não prova que não existam em outro ponto. Nenhum desses sistemas foi investigado a fundo nem é proposto aqui.

## Comparação com o projeto

| Tema | Original | Projeto atual |
| --- | --- | --- |
| Abertura | M local, Shift+M viagem | M ou menu abrem o mapa mundial |
| Mapa local | Pergaminho com seta, rolagem e notas | Não existe |
| Localização | Província destacada e local contornado | Texto no topo, círculo duplo e "atual" |
| Destinos | Todos os povoados aceitos; dungeons após revelação | Atual, disponível e indisponível, por forma, cor e texto; dungeons de missão ocultas até a descoberta |
| Bloqueio de local | Antes de abrir | Consulta livre; motivo ao escolher |
| Achar um local | Apontar, buscar por nome ou lista | Lista alfabética com rolagem e mapa clicável |
| Antes de partir | Prazo, distância e data | "Sem custo, cura ou tempo adicional" |
| Confirmação | Cavalo | Viajar ou Cancelar, começando em Cancelar |
| Voltar | Exit em cada nível | Esc ou botão direito em cada nível |
| Teclado | Parcial | Completo |

Fontes: `js/plugins/Arena_WorldMap.js`, `doc/plugins/Arena_WorldMap.md`, `data/ArenaWorldMap.json`, `doc/MAPA_E_BUSSOLA.md`, `doc/DIRETIVA_DE_NAVEGACAO.md` e capturas em `doc/evidencias/mapa-mundial*`.

### Avaliação do projeto

- **Orientação e estados: bons.** O estado não depende só de cor, e o motivo aparece ao selecionar.
- **Entrada na província.** `showLevel` começa sempre no primeiro nome. Em Hammerfell é Belkarth Guard, indisponível, embora Rihad seja o local atual.
- **Retorno.** Voltar a Tamriel também leva ao primeiro nome, e não à província que estava aberta. Cancelar a confirmação preserva a escolha.
- **Clareza na confirmação.** Ao clicar num ponto do mapa, `select` e `pick` ocorrem juntos e a janela de confirmação impede a atualização do destaque. O rodapé nomeia o destino certo, mas o contorno pode continuar no anterior. `doc/evidencias/mapa-mundial/confirmacao.png` mostra esse efeito, com seleção feita pelo teste.
- **Toque.** Tocar na lista e no mapa funciona pelo código. Sair depende do gesto de dois dedos do motor; a tela só anuncia Esc. Não há teste de toque nos roteiros deste mapa.
- **Telas menores.** Na captura de 640×480 os textos cabem, mas a lista mostra três locais por vez e os pontos ficam próximos. A lista é o caminho mais seguro.

## Preservar e modernizar

**Preservar pela identidade:** o caminho Tamriel, província e destino; a geografia; o local atual sempre marcado; dungeons reveladas pela história; a leitura das informações antes de partir; o pergaminho e a rosa dos ventos como referência, caso um mapa local seja aprovado.

**Modernizar:** teclado completo, lista ao lado do mapa, motivo do bloqueio visível, Cancelar como opção inicial e retorno ao ponto anterior. O projeto já faz os quatro primeiros.

**Não copiar automaticamente:** calendário, clima, duração, distância e risco de viagem. O projeto adotou viagem sem tempo nem custo.

## Recomendações

1. **Já atendido:** distinção entre local atual, disponível e indisponível, motivo do bloqueio, sigilo das dungeons e confirmação segura. Manter.
2. **Possível correção, com requisito identificado:** ajustar seleção e retorno no mapa mundial. Requisito: NAV01, "Foco e retorno" e "Teclado, mouse e toque".
   - Voltar à província que estava aberta e, ao entrar, começar pelo local atual quando ele estiver ali.
   - Destacar no mapa o mesmo destino citado na confirmação.
   - Oferecer Voltar visível, utilizável por toque.
3. **Expansão de escopo:** mapa local consultável, com posição e direção do personagem. `MAPA_E_BUSSOLA.md` já o avalia e mantém a decisão em aberto. Este estudo acrescenta só a referência original.

Nenhum marco ou prioridade foi atribuído.

## Reprodução e limitações

```powershell
python -I tools/check-travel-map-original.py <pasta ARENA> <tmp/warrior/exe-unpacked.bin> <tmp/original-review/index.json> tmp/mapas <tmp/world-map>
```

- Requer Pillow, o executável já descompactado, o índice do BSA e as extrações anteriores, existentes no `tmp/` do repositório principal. As imagens saem em `tmp/`, fora do Git.
- Tamriel e Hammerfell foram reaproveitadas e conferidas byte a byte com `tmp/world-map`. São novas as decodificações de AUTOMAP.IMG e do primeiro quadro de MAPBLINK, MAPOUT, OUTPROV e STAFDUNG.
- As cores desses quatro quadros não foram confirmadas; as cores citadas vêm do manual.
- Endereços referem-se ao executável descompactado. O significado dos sinais internos é interpretação. As condições exatas do barco e do aviso de risco não foram identificadas.
- As três falhas do projeto vêm da leitura do código e de capturas antigas. Precisam ser reproduzidas antes de qualquer correção.
- Fontes e hashes: [manifesto](referencias/estudo-mapas-viagem-fontes.json). Testes manuais continuam adiados.
