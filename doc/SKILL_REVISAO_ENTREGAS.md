# Skill de revisão de entregas do Arena

## Descoberta e uso

Uma única skill de projeto: [.agents/skills/arena-revisar-entrega/SKILL.md](../.agents/skills/arena-revisar-entrega/SKILL.md). Não contém scripts próprios, catálogo de aprovações ou contrato permissivo. Sua descrição direciona revisões delimitadas; implementar ou publicar exige pedido próprio.

Inicie o Codex na raiz de um checkout que contenha esse caminho (ou em um subdiretório). Invoque `$arena-revisar-entrega`, por exemplo: “Use $arena-revisar-entrega para revisar base <SHA> e entrega <SHA>, com o contrato <caminho>, sem integração”. O seletor de skills também pode apresentá-la; a seleção implícita padrão permanece disponível. Diretórios de trabalho fora do repositório não herdam a skill apenas por ela existir em outro checkout.

O [procedimento oficial do Codex](https://developers.openai.com/codex/skills) documenta a descoberta em `.agents/skills` entre o diretório atual e a raiz Git. Após obter os arquivos versionados, abra a sessão nesse checkout; se não aparecer no seletor, reinicie o Codex. Não foi alterada configuração global nem feita instalação de usuário. A descoberta na sessão já aberta não foi comprovada automaticamente. Não há promessa de compatibilidade ou instalação para Claude/Antigravity.

## Fontes e confiança

Base desta entrega: develop `248ea2456481407ea26d3e212f1e621b53d754bf`; main observado `904e168a97e708ae952e64f95730d9ea8bb3305e`. São evidência desta tarefa, não parâmetros permanentes da skill. Referências remotas foram atualizadas na preparação autorizada; a skill não faz fetch por conta própria.

Não havia AGENTS.md versionado na base nem nos diretórios ancestrais consultados. A skill orienta consultá-lo quando existir. Foram usados a entrada operacional, processo/retenção, política de arquivos e o [procedimento canônico do verificador](VERIFICADOR_LOCAL_DE_ENTREGAS.md). Documentos de domínio são carregados conforme os caminhos envolvidos, sem leitura obrigatória de todos os inventários/backlogs.

A CLI e GitReader de `tools/verify-delivery.cjs` vieram da base confiável, sem alterações. `tools/test-delivery-verifier.cjs` foi somente inspecionado, assim como seus [40 casos históricos](evidencias/verificador-entregas-v1/testes.json): ele escreve fixtures e evidências e não foi executado nesta demonstração. Nenhum helper novo foi necessário. O [contrato prévio desta criação](../tools/delivery-contracts/arena-skill-revisao-entregas.json) foi registrado antes da skill, em `05fde9f`.

## Validações realizadas

- `quick_validate.py .agents/skills/arena-revisar-entrega`: chamado com o Python do ambiente; não iniciou a validação por `ModuleNotFoundError: yaml` (PyYAML indisponível). Não instalado pacote global nem substituído o validador por um falso equivalente.
- Conferência independente do frontmatter simples, nome, descrição, scaffold, links Markdown locais e existência da CLI/contratos: [resultado](evidencias/skill-revisao-entregas/estrutura.json). Limite: não é validação de todo o YAML nem prova de descoberta/acionamento pelo host.
- CLI confiável executada sobre entrega documental pequena concluída: base `717ce608072856463d3597fa5494da1f4b7908fa`, entrega `f9f7d1afac5c6283e18de1f4fff5ca660d1bf46a`, contrato existente `tools/delivery-contracts/reconciliacao-m02-07b.json`. [Resultados reais](evidencias/skill-revisao-entregas/demonstracao.json).

Comando reaproveitável, na raiz confiável:

```powershell
node tools/verify-delivery.cjs --root . --base 717ce608072856463d3597fa5494da1f4b7908fa --delivery f9f7d1afac5c6283e18de1f4fff5ca660d1bf46a --contract tools/delivery-contracts/reconciliacao-m02-07b.json --format json
```

| Cenário | Evidência e resultado | Limite |
| --- | --- | --- |
| Entrega documental correta | Contrato existente: `technical_pass` | Somente requisitos estáticos declarados; resposta de desenvolvimento não acessível nesta tarefa |
| Falha de contrato | Cópia do mesmo contrato em memória, allowlist vazia: `failed`, falha de scope | Controle negativo deliberadamente mais restritivo, não defeito alegado na entrega histórica |
| Evidência ausente | Cópia em memória exige referência de integração deliberadamente inexistente: `inconclusive` | Lacuna controlada, não afirmação de integração perdida |
| Proposta ainda sem aprovação | NFOUNT1D `472cb7d3faec684f8a961ee32b11ef084c63b3be`, base `248ea2456481407ea26d3e212f1e621b53d754bf`: `technical_pass` | [Revisão](evidencias/skill-revisao-entregas/proposta-pendente.json): proposta publicada para avaliação, sem aceite humano disponível; não converter integridade em aprovação |

Os dois controles negativos reutilizam o contrato existente com objetos em memória; não alteram contratos ou fontes históricos. A proposta NFOUNT1D é lida por blobs; seu helper de comparação não é executado, nem são lidos novamente arquivos originais. O verificador usa dados da entrega, nunca seu código. Checagens de distribuição são não aplicáveis à skill: sem eventos, contagens de inimigos ou vínculos de sprites novos. Nenhum navegador, reconstrução, save, runner de campanha ou consulta pública do Pages foi executado. A declaração local preservada não certifica o manifesto hospedado.

## Avaliação do fluxo e limites

O fluxo evitou repetir instruções de confiança/base/escopo/testes/relato nos quatro cenários. Reutilizou contratos, GitReader e CLI em vez de criar outro mecanismo. A resposta de desenvolvimento, qualidade das aprovações, escolha de testes, interpretação semântica e aceitação visual permanecem decisões humanas ou revisão do agente; não há teste comportamental independente nem descoberta automática comprovada. A skill não impõe carga de todos os documentos nem oculta critérios não executados.

Saídas desta tarefa são textos/JSON versionados na única worktree sparse. Sem caches novos, cópias completas, servidor, diretório de testes por caso ou limpeza geral. A retenção segue a diretiva vigente após integração, com conferência de conteúdo único e consumidores; referências de propostas permanecem preservadas.

Somente skill, contrato e documentação/evidências desta tarefa seguem para integração. Jogo, assets, mapas, runtime, propostas, WARDROBE e seleção mundial permanecem inalterados. Pages permanece congelado em mq02-test-42bd59e; sem deploy, tag ou release. Testes manuais integrados e M02-BAL seguem adiados, sem aprovação presumida.

Verificação da entrega da skill: base `248ea245`, candidata `cf01f20`, [relatório](evidencias/skill-revisao-entregas/verificador.json): `technical_pass`, sete checagens passaram, zero divergências requeridas. Critérios de assets/contagens/distribuição não declarados porque não se aplicam; Pages público não consultado. O relatório identifica os commits exatos avaliados, sem autodeclarar aprovação do commit posterior que o registra.
