# Spellsword — queda de combate v01

**Candidata aguardando avaliação visual.** Somente queda; sem cadastro ou integração funcional.

## Aprovação e base

O responsável aprovou a reação ao dano de `56f1d51a2a610f1b9320b8fbf5a6c36877006b5a`. Permanecem aprovadas poses v02 `c653c9d`, caminhada `03f1d76`, ataque `f52b23d` e conjuração `0dde536`. A aprovação visual não é autorização de integração, cadastro ou testes funcionais. PNGs e registros anteriores preservados.

Branch `feature/opcional-hammerfell39-spellsword-queda-v01`, base explícita `56f1d51a2a610f1b9320b8fbf5a6c36877006b5a`. [Briefing](arte/spellsword-queda-v01/briefing.json) e [contrato específico](../tools/delivery-contracts/spellsword-queda-v01.json) fixados em `2b6b77b`, antes da geração. Uma worktree seletiva: `D:/RPG Maker MV/Projects/Arena-worktrees/spellsword-queda-v01`.

## Referências e adaptação

Consultadas a [pesquisa de dano/derrota humana](HUMANOS_DANO_DERROTA_ORIGINAL.md), o [anexo estático](evidencias/humanos-dano-derrota.json), inventário/extrações CHN/LTR e recursos SWORD existentes. As famílias examinadas não fornecem quadros próprios de queda; a pesquisa descreve, por interpretação estática, troca direta pelo DEADBODY genérico. Não houve observação no DOS ou nova leitura do executável. Não se alega fidelidade literal desta transição.

O mestre de combate aprovado é a referência de identidade, materiais, proporções, câmera lateral e equipamento: cabelo louro curto, rosto sem barba, malha de aço escuro, couro vinho, botas/joelheiras e espada simples com guarda de latão na direita anatômica. Nenhuma raça inferida por região ou equipamento novo. As extrações fundamentam aparência, não movimento de queda inexistente. [Fontes e hashes](arte/spellsword-queda-v01/sources.json).

Precedente técnico do Mage apenas para seis quadros, densidade corporal comum, enquadramento variável e preview não repetido. Não foi usada sua imagem, anatomia ou gesto na geração.

**Adaptação autorizada:** perda de equilíbrio, descida, apoio da mão esquerda, contato lateral, acomodação e pose imóvel. O corpo termina sobre o lado esquerdo, cabeça à esquerda dos pés. A mão direita não solta a espada: abaixa a lâmina continuamente até o chão à frente do corpo, apontada à esquerda, separada de tronco e pernas. Sem sangue, ferimentos, som, efeitos ou desmembramento. A pose final pertence ao combate, não a um cadáver de mapa.

## Materiais e enquadramento

- [Sprite sheet](../art/candidates/spellsword-queda-v01/Arena_Combat_spellsword_fall_v01.png):1152×160 RGBA, seis células192×160.
- [Prancha sequencial1:1/2×](arte/spellsword-queda-v01/prancha-queda-1x1-2x.png).
- [Preview animado](arte/spellsword-queda-v01/preview.gif): toca uma vez e segura o último quadro por3s. Reabrir para rever; não há retorno à espera ou transição de ressurreição.
- [Mestre gerado](../art/masters/spellsword-queda-v01/source.png), [prompt efetivo](arte/spellsword-queda-v01/prompts.json), [registro manual](arte/spellsword-queda-v01/registration.json), [transformações/hashes](arte/spellsword-queda-v01/exports.json) e [descritor externo](arte/spellsword-queda-v01/motion.json).

Uma chamada de geração de imagens. Componentes alfa>16, recorte e escala proporcional88/510 única para o atlas, com Lanczos/alfa pré-multiplicado. Pivôs de mundo fixos por coluna e contatos de piso inspecionados no mestre, sem recentrar cada pose pela silhueta. A altura ocupada diminui88→77→55→45→35→35px; nenhuma pose deitada foi aumentada ou comprimida para manter altura. O envelope coube na primeira largura192, sem padding adicional ou alteração do consumidor. Escala/registro iniciais mantêm a referência de âncora96/160 e piso152. A posição inicial é apresentada ao lado da espera aprovada intacta para inspeção de continuidade.

