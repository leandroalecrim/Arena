# Spellsword — extração de consulta da família LTR

24/12/2026. Branch `feature/opcional-referencia-spellsword-extracao-ltr`, base `38cca0036ad5faf2e942c8966e463a5d585fe6d2` (origin/develop).

**Resultado:** a família LTR (couro) está completa para consulta local, com **14 arquivos e 72 quadros** nos dois gêneros.

Os pixels originais não estão no Git e não podem ser distribuídos. Ter estas referências **não autoriza criar a variante em couro nem animações do Spellsword**. A v02 continua candidata, à espera de avaliação visual.

## Cobertura

| Arquivo | Gênero | Estado | Vista | Quadros | Tamanho | Cores na tabela |
| --- | --- | --- | --- | ---: | --- | ---: |
| `01LTRATT.CFA` | Masculino | Ataque | frente | 3 | 60×103 | 47 |
| `01LTRBOW.CFA` | Masculino | Arco | frente | 3 | 58×120 | 55 |
| `01LTRWLK.CFA` | Masculino | Caminhada | frente | 6 | 40×104 | 50 |
| `02LTRWLK.CFA` | Masculino | Caminhada | diagonal frontal | 6 | 56×102 | 50 |
| `03LTRWLK.CFA` | Masculino | Caminhada | perfil | 6 | 69×101 | 41 |
| `04LTRWLK.CFA` | Masculino | Caminhada | diagonal traseira | 6 | 59×104 | 40 |
| `05LTRWLK.CFA` | Masculino | Caminhada | costas | 6 | 38×105 | 39 |
| `11LTRATT.CFA` | Feminino | Ataque | frente | 3 | 57×105 | 27 |
| `11LTRBOW.CFA` | Feminino | Arco | frente | 3 | 51×127 | 46 |
| `11LTRWLK.CFA` | Feminino | Caminhada | frente | 6 | 42×105 | 28 |
| `12LTRWLK.CFA` | Feminino | Caminhada | diagonal frontal | 6 | 63×102 | 27 |
| `13LTRWLK.CFA` | Feminino | Caminhada | perfil | 6 | 69×102 | 27 |
| `14LTRWLK.CFA` | Feminino | Caminhada | diagonal traseira | 6 | 56×104 | 25 |
| `15LTRWLK.CFA` | Feminino | Caminhada | costas | 6 | 43×105 | 25 |

- **Total:** 60 quadros de caminhada, 6 de ataque e 6 de arco.
- **Quadros repetidos:** nenhum; os 72 são diferentes entre si.
- **Outros nomes com LTR no arquivo original:** nenhum.

Posições, hashes, área ocupada e o hash de cada quadro estão no [manifesto](evidencias/spellsword-ltr-extracao.json).

## Onde ficam os quadros

Os PNG ficam em `tmp/spellsword-ltr/`, dentro da worktree em que a ferramenta for executada. A pasta é ignorada pelo Git. O nome traz o arquivo e o índice, a partir de zero: `03LTRWLK.CFA-4.png` é o quinto quadro da caminhada masculina de perfil.

A pasta se perde se a worktree for removida, mas pode ser refeita com um comando.

## Reprodução

A partir da raiz do repositório, com Python e Pillow:

```powershell
& "$env:USERPROFILE\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe" tools/extract-spellsword-ltr.py
```

- **Instalação em outro local:** defina `ARENA_ORIGINAL` com a pasta `ARENA`.
- **Outra pasta de saída:** use `--out`. A ferramenta recusa a instalação original e, dentro do repositório, qualquer pasta fora de `tmp/`. Também recusa gravar sobre links.
- **Manifesto ausente ou diferente:** a ferramenta para antes de gravar os quadros.
- **`--write`:** regrava somente o manifesto desta extração. Não é necessário para consultar os quadros.

## Como foi feita

A [ferramenta](../tools/extract-spellsword-ltr.py) reaproveita a leitura do índice e as proteções da [extração CHN](../tools/extract-spellsword-chn.py) e o decodificador de [check-mage-hammerfell39-sources.py](../tools/check-mage-hammerfell39-sources.py). Nenhum dos dois foi alterado. Mudanças futuras neles podem afetar esta ferramenta.

