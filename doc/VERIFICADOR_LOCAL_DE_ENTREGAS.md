# Verificador local de entregas — v1

Ferramenta técnica, local e somente leitura: [CLI](../tools/verify-delivery.cjs), [contrato piloto](../tools/delivery-contracts/stonekeep-skel03-v1.json) e [testes focais](../tools/test-delivery-verifier.cjs). Não usa modelos de IA, daemon, agendamento, auto-merge ou publicação. A ferramenta deve vir de uma revisão confiável; os arquivos da entrega avaliada são dados, nunca módulos executados.

## Uso

Na raiz de um checkout do Arena, com Node.js disponível:

```powershell
node tools/verify-delivery.cjs --root . --base d543449085c291de6ef8005e7c9e4397e0b72050 --delivery d178aefcfc7bd5e11ba3734463c4c6454af94ee2 --contract tools/delivery-contracts/stonekeep-skel03-v1.json
```

O padrão escreve resumo humano e JSON em stdout. `--format json` permite consumo por ferramentas; `--format text` retorna somente o resumo. `--max-details 12` limita a lista de caminhos exibida (1–100); contagem, omissões e hash da lista completa permitem rastreá-la sem despejar mapas. Base e entrega são resolvidas para commits, sem trocar o checkout. As referências devem existir localmente: o verificador não faz fetch.

| Código | Resultado |
| --- | --- |
| 0 | `technical_pass`: requisitos estáticos declarados satisfeitos |
| 1 | `failed`: divergência comprovada em requisito |
| 2 | `invalid_input`: argumentos, contrato, raiz ou referência de entrada inválidos |
| 3 | `inconclusive`: evidência necessária indisponível ou requisito não executado |

Cada checagem mantém seu estado, incluindo `not_declared` e `not_executed`. Uma verificação requerida não executada torna o resultado inconclusivo. Testes manuais aparecem separadamente como `pending`/`deferred`; a CLI não aceita registrar aprovação manual. Resultado técnico não encerra marco nem substitui avaliação visual, de gameplay ou balanceamento.

## Contrato declarativo

Schema `1`, sem comandos, scripts ou imports. Chaves desconhecidas são recusadas. O JSON piloto é o exemplo completo. Campos:

| Campo | Alcance |
| --- | --- |
| `id`, `schemaVersion`, `allowedChanges` | Identificação e caminhos autorizados; obrigatórios |
| `protectedFiles` | Igualdade binária base/entrega; arquivo protegido ausente também falha |
| `protectedFields` | Caminho e JSON Pointer RFC6901; valor ausente não equivale a igualdade |
| `assets` | SHA-256 obrigatório, dimensões PNG opcionais e igualdade com `approvedFrom` |
| `counts` | Tamanho de array no pointer, com filtro escalar opcional `where` |
| `stonekeep` | Vínculos cadastro/runtime/eventos, coordenadas, física e preservação |
| `integration` | Referências locais de main/develop, commit resolvido, ancestralidade e exigência de inclusão |
| `proposals` | Ausência da ancestralidade e igualdade base/entrega nos `contentPaths` declarados |
| `pages` | Identificação congelada, hash e declaração local; consulta online opcional |
| `manualTests` | Pendências identificadas, sem inferência de aprovação |

Caminhos usam `/`, relativos ao repositório. São aceitos nomes exatos e prefixo terminal `/**`, sem glob genérico, caminhos absolutos, `..`, `.git`, diretórios reconhecidos de saves/perfis ou extensões de saves/bancos. O contrato local deve ser JSON, ter até 2 MiB e ficar fora de diretórios reconhecidos de saves/perfis. Não aponte contratos para dados pessoais. A CLI não procura nem abre armazenamento do navegador.

A v1 de Stonekeep é deliberadamente restrita a adereços planos transitáveis 2×1, âncora oeste, um evento sem comandos e sem colliders adicionais. A projeção é `Map015=(3+3*(89−MIF.X),3+3*MIF.Y)`. Confere IDs únicos, vínculo de origem, evento apenso, condição de página, prioridade, `through`, frame, offset e imagem. Pode exigir igualdade de tiles/metadados, prefixo de eventos e cadastro anterior. A consulta opcional de piso usa regiões e flags com a ordem nativa das camadas, sem simular movimento, obstáculos dinâmicos ou desenho.

Não há tentativa de suportar genericamente todas as famílias multicélula: sólidos, ancoragem central e novas dungeons exigem contratos e verificações próprios. Hash e cabeçalho PNG conferem identidade/dimensões, não decodificam a imagem nem avaliam aparência.

Isolamento não é provado universalmente pela ancestralidade. Sem `contentPaths`, a checagem da proposta fica inconclusiva. Com eles, compara também conteúdo protegido, inclusive ausência nas duas referências. Isso não detecta cópias renomeadas/modificadas em caminhos não declarados. O relatório explicita esse limite. Aprovação depende de um contrato revisado, e não de uma lista permissiva gerada automaticamente a partir do diff.

## Somente leitura e saída explícita

As consultas Git são restritas a `rev-parse`, `ls-tree`, `cat-file`, `diff-tree`, `merge-base` e inventário de worktrees. São desabilitados locks opcionais, lazy fetch, replace objects, fsmonitor, untracked cache, textconv e diff externo. Não há shell, checkout, atualização de refs/índice/configuração, servidor, reconstrução ou carregamento de código da entrega. O cache é somente em memória (blob até 32 MiB; leitura acumulada até 192 MiB). Exceder limites não aprova a entrega.

