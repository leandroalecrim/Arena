# Humanos — extração de consulta das camadas SWORD, AXE, MACE e SHIELD

24/12/2026. Branch `feature/opcional-referencia-humanos-extracao-camadas`, base `38cca0036ad5faf2e942c8966e463a5d585fe6d2` (origin/develop).

**Resultado:** as quatro camadas estão completas para consulta local nos dois gêneros, com **8 arquivos e 36 quadros**. Os 18 quadros de `SHIELD` não tinham extração localizada até aqui.

Os pixels originais não estão no Git e não podem ser distribuídos. Esta extração **não autoriza gerar arte, compor personagens nem produzir animações**. A v02 do Spellsword e as demais propostas visuais continuam pendentes.

## Cobertura

| Arquivo | Gênero | Quadros | Tamanho | Origem X, Y | Cores na tabela |
| --- | --- | ---: | --- | --- | ---: |
| `01SWORD.CFA` | Masculino | 3 | 72×61 | 125, 38 | 35 |
| `11SWORD.CFA` | Feminino | 3 | 44×78 | 128, 0 | 34 |
| `01AXE.CFA` | Masculino | 3 | 89×58 | 111, 45 | 30 |
| `11AXE.CFA` | Feminino | 3 | 34×70 | 134, 4 | 23 |
| `01MACE.CFA` | Masculino | 3 | 86×57 | 117, 39 | 26 |
| `11MACE.CFA` | Feminino | 3 | 33×57 | 130, 17 | 15 |
| `01SHIELD.CFA` | Masculino | 9 | 33×46 | 155, 63 | 14 |
| `11SHIELD.CFA` | Feminino | 9 | 61×62 | 133, 51 | 42 |

- **Total:** 6 quadros de `SWORD`, 6 de `AXE`, 6 de `MACE` e 18 de `SHIELD`.
- **Vista:** o prefixo `01` ou `11` indica a direção 1, frontal.
- **Quadros repetidos:** nenhum; os 36 são diferentes entre si.
- **Arquivos esperados que faltam:** nenhum.

A origem X, Y é a registrada no cabeçalho do arquivo. Ela fica no manifesto e não é aplicada ao PNG.

Posições, hashes, área ocupada e o hash de cada quadro estão no [manifesto](evidencias/humanos-camadas-extracao.json).

### Fora do escopo

Estes nomes parecidos existem no `GLOBAL.BSA` e não foram extraídos:

- `PSWORD`, `PAXE`, `PMACE` e `PSHLD`, só com prefixo `01`: versões de placas.
- `BSWORD`, `BAXE` e `BMACE`, com prefixos `01` e `11`.
- `SWORD.CIF`, `AXE.CIF` e `MACE.CIF`, de outro formato.
- `MAGSWD`, que é um corpo do Mage, não uma camada.

## Existir não é aparecer em jogo

A extração comprova apenas que os recursos existem. O uso vem das pesquisas anteriores, feitas por leitura do código e sem observar o jogo:

- **`SWORD` é genérica.** Representa várias lâminas e não identifica uma arma específica. O mesmo vale para `AXE` e `MACE`, que também cobrem martelo e mangual. Veja a [pesquisa da arma](SPELLSWORD_ARMA_ORIGINAL.md).
- **`SHIELD` pode não ser desenhada.** No caminho examinado, o código a prepara, mas um salto pula o desenho. Veja a [pesquisa do escudo](HUMANOS_ESCUDO_ORIGINAL.md).
- **O índice é só a ordem no arquivo.** Os arquivos não dizem a função de cada quadro nem a sincronização com o corpo. Os nove quadros de `SHIELD` não devem ser lidos como uma sequência de ação.

## Extrações que já existiam

| Local | Quadros destas camadas | Situação |
| --- | --- | --- |
| `tmp/mage-amostra`, na worktree `opcional-hammerfell39-mage-pesquisa` | 18: `SWORD`, `AXE` e `MACE`, nos dois gêneros | Idênticos aos novos, pixel a pixel |
| `tmp/spellsword-amostra/ref`, no diretório principal | 3: `01SWORD` | Idênticos aos novos, pixel a pixel |
| `consulta-CHN.png`, na mesma pasta | `01AXE` 1 e `01MACE` 1, dentro de uma prancha | Constam no [inventário](referencias/INVENTARIO_EXTRACOES_ORIGINAIS.md); não comparados |
| `SHIELD` | Nenhum localizado | Coberto agora |

A busca olhou nomes de arquivo nas pastas `tmp` do projeto e das worktrees do Codex. Nada foi movido ou alterado. A ferramenta versionada do Mage não exporta estas camadas.

## Onde ficam os quadros

Os PNG ficam em `tmp/humanos-camadas/`, dentro da worktree em que a ferramenta for executada. A pasta é ignorada pelo Git. O nome traz o arquivo e o índice, a partir de zero: `11SHIELD.CFA-8.png` é o nono quadro do escudo feminino.