- **Paleta:** cada arquivo traz uma tabela própria de cores, que aponta para `PAL.COL`. O índice 0 fica transparente.
- **Aparência:** os quadros mantêm tamanho, cores e ordem do arquivo. Nada foi espelhado, redimensionado ou retocado.

## Verificação autoral

- A busca percorreu os 2.441 recursos do `GLOBAL.BSA`, sem partir de uma lista pronta. Não há CFA da família solto na instalação.
- Nenhum dado sobra depois do último quadro declarado em cada arquivo.
- Tamanhos, posições, quantidades e hashes dos arquivos coincidem com uma leitura separada dos cabeçalhos.
- O quadro `01LTRWLK.CFA-0` coincide com o que já aparecia, ampliado, em uma prancha de consulta anterior.
- Execuções repetidas, em pastas diferentes, geraram os mesmos 72 PNG.
- Saída na instalação, saída fora de `tmp/`, destino ligado a outro arquivo e manifesto ausente ou alterado foram testados. Em todos os casos a ferramenta parou sem gravar quadros.
- Os 72 quadros foram conferidos visualmente, sem falhas aparentes de decodificação.

## Limitações

- **Três vistas não existem nos arquivos.** Só há as cinco listadas, e as ausentes não foram criadas.
- **Ataque e arco só existem de frente.**
- **Não há arquivos próprios de espera, dano ou queda.**
- **O ataque vem sem arma.** A arma é uma camada separada, fora desta extração. No arco, a arma já faz parte do quadro.
- **A roupa feminina muda entre os arquivos originais.** As mangas são curtas na caminhada e longas no ataque e no arco. A diferença foi mantida.
- **O tempo de cada quadro** não foi investigado aqui, e nada foi observado no jogo em execução.

Nenhum teste de jogo foi executado. Os testes manuais continuam adiados.

## Revisão técnica da integração

Origem remota confirmada `22096f27e5aaf15e6502ea93d7ebeaaa24982eb1`; revisão em `feature/integracao-referencia-ltr`, baseada em `origin/develop 38cca0036ad5faf2e942c8966e463a5d585fe6d2`. Ferramenta e manifesto autorais incorporados sem alteração; os dois leitores existentes também permanecem intactos. Não foi necessário duplicar ou corrigir o decodificador.

[Verificações focais](evidencias/revisao-extracao-ltr.json): reprodução em duas pastas com72 PNGs idênticos; hashes RGBA, dimensões e áreas ocupadas iguais ao manifesto; índice/cabeçalhos e hashes brutos conferidos sem segundo decodificador. Destinos na instalação, em `img/`/`doc/` ou por escape `..` foram recusados. Hardlinks no primeiro e no último quadro e alvo não regular impediram qualquer escrita, inclusive do manifesto em `--write`. Manifesto ausente/alterado foi testado por fixtures em `tmp/`, sem editar o arquivo versionado. Bytes, mtimes e listagem das fontes, bem como o manifesto autoral, permaneceram iguais. A importação não criou saídas CHN/Mage. Um cache da fixture de importação foi corrigido no controle com `-B`, sem mudar o extrator para fazê-la passar.

Teste dinâmico de symlink não executado por falta de privilégio no Windows; o guard compartilhado foi revisado e os casos de hardlink foram executados. As verificações visuais e a comparação com a prancha anterior descritas acima pertencem ao autor. Nesta integração, a diferença das mangas foi preservada pela identidade dos pixels, sem retoque ou aprovação de arte do projeto.

O catálogo, o inventário e a consolidação passam a indicar LTR completa/reproduzível, preservando os registros parciais históricos. Continuam as limitações das cinco vistas e dos estados, sem pesquisa de temporização ou observação no original em execução. Não foram realizados testes do jogo, geradas variantes/animações ou alterado o piloto. Spellsword v02 e demais propostas continuam separados. Testes manuais e balanceamento permanecem adiados. Sem Pages, tag ou release.