Exceção opt-in: `--output D:\relatorios-fora-das-fontes\novo.json` pode criar um relatório JSON. O diretório pai deve existir, ficar fora de fontes Git/worktrees/controle e não conter links/junctions ou caminhos reconhecidos de armazenamento pessoal. Não cria diretórios e usa criação exclusiva: nunca sobrescreve arquivos. Essa opção não permite gravar evidências dentro do repositório.

O resultado é determinístico com os mesmos bytes da ferramenta/contrato, commits, referências locais resolvidas e resposta online, se solicitada. Não inclui timestamp. Inclui hashes SHA-256 do contrato e da própria CLI (normalizada em LF). Referências móveis podem mudar o resultado; preserve o relatório para documentar o estado observado. O verificador não atualiza referências remotas nem atesta sua atualidade.

## Pages

Sem opção online, confere somente a declaração local e marca a publicação como não consultada (`publicationVerified:false`, `pages.online:not_executed`). O contrato piloto conserva `mq02-test-42bd59e`, fonte `42bd59eeae94b13a634d9976557a75d0b357252f`.

`--online-pages` permite exclusivamente GET de `https://leandroalecrim.github.io/Arena/package-manifest.json`, sem autenticação, redirecionamentos ou deploy. Confere `testVersion`, `sourceCommit` e SHA-256 dos bytes recebidos. Timeout, rede, HTTP indisponível ou JSON inválido são inconclusivos; manifesto válido divergente falha. Se `onlineRequired:true`, não consultar também é inconclusivo. Nesta entrega, a rede foi testada com respostas controladas em memória; não foi feita consulta pública, atualização do Pages ou acesso a saves.

## Reuso e limites da evidência

Antes de implementar, foram inspecionados os validadores existentes. Foram reaproveitados critérios, sem encadear runners que escrevem:

- `check-stonekeep-skel03-source.py`: projeção e vínculo de origem; não executado pelo verificador.
- `m02-dungeon-objects.cjs`: contratos de IDs, evento visual plano, frame e offset; o gerador não é executado/importado.
- `validate-data.cjs` e `validate-integration-r02.cjs`: ID/índice, igualdade de campos e preservação do prefixo de eventos.
- `check-web-package.cjs`: identidade por hash/cabeçalho PNG, sem acionar empacotamento.
- `Game_Map.checkPassage`: ordem estática das flags, sem executar o runtime.

Auxiliares puros de narrativa/recuperação foram examinados, mas não atendem este contrato; nenhum módulo avaliado é carregado para aproveitar seus helpers. Runners de navegador, fontes originais, reconstrução, captura, hidratação e saves ficaram fora da CLI. As evidências históricas de SKEL03 permanecem referências; sua presença não significa reexecução nem aprovação manual nesta entrega.

O piloto congela base `d543449` e entrega `d178aef`. Exige nove SKEL03, preservação do mapa/cadastro anterior, asset aprovado, contagens da campanha e propostas separadas. [JSON de exemplo](evidencias/verificador-entregas-v1/exemplo-skel03.json), [resumo](evidencias/verificador-entregas-v1/exemplo-skel03.txt) e [resultado focal](evidencias/verificador-entregas-v1/testes.json) registram os commits efetivamente observados. Main/develop no exemplo são os observados durante o teste, anteriores à integração da própria ferramenta; não são identificação de versão servida no Pages.

## Testes e retenção

```powershell
node tools/test-delivery-verifier.cjs
```

Esse comando é o harness de autoria e **escreve fixtures/evidências**; não é a CLI somente leitura. Prepara um único repositório Git mínimo em `Arena/tmp/delivery-verifier-v1-*`, fora da worktree de implementação, e usa overlays em memória para divergências. Não copia o Arena nem cria uma worktree por teste. Testa contratos inválidos, escopo, asset, IDs/vínculos, tiles/eventos protegidos, isolamento, códigos de saída, destino de relatório e respostas de rede controladas. O PNG sintético é apenas cabeçalho controlado, sem alegação de imagem decodificada.

Snapshots de conteúdo/mtime antes e depois demonstram preservação das fontes e metadados Git da fixture. O piloto real é executado duas vezes, com resultado idêntico e comparação de índice/configuração/refs/logs/metadados de worktrees. Os exemplos versionados são capturas de stdout feitas pelo harness de autoria, não escrita pela opção `--output` dentro das fontes. Nenhum teste do jogo ou acesso a saves pessoais é necessário para esta ferramenta.

A fixture mínima e os relatórios externos `D:\RPG Maker MV\delivery-verifier-reports\v1-*` ficam identificados no resultado focal para reprodução/inspeção; não são ambiente de campanha ou caches originais. Retenção: preservar durante revisão da v1; retirada posterior exige conferir seus consumidores. Nenhuma limpeza geral ou automática é instalada. A worktree integrada da ferramenta pode ser retirada após auditoria de conteúdo único, referências, ignorados e consumidores, mantendo branch, commits e evidências.

Esta entrega não altera runtime, assets, regras ou saves. WARDROBE permanece sem distribuição, nichos pendentes e transparência aprovada; propostas visuais e seleção do mapa mundial continuam separadas. Testes integrados e M02-BAL continuam pendentes. Pages, tags/releases e fechamento de Stonekeep/M02 permanecem fora do escopo.

## Skill de revisão do projeto

O fluxo de revisão assistida está em [.agents/skills/arena-revisar-entrega/SKILL.md](../.agents/skills/arena-revisar-entrega/SKILL.md). Ele referencia este procedimento, sem substituir contratos ou autorizar integração. [Descoberta, validação e demonstração](SKILL_REVISAO_ENTREGAS.md).