A pasta se perde se a worktree for removida, mas pode ser refeita com um comando.

## Reprodução

A partir da raiz do repositório:

```powershell
& "$env:USERPROFILE\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe" tools/extract-human-layers.py
```

- **Instalação em outro local:** defina `ARENA_ORIGINAL` com a pasta `ARENA`.
- **Outra pasta de saída:** use `--out`. A ferramenta recusa a instalação original e, dentro do repositório, qualquer pasta fora de `tmp/`. Também recusa gravar sobre links e sobre destinos que não sejam arquivos comuns.
- **Manifesto ausente ou diferente:** a ferramenta para antes de gravar os quadros.
- **`--write`:** regrava somente o manifesto desta extração. Não é necessário para consultar os quadros.

### Dependências

- Python com Pillow.
- [extract-spellsword-chn.py](../tools/extract-spellsword-chn.py): leitura do índice e proteção dos destinos.
- [check-mage-hammerfell39-sources.py](../tools/check-mage-hammerfell39-sources.py): decodificador.

A [ferramenta](../tools/extract-human-layers.py) importa as duas sem alterá-las. Mudanças futuras nelas podem afetá-la. Ela não depende da extração LTR. Na base autoral `38cca00`, LTR ainda não estava no develop; a revisão atual parte de `4fcf0de`, que já contém essa integração. Isso não acrescenta uma dependência entre os extratores.

## Verificação autoral

- A busca percorreu os 2.441 recursos do `GLOBAL.BSA`. Não há versões soltas destes arquivos na instalação.
- Nenhum dado sobra depois do último quadro declarado em cada arquivo.
- Tamanhos, origens, quantidades e hashes coincidem com o catálogo. Os hashes também coincidem com as pesquisas de arma e escudo.
- Execuções repetidas, em pastas diferentes, geraram os mesmos 36 PNG.
- Saída na instalação, saída fora de `tmp/`, destino ligado a outro arquivo, pasta no lugar de um PNG e manifesto ausente ou alterado foram testados. Em todos os casos a ferramenta parou sem gravar quadros.
- Os 36 quadros foram conferidos visualmente, sem falhas aparentes de decodificação.

## Limitações

- **Só há vista frontal.** Nenhuma outra direção foi criada.
- **As camadas têm falhas e recortes no desenho.** Cabos e lâminas aparecem interrompidos, e alguns escudos têm vãos. `11MACE` tem um ponto isolado nos quadros 1 e 2. Tudo foi mantido como está no arquivo.
- **O alinhamento com os corpos não foi testado.** As origens estão registradas, mas nenhuma camada foi combinada.
- **O tempo de cada quadro** não foi investigado aqui.

Nenhum teste de jogo foi executado. Os testes manuais continuam adiados.

## Revisão técnica da integração

Origem remota confirmada `f5bb37f82e59c59e9fd42a362bf301d5f9b54a98`. Revisão em `feature/integracao-referencia-camadas-humanas`, baseada em `origin/develop 4fcf0dec06753fae63f8660c20a0a3ea9f49a8e2`. Ferramenta e manifesto incorporados sem alterações; os dois leitores compartilhados também ficaram intactos. Não houve decodificador duplicado, composição ou mudança no jogo.

[Verificações focais](evidencias/revisao-extracao-camadas-humanas.json): duas saídas reproduziram36 PNGs idênticos; hashes RGBA, dimensões, caixas ocupadas e origens conferem. Índice/cabeçalhos e hashes brutos foram comparados sem segundo decodificador. Os8 recursos correspondem exatamente a SWORD/AXE/MACE/SHIELD, prefixos01/11; outros recursos não foram extraídos.

Foram recusados destinos na instalação, em diretórios rastreáveis `img/`/`doc/`, por escape `..`, por hardlinks no primeiro/último quadro e por alvo não regular, antes de qualquer escrita de quadros ou manifesto. Manifestos ausente/alterado foram testados em fixtures próprias em `tmp/`, sem editar o versionado. Bytes, mtimes e listagem das fontes e o manifesto autoral permaneceram iguais. Nenhum fluxo de saída CHN/LTR/Mage foi executado. O teste dinâmico de symlink ficou impedido pelo privilégio do Windows; o guard compartilhado foi revisado e os hardlinks foram testados.

A comparação com extrações antigas e a revisão visual relatadas na seção autoral são resultados daquele autor, sem nova aprovação visual nesta integração. Os hashes atuais preservam todos os pixels, inclusive recortes/vãos/pontos isolados; não foram reparados, reposicionados ou combinados. As origens do cabeçalho não foram aplicadas como alinhamento em um personagem.

Catálogo, inventário e consolidação registram a referência reproduzível, mantendo a distinção entre recurso, equipamento, seleção e desenho efetivo. Não foram determinados função/sincronização de quadros ou uso visível no original. Spellsword v02 e demais propostas continuam separados; testes manuais e balanceamento seguem pendentes. Sem testes do jogo, nova arte, ampliação do piloto, Pages, tag ou release.
