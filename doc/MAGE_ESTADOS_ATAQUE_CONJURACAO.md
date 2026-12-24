# Mage — estados de ataque e conjuração

**Consolidação documental vigente:** [sete pesquisas, catálogo e inventário](referencias/CONSOLIDACAO_PESQUISAS_MAGE.md) atualizam as dúvidas históricas sobre arma/escudo, repertório, recuperação, defesas, dano mágico e save. Resultados estáticos registrados pelo autor, sem observação de gameplay no original; não são regras do piloto. Mage tecnicamente integrado em `main f33588f`/`develop 000bb24`, somente debug/RAM; teste manual e balanceamento pendentes. Corpos/loot e reset permanecem no backlog futuro.

22/12/2026. Branch `feature/opcional-hammerfell39-mage-estados`, base `5664fde03cf5bf9334fd175becf820e4d3b22363` (origin/develop). Complementa a [pesquisa do Mage](MAGE_HAMMERFELL39_PESQUISA.md), consultada originalmente em `5d7a847` e consolidada com este documento na integração. O histórico autoral permanece nesse commit. Entrega somente documental.

Nesta revisão foram conferidas consistência e proveniência dos registros do autor; não se repetiu a leitura do executável nem se observou gameplay. Os endereços referem-se ao ACD.EXE descompactado de hash `8999c88aef7a55c7d45b0da7383457b2d81e1824509036a8f9032be80ae981ca`, conforme o anexo. O [backlog único de adaptações](HUMANOS_DANO_DERROTA_ORIGINAL.md#backlog-futuro-das-adaptações--sem-marco-atribuído) reúne as decisões confirmadas sem convertê-las em comportamento ativo.

**Conclusão:** `MAGSPL` existe nos arquivos e seu nome está no executável, mas **não foi encontrado uso** dele. Pela leitura do código, o Mage que conjura fica parado no quadro 0 da caminhada, e a magia aparece como projétil ou efeito separado. No golpe, a arma equipada escolhe a animação: adaga usa `MAGSWD`, cajado usa `MAGSTF`. `MAGATT` é o caso sem arma.

A regra das armas tem certeza alta. A ausência de uso de `MAGSPL` é uma conclusão estática forte, não uma prova: o jogo não foi observado.

## Resumo

| Arquivo | Quando é usado | Grau |
| --- | --- | --- |
| `MAGSWD` | Golpe com adaga equipada | Interpretação estática sólida |
| `MAGSTF` | Golpe com cajado equipado | Interpretação estática sólida |
| `MAGATT` | Golpe sem arma equipada; não esperado no Mage recém-criado, que sempre recebe arma | Interpretação estática sólida |
| `MAGSPL` | Nenhum uso encontrado | Ausência de referência direta; não observado |

## Evidências dos arquivos originais

Bytes, endereços e hashes em [mage-estados-ataque.json](evidencias/mage-estados-ataque.json).

- O GLOBAL.BSA tem os quatro arquivos nos dois gêneros, só na direção 1 (frente), com três quadros cada. A caminhada tem seis.
- `MAGSPL` é o único arquivo de conjuração entre as famílias humanas. As outras não têm `SPL`.
- Os nomes `magswd`, `magstf`, `magspl` e `mnkkic` estão em sequência no executável, a partir de `0x423DD`.
- O Mage pode usar duas armas: adaga e cajado (`0x363A9`).

Esses dados provam que os arquivos e nomes existem. **Não provam** quando cada um é usado.

## Interpretação estática do código

### A arma equipada escolhe o arquivo

1. Na criação, todo humano passa pelo sorteio de arma, e a arma sorteada é equipada (`0x2532E`, `0x2534A`).
2. `0x18C5A` converte a arma equipada em um tipo: cajado dá 0, adaga dá 1, sem arma dá 7 ou mais.
3. `0x26E1F`, para a família `mag`, usa o nome 0 da lista (`magswd`) no tipo 1 e o nome 1 (`magstf`) no tipo 0. Qualquer outro tipo volta ao nome genérico, que vira `magatt`.
4. O nome 2 (`magspl`) não é alcançado: essa rotina só produz os índices 0 e 1.
5. O carregador recebe a caminhada e **um** arquivo de ataque (`0x26CCA`, `0x1AF9`). A escolha acontece antes do combate. Não foi encontrada troca posterior.

O deslocamento de `magspl` (DS:69F7) não aparece em nenhum ponto do código. O de `magstf` também não, porque ele é alcançado pela contagem a partir de `magswd`. Por isso a ausência de referência só tem peso junto com os itens 4 e 5.

### A ação escolhida define os quadros

Os quadros 0 a 5 são a caminhada; 6 a 8 são o arquivo de ataque carregado.

| Ação | O que o código faz | Resultado visual |
| --- | --- | --- |
| Golpe | Perto do jogador, quando `rand & 7 = 0`, parte do quadro 5 (`0x1E7D`), avança por 6, 7 e 8 e aplica o golpe ao passar do último (`0x22C5`) | `MAGSWD`, `MAGSTF` ou `MAGATT` |
| Conjuração | Longe do alcance do golpe, com linha de visada e pontos de magia, ativa um sinal e lança quando `rand % 22 = 0` (`0x1ED4`) | Quadro 0 da caminhada, sem deslocamento |
| Efeito da magia | Cria um projétil, ou um brilho separado se a magia for pessoal (`0x29E35`) | Objeto à parte do inimigo |

- O sinal de conjuração leva o quadro a 0 em `0x22C5`. Nem ele nem o lançamento usam os quadros 6 a 8.
- O golpe não verifica classe nem magia: perto do jogador, o Mage ataca com a arma.
- Fora da vista frontal, qualquer quadro de ataque volta a 0 (`0x1995`).

O Spellsword serve de contraprova. Seu byte de classe tem o mesmo sinal de conjurador (`0x3E451`), ele passa pela mesma rotina e sua família não tem arquivo `SPL`. O código, portanto, já funciona sem um estado próprio de conjuração.

## Comportamento de outra implementação

No OpenTESArena, commit `db340fcd27dd`:

- o ataque humano usa sempre o modelo genérico (`tryAddDynamicEntityHumanAttackAnimState`), o que dá `MAGATT` ao Mage **com qualquer arma**;
- não há estado de conjuração para humanos nesse trecho.

A primeira escolha diverge da leitura do executável. Ela não deve ser usada como prova do original.

## Limitações e dúvidas

1. Nada foi observado no DOS. Uma sessão com um Mage conjurando de frente resolveria a dúvida principal.
2. A busca cobre referências diretas ao nome. Um endereço calculado em outro ponto não pode ser excluído por completo.
3. Não se sabe por que `MAGSPL` existe. Conteúdo não utilizado ou recurso abandonado são hipóteses, sem fonte.
4. Foi seguido o encontro aleatório, o caminho do piloto. Perda de arma durante o combate não foi investigada.
5. As condições `rand` descrevem o código. Não são frequências medidas.

Escolha de magias, balanceamento e inteligência de combate ficaram fora do escopo.

## Decisão de adaptação do responsável

Escolha do projeto, separada das evidências acima. Não descreve o comportamento original.

Em 22/12/2026, à pergunta "O Mage conjura parado ou ganha um gesto próprio?", Leandro respondeu: **"ganha um gesto próprio"**.

- **Diferença do original:** pela leitura do código, o Mage conjura parado. O gesto é adaptação deliberada.
- **Ainda em aberto:** a pose, o número de quadros e se `MAGSPL` servirá de referência visual.
- **Alcance:** a pergunta tratava do Mage. A resposta não se estende a outros conjuradores, inclusive o Spellsword.
- **Situação:** direção registrada, sem autorização para gerar imagens, alterar fichas e prompts ou implementar.

A confirmação do responsável nesta integração valida a autoria dessa decisão dada diretamente ao Claude. A pose, os quadros e a implementação continuam futuros em HUM-F01, sem extensão automática ao Spellsword ou aprovação visual presumida.

## Verificação

O ACD.EXE descompactado usado está em `tmp/warrior/exe-unpacked.bin` do repositório principal. Para reconferir os trechos, a partir da raiz desta branch:

```powershell
node -e "const f=require('fs'),x=f.readFileSync(process.argv[1]),r=JSON.parse(f.readFileSync('doc/evidencias/mage-estados-ataque.json'));const bad=r.executable.filter(e=>x.subarray(Number(e.at),Number(e.at)+e.hex.length/2).toString('hex')!==e.hex);console.log(r.executable.length+' trechos, '+bad.length+' divergentes')" "D:\RPG Maker MV\Projects\Arena\tmp\warrior\exe-unpacked.bin"
```

A instalação original foi apenas lida. Nenhuma imagem foi gerada e nenhum teste do jogo foi executado. Os testes manuais continuam adiados; isto não é aprovação visual ou funcional.
