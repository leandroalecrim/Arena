# Auditoria focal: perspectiva, conexão e colisão no exterior de Rihad

Pesquisa de 25/12/2026, branch `feature/qualidade-auditoria-rihad`, commit inspecionado `0552c8deadfb48cc14988c148c70e9668b0dd19b` (develop). Nada foi corrigido: mapa, colisão, eventos e arte estão como no develop.

## Conclusão

A colisão do exterior está coerente com o cadastro, e as 380 portas urbanas só têm livre o lado de aproximação correto. A fonte relatada antes continua bloqueada pelos quatro lados. Os problemas reproduzidos são pontuais:

| Caso | Local (Map009) | Classificação | Impacto | Asset novo? |
| --- | --- | --- | --- | --- |
| R1. Portão da corte solto e atravessável | (360,384) | Confirmado | Bloqueio e interação | Não para a colisão; a decidir para o acabamento |
| R2. Tronco da palmeira fora da célula bloqueada | (363,9) e mais 11 | Confirmado | Bloqueio | Não |
| R3. Placas fora da superfície de apoio | 3 a leste, 3 ao sul | Confirmado | Orientação e estético | Não |
| R4. Toldos separados da porta | 3 ao sul, 3 a leste | Confirmado | Estético | Não |
| R5. Módulo da porta com material diferente da parede | 214 de 380 portas | Diferença confirmada; causa provável | Estético | Não |

Prioridade sugerida: R1 e R2, porque afetam por onde se anda. R3 e R4 têm a mesma origem e cabem numa só correção. R5 deve ser avaliado junto do REF08, que já guarda o acabamento dos vãos.

## Como ler

Cada caso separa cinco coisas: orientação da **superfície**, lado de **aproximação**, **perspectiva** desenhada, **posição** no mapa e área **vista** contra área **bloqueada**. Coordenadas são de tile (48 px), x para leste e y para sul. "Sul" é a face voltada para o sul, com o jogador abaixo dela.

A direção aprovada para as quatro orientações foi tomada como correta e não é questionada aqui. O original em primeira pessoa não foi usado para julgar perspectiva.

## Casos

### R1. Portão da corte: a folha não bloqueia e aceita entrada por trás