As superfícies de apoio mudam de botas para mão, quadril/lado e corpo; não se aplicou cegamente o teste de altura ou borda inferior constante dos sprites em pé. As medidas de registro não são simulação de física nem prova de peso/continuidade anatômica. Pega da mão direita e leitura de rosto/espada em1:1 continuam sujeitos à avaliação visual. A pose final permanece exatamente a mesma imagem durante a pausa, sem movimento ou transformação adicional.

Descritor candidato:8/10/10/10/12/36 atualizações, `loop:false`, `impact:null`, conforme precedente de apresentação do Mage. GIF arredondado400ms de espera inicial,130/170/170/170/200ms e3000ms finais; sem extensão de repetição. Apenas montagem externa sobre fundo existente, sem execução do jogo. Não altera remoção do inimigo, recompensas, regras de derrota, turno ou combate.

## Automação e limites

```powershell
python tools/export-spellsword-queda.py
python tools/check-spellsword-queda.py
node tools/verify-delivery.cjs --root . --base 56f1d51a2a610f1b9320b8fbf5a6c36877006b5a --delivery HEAD --contract tools/delivery-contracts/spellsword-queda-v01.json --format text
```

Reutilizados `battle_components.cutouts`, `sprite_candidate_checks.sha/check_hashed_images` e convenções dos exportadores recentes/Mage. O checker faz conferências locais próprias para a geometria variável da queda; não chama o teste de atlas em pé que exige borda inferior constante. Auxiliar compartilhado e seus outros consumidores intactos; sem regressão de compatibilidade introduzida ou necessidade de repeti-los. Nenhum framework, daemon, IA externa ou comando geral novo. Execução explícita: exportador grava apenas materiais desta proposta; checker somente leitura, sem correções, aprovação, merge ou publicação automática.

Automatizados grade/seis quadros, dimensões, alfa/margens, hashes, referências, registro de escala/piso, descritor, preview sem loop e exportação determinística. Alturas, envelopes e eixo aparente da lâmina são indicadores, não aprovação de anatomia, peso, fluidez ou encaixe da espada. Registros estruturados em `arte/spellsword-queda-v01/technical-check.json`, `repeatability.json` e `delivery-check.json`. Critérios de campanha, cadáver persistente, loot e integração funcional são não aplicáveis. Sem bateria de campanha ou acesso a saves pessoais.

Resultado executado: checker `technical-pass_visual-pending`, onze arquivos originais disponíveis conferidos por hash, mestre aprovado/evidência estática conferidos; sintaxe Python, JSON e links passaram. Duas exportações com hashes idênticos de folha, descritor, manifesto, prancha e GIF. Quadro final de35px de altura ocupada, mantido3s no GIF sem extensão de loop; a última acomodação apresenta delta de envelope `[0,0,2,0]`px, indicador para inspeção, sem deslocamento acrescentado por código. Eixo aparente estimado da espada29,63–31,46px. Verificador `technical_pass`, zero divergências obrigatórias: escopo, arquivos protegidos, imagens fixadas, quatro propostas declaradas e declaração local do Pages preservados. Relatório versionado referente à produção `86917e9`; a revisão final após evidências também executa o verificador. Runtime, dados, assets anteriores e auxiliar compartilhado sem diff. Não executados testes funcionais, campanha ou consulta/publicação online do Pages. Avaliação visual continua pendente.

## Preservação

Runtime, mapas, dados, regras, parâmetros, recompensas, saves e imagens aprovadas intactos. Sem cadastro no piloto, merge em main/develop, Pages, tag ou release. Pages congelado em `mq02-test-42bd59e`; propostas e seleção mundial separadas. WARDROBE sem distribuição, nichos físicos pendentes. Claude pausado; testes manuais integrados e M02-BAL adiados.

Uma worktree retida durante avaliação, sem caches/dependências duplicados ou cópias por captura. Extratos originais somente lidos, fora do Git; saída original da ferramenta preservada em seu cache e mestre utilizado versionado nos caminhos próprios. Sem limpeza geral. Não foi iniciado cadáver de mapa, loot no corpo, integração ou outra criatura.
