# Spellsword — extração de consulta da família CHN

24/12/2026. Branch `feature/opcional-referencia-spellsword-extracao-chn`, base `000bb247e20ce8992fc95049620b5b569148ab13` (origin/develop).

**Resultado:** a família CHN está completa para consulta local, com **14 arquivos e 72 quadros** nos dois gêneros. Antes, só havia 14 quadros disponíveis, conforme o [inventário](https://github.com/tjsp-lalecrim/Arena/blob/d6e87ad60e44b480bf4a0c320e7930b69464f8b2/doc/referencias/INVENTARIO_EXTRACOES_ORIGINAIS.md) e o [catálogo](https://github.com/tjsp-lalecrim/Arena/blob/d6e87ad60e44b480bf4a0c320e7930b69464f8b2/doc/referencias/CATALOGO_HUMANOS_MAGE_SPELLSWORD.md).

Os pixels originais não estão no Git e não podem ser distribuídos. Esta extração **não autoriza produzir animações do Spellsword**. A v02 continua candidata, à espera de avaliação visual.

## Cobertura

| Arquivo | Gênero | Estado | Vista | Quadros | Tamanho | Cores na tabela |
| --- | --- | --- | --- | ---: | --- | ---: |
| `01CHNATT.CFA` | Masculino | Ataque | frente | 3 | 60×103 | 39 |
| `01CHNBOW.CFA` | Masculino | Arco | frente | 3 | 58×120 | 48 |
| `01CHNWLK.CFA` | Masculino | Caminhada | frente | 6 | 40×102 | 37 |
| `02CHNWLK.CFA` | Masculino | Caminhada | diagonal frontal | 6 | 55×101 | 39 |
| `03CHNWLK.CFA` | Masculino | Caminhada | perfil | 6 | 69×100 | 39 |
| `04CHNWLK.CFA` | Masculino | Caminhada | diagonal traseira | 6 | 56×102 | 29 |
| `05CHNWLK.CFA` | Masculino | Caminhada | costas | 6 | 38×104 | 32 |
| `11CHNATT.CFA` | Feminino | Ataque | frente | 3 | 56×106 | 62 |
| `11CHNBOW.CFA` | Feminino | Arco | frente | 3 | 51×128 | 53 |
| `11CHNWLK.CFA` | Feminino | Caminhada | frente | 6 | 44×105 | 49 |
| `12CHNWLK.CFA` | Feminino | Caminhada | diagonal frontal | 6 | 63×102 | 56 |
| `13CHNWLK.CFA` | Feminino | Caminhada | perfil | 6 | 69×102 | 50 |
| `14CHNWLK.CFA` | Feminino | Caminhada | diagonal traseira | 6 | 56×104 | 47 |
| `15CHNWLK.CFA` | Feminino | Caminhada | costas | 6 | 43×105 | 40 |

- **Total:** 60 quadros de caminhada, 6 de ataque e 6 de arco.
- **Quadros repetidos:** nenhum; os 72 são diferentes entre si.
- **Outros nomes com CHN:** cinco imagens de cozinha, `KITCHN01`, `03`, `06`, `07` e `08`. Não pertencem à família e não foram extraídas.

Posições, hashes, área ocupada e o hash de cada quadro estão no [manifesto](evidencias/spellsword-chn-extracao.json).

## Onde ficam os quadros

Os PNG ficam em `tmp/spellsword-chn/`, dentro da worktree em que a ferramenta for executada. A pasta é ignorada pelo Git. O nome traz o arquivo e o índice, a partir de zero: `03CHNWLK.CFA-4.png` é o quinto quadro da caminhada masculina de perfil.

A pasta se perde se a worktree for removida, mas pode ser refeita com um comando.

## Reprodução

A partir da raiz do repositório, com Python e Pillow:

```powershell
& "$env:USERPROFILE\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe" tools/extract-spellsword-chn.py
```

- **Instalação em outro local:** defina `ARENA_ORIGINAL` com a pasta `ARENA`.
- **Outra pasta de saída:** use `--out`. A ferramenta recusa a instalação original e, dentro do repositório, qualquer pasta fora de `tmp/`.
- **Diferença em relação ao manifesto:** a ferramenta para antes de gravar os quadros.
- **`--write`:** regrava somente o manifesto desta extração. Não é necessário para consultar os quadros. Todos os alvos de saída são conferidos antes dessa gravação.
- **Arquivos de saída ligados:** symlinks, hardlinks e alvos não regulares são recusados, antes de escrever qualquer quadro ou manifesto.

## Como foi feita

A [ferramenta](../tools/extract-spellsword-chn.py) usa o decodificador já existente em [check-mage-hammerfell39-sources.py](../tools/check-mage-hammerfell39-sources.py), sem alterá-lo e sem executar a parte que grava dados do Mage.

- **Paleta:** cada arquivo traz uma tabela própria de cores, que aponta para `PAL.COL`. O índice 0 fica transparente.
- **Aparência:** os quadros mantêm tamanho, cores e ordem do arquivo. Nada foi espelhado, redimensionado ou retocado.

## Verificação autoral

- A busca percorreu os 2.441 recursos do `GLOBAL.BSA`, sem partir da lista do catálogo. Não há CFA da família solto na instalação.
- Nenhum dado sobra depois do último quadro declarado em cada arquivo.
- Tamanhos, posições, quantidades e hashes dos arquivos coincidem com uma leitura separada dos cabeçalhos.
- Os oito quadros CHN que já existiam em arquivo próprio são idênticos, pixel a pixel, aos novos.
- Execuções repetidas, em pastas diferentes, geraram os mesmos 72 PNG.
- Os 72 quadros foram conferidos visualmente, sem falhas aparentes de decodificação.

## Limitações

- **Três vistas não existem nos arquivos.** Só há as cinco listadas, e as ausentes não foram criadas.
- **Ataque e arco só existem de frente.**
- **Não há arquivos próprios de espera, dano ou queda.**
- **O ataque vem sem arma.** A arma é uma camada separada, tratada na [pesquisa da arma](https://github.com/tjsp-lalecrim/Arena/blob/d6e87ad60e44b480bf4a0c320e7930b69464f8b2/doc/SPELLSWORD_ARMA_ORIGINAL.md) e fora desta extração. No arco, a arma já faz parte do quadro.
- **O tempo de cada quadro** não foi investigado aqui, e nada foi observado no jogo em execução.
- **CHN não é a única aparência do Spellsword.** A versão em couro, LTR, não foi extraída.

Nenhum teste de jogo foi executado. Os testes manuais continuam adiados.

## Revisão técnica da integração

Origem remota confirmada: `aab9461d070cd28479d3fd00e11686f44909373b`. Revisão em `feature/integracao-referencia-chn`, baseada em `origin/develop 916d083988eb3ef15e806640205122a6db781e4e`. O leitor compartilhado e o manifesto autoral permaneceram intactos; a importação não executa `main()` nem cria as saídas do Mage.

Foi reproduzida uma falha limitada à proteção de saída: um PNG pré-existente ligado por hardlink fazia `im.save()` escrever no alvo. A reprodução usou somente uma sentinela própria descartável em `tmp/`, nunca arquivos originais ou pessoais. O extrator agora verifica todos os alvos, inclusive o manifesto de `--write`, antes da primeira gravação; recusa links e arquivos não regulares.

Verificações automáticas focais em [revisao-extracao-chn.json](evidencias/revisao-extracao-chn.json): duas saídas locais reproduziram72 PNGs idênticos; hashes RGBA, dimensões e caixas ocupadas coincidem com o manifesto. Leitura independente do índice/cabeçalhos conferiu os14 recursos/72 quadros e hashes brutos, sem novo decodificador. Foram recusados caminhos em `img/`, `doc/`, na instalação e com escape `..`; hardlink, arquivo não regular e paleta alterada em cópia controlada falharam antes de produzir saída. Bytes, mtimes e listagem da instalação, assim como o manifesto registrado, permaneceram iguais. Os pixels estão somente em `tmp/` ignorado pelo Git, sem executáveis ou dumps no commit.

As verificações visuais e a comparação dos oito quadros antigos na seção autoral são resultados registrados por seu autor, não uma nova avaliação visual nesta integração. Não foram executados testes do jogo. Extração CHN completa não aprova Spellsword v02, não produz animações do projeto e não amplia o piloto; demais propostas, testes manuais e balanceamento continuam pendentes. Sem Pages, tag ou release.

O teste dinâmico com symlink não pôde ser executado por falta de privilégio no Windows; esse ramo foi revisado no código. O caso de hardlink e os demais bloqueios descritos foram executados em fixtures descartáveis.