- **Superfície e aproximação:** porta de frente, com chegada pelo norte (360,383) andando para o sul.
- **Posição:** a folha ocupa x 359 a 361. O piso claro da passagem vai de x 356 a 361, então a metade esquerda fica sem folha. Não há parede nem batente ao lado.
- **Vista e bloqueio:** nenhuma célula do portão é sólida. O acesso é acionado só no tile central.
- **Esperado:** folha fechada bloqueia, e a corte é acionada pela frente.
- **Observado, com teclado:** o personagem entra em (359,384) e em (361,384), por cima da folha; passa para trás, em (359,385); e, de (360,385) para o norte, é levado à corte.
- **Evidência:** [frente](evidencias/rihad-auditoria-perspectiva-v01/portao-frente.png), [sobre a folha](evidencias/rihad-auditoria-perspectiva-v01/portao-folha-atravessada.png), [atrás](evidencias/rihad-auditoria-perspectiva-v01/portao-atras.png). Eventos 5 e 6 do Map009, ambos com `through`.
- **Já conhecido:** a falta de volume para o módulo de quatro faces está registrada como exceção em [Arena_RihadDecor](plugins/Arena_RihadDecor.md#arquitetura-gradual-na-campanha--26112026). A travessia da folha e a entrada por trás não constavam ali.
- **Menor correção:** bloquear as duas células laterais da folha e aceitar o acionamento apenas vindo do norte. Fechar ou justificar a metade esquerda do piso é decisão visual separada.

### R2. Palmeira PALM2: o tronco está em uma célula e o bloqueio em outra

- **Posição:** a base do tronco aparece de 47 a 61 px a partir da borda esquerda da célula cadastrada. Só 1 px fica dentro dela; o resto está na célula à direita.
- **Vista e bloqueio:** em (363,9), a célula bloqueada parece vazia. Em (364,9), onde o tronco aparece, o caminho está livre.
- **Esperado:** bloqueio na célula em que o tronco toca o chão.
- **Observado, com teclado:** de (365,9) o personagem entra em (364,9); de (362,9) é barrado antes de chegar ao tronco.
- **Alcance:** as 12 ocorrências de PALM2 têm a mesma medida. PALM1, PALM3, cactos e o poço NWELL2 apoiam-se na célula certa, com sobra de até 2 px.
- **Evidência:** [na célula do tronco](evidencias/rihad-auditoria-perspectiva-v01/palmeira-celula-do-tronco.png), [barrado na célula vazia](evidencias/rihad-auditoria-perspectiva-v01/palmeira-celula-vazia.png).
- **Menor correção:** deslocamento visual de −30 px em X para PALM2, com o mesmo `renderOffset` já usado na fonte. A colisão e o ponto lógico não mudam. Conferir se a copa deslocada não cobre algo indevido.

### R3. Placas: presas ao vão a leste e à cobertura ao sul

- **Leste** — (313,43), (334,46) e (373,97), porta voltada para leste e aproximação pela direita. A placa cobre metade da largura do vão e 46% da célula onde o jogador para. Parado diante da porta, o personagem esconde a placa.
- **Sul** — (337,64), (367,67) e (370,88), aproximação por baixo. Só cerca de 38% da placa fica sobre a face inclinada; o restante aparece sobre a cobertura.
- **Esperado:** suporte preso à face da parede, ao lado do vão.
- **Observado:** a leste, suporte na borda do vão, sobre a passagem; ao sul, suporte fora da face.
- **Colisão:** nenhuma. O defeito é só de leitura; as portas continuam acessíveis.
- **Causa, por leitura do código:** as alturas de 72 e 36 px foram definidas em 25/11 para a fachada antiga. A arquitetura de quatro faces entrou em 26/11 e mudou a superfície sem recalcular as placas.
- **Evidência:** [leste livre](evidencias/rihad-auditoria-perspectiva-v01/placa-leste-livre.png), [leste com o jogador](evidencias/rihad-auditoria-perspectiva-v01/placa-leste-aproximacao.png), [sul](evidencias/rihad-auditoria-perspectiva-v01/placa-sul.png).
- **Menor correção:** derivar o ponto de fixação da face do módulo (`rect` e `side`), ao lado do vão. Não há placa a oeste nem a norte no mapa, portanto esses lados não foram avaliados.

### R4. Toldos: sobre a cobertura, e não sobre a porta

- **Sul** — toldos em (335,62), (365,65) e (368,86). Ficam na fileira da cobertura, acima da face, e tapam parte do piso claro no fundo do vão. O centro do toldo está meio tile à esquerda do centro da porta.
- **Leste** — toldos em (313,39), (334,42) e (373,93), três fileiras ao norte da porta. Saem da borda da cobertura, num trecho sem face visível.
- **Esperado:** toldo preso à face, centrado no vão que protege.
- **Colisão e profundidade:** corretas. O personagem passa por baixo e fica encoberto, como convém a uma peça suspensa.
- **Evidência:** [sul](evidencias/rihad-auditoria-perspectiva-v01/toldo-sul-366.png), [leste](evidencias/rihad-auditoria-perspectiva-v01/placa-leste-livre.png).
- **Menor correção:** reposicionar pelos mesmos pontos de R3. A leste, decidir antes se o toldo pertence à porta ou a uma janela que não está desenhada.

### R5. Módulo da porta com parede e cobertura de outro material

- **Observado:** as 380 seções usam o mesmo tijolo avermelhado. Em 214, pelo menos parte da parede sólida em volta é de outro material: 56 ao sul, 59 a oeste, 50 a leste e 49 ao norte. O bloco de 3×3 aparece como remendo na cobertura e, ao sul, interrompe a faixa da parede.
- **Esperado:** módulo com o material da parede que o recebe, salvo intenção documentada. Não encontrei esse registro.
- **Causa provável:** as células de porta aparecem com o marcador `a` em [RIHAD_MATERIAIS_M02](mapas/RIHAD_MATERIAIS_M02.json), e o gerador aplica a essa letra a primeira família de parede. Não foi conferido no arquivo original se `a` era material ou apenas ausência dele.
- **Colisão:** sem relação. Os volumes 3×3 são sólidos por inteiro.
- **Evidência:** [sul em pedra clara](evidencias/rihad-auditoria-perspectiva-v01/placa-sul.png), [leste](evidencias/rihad-auditoria-perspectiva-v01/modulo-leste.png), [oeste](evidencias/rihad-auditoria-perspectiva-v01/modulo-oeste.png), [norte](evidencias/rihad-auditoria-perspectiva-v01/modulo-norte.png).
- **Menor correção:** no gerador, tomar a família da parede vizinha. Os materiais já existem no atlas. Testar primeiro uma porta por orientação.

## Verificado sem defeito

- **Colisão geral:** nas 150.544 células, passagem e bloqueio coincidem com a região do mapa mais as bases cadastradas. Não há parede atravessável nem piso bloqueado fora do cadastro. Isso não garante que o desenho de cada objeto coincida com a base: R1 e R2 são exatamente essa diferença.
- **Lado de interação:** cada uma das 380 portas tem uma única célula vizinha livre, a de aproximação.
- **Fonte (351,177):** bloqueada por teclado nos quatro lados; as 25 fontes têm o mesmo apoio visual. A confirmação do responsável continua pendente.
- **Portas nas quatro orientações:** folha, dobradiças e fechadura giram junto com a face, com a fechadura sempre do lado da rua. Norte e sul usam a folha feita para leste, girada pelo compilador; não vi divergência de perspectiva nas quatro amostras.

**Hipótese, não reproduzida como defeito:** o poço NWELL1 (5 ocorrências) tem o apoio visual até 10 px além da célula bloqueada, à esquerda. É pouco para afirmar que o personagem atravessa a pedra.

## Proposta de checklist para novas gerações

Para avaliação do Codex; as diretivas centrais não foram alteradas.

1. **Declarar antes de gerar:** orientação da face, lado de aproximação e largura livre.
2. **Uma amostra por orientação** (norte, sul, leste, oeste) na escala do jogo, com legendas ocultas.
3. **Girar é diferente de espelhar:** dobradiça, fechadura, letras e luz continuam coerentes em cada lado.
4. **Material do módulo igual ao da parede que o recebe,** inclusive na cobertura.
5. **Apoio medido em pixels:** a base opaca cai na célula bloqueada. Margem transparente não conta.
6. **Peças presas à face, não à grade:** placa e toldo usam a face do módulo e são recalculados quando a parede muda.
7. **Vão livre:** nada suspenso cobre a porta nem a célula de aproximação.
8. **Folha fechada bloqueia toda a sua largura,** e a interação só aceita o lado previsto.
9. **Testar andando** pelos lados possíveis, inclusive por trás, separado da avaliação visual.

## Reprodução e limites

`node tools/audit-rihad-perspectiva.cjs <pasta>` lê o mapa, abre servidor próprio e Chrome isolado, usa a sessão em RAM de Rihad e grava medições e capturas. Precisa de Playwright e sharp em `NODE_PATH`. O salvamento foi confirmado como bloqueado, e nenhum save pessoal foi aberto.

- O personagem foi posicionado perto de cada ponto; só o último passo foi dado por tecla. O percurso completo não foi jogado, e mouse e toque não foram testados.
- As capturas são recortes ampliados duas vezes, sem edição. As legendas de proximidade foram ocultadas.
- Não foi auditada toda Rihad: pousada, interior da corte e Arredores ficaram fora.
- Verificação técnica não equivale a aprovação manual.

Medições, arquivos e coordenadas: [manifesto](referencias/auditoria-rihad-perspectiva.json) e [medições](evidencias/rihad-auditoria-perspectiva-v01/medicoes.json).
