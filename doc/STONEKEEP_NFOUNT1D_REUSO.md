# Stonekeep — comparação de reuso NFOUNT1D

Base develop `248ea2456481407ea26d3e212f1e621b53d754bf`, branch `review/m02-stonekeep-nfount1d-reuso`. Proposta de análise, **sem merge, arte nova, reexportação de asset, protótipo ou alteração funcional**. Contrato prévio `023889f`; dados/runtime/assets/Rihad/geradores/propostas protegidos. Resultados técnicos não aprovam identidade visual ou contrato físico.

## Identidade e posição

Uma ocorrência NFOUNT1D.DFA, flat30, MIF(39,30). Inventário e cache existente confirmam MAP1=`0x801E`, FLOR=1024(`0x0400`). Projeção integral vigente `3+3*(89−39),3+3*30` = **Map015(153,93)**. O campo histórico `currentMV=(129,93)` pertence ao recorte antigo; não mover o ponto integral para ele.

Cache `tmp/m02-objects/39699021.MIF-1.json` SHA-256 `1e8a4501963e8060e4ec770b5f3f35b878c2a5290f94de99cd2eece9e2c32c74`; INF decodificado `22650b76e46bf5b9381d99a2c8ca79e52a5dba11014ee70cf3db510bb4606b29`. A proveniência original MIF é a já registrada em TEXT1, não nova decodificação. Índice de flats/INF e inventário são dados; aparência não demonstra cura, descanso, consumo, loot ou interação.

Não havia referência extraída D com nome identificável nos diretórios consultados; a existente `tmp/fang-final-props/NFOUNT1T.DFA.png` é outra variante, não equivalente. Feita somente leitura focal de **um recurso**, usando o índice GLOBAL.BSA já disponível: offset9677762,8091bytes, SHA-256 `837e99e6fcb5af559b3eb6575e127996570052db7e2eab14532b3ccc2681feea`. Instalação aberta em `rb`; nenhum arquivo original modificado ou copiado para Git. Paleta PAL.COL hash `e2ac903f3580024ed5a50b03066786a52d48558f2a326d898693803c9044641a`.

Cabeçalho DFA: campo n=4, interpretado pelo leitor existente como4quadros,109×110, base RLE6937bytes. Base e três patches foram conferidos; a presença do trailer impede alegar validação exaustiva da contagem/formato. O leitor RLE existente de `check-mage-hammerfell39-sources.py` foi reutilizado; os patches seguem a rotina focal já documentada em `tmp/original-review/decode-consult.py`. Os outros quadros diferem da base em167/155/164pixels. **Há sequência visual variável no recurso**, não mera inferência pela extensão. Não foram observados DOS, cadência, execução integral ou regras de animação originais. Restam4bytes de trailer, reportados com hash e sem significado atribuído; a rotina não certifica todo o formato. A primeira asserção de consumo integral detectou essa sobra; ela foi convertida em limitação explícita, não alegação de decodificação integral.

## Comparação visual (somente montagem)

A prancha local com original e três candidatos está em **`D:/RPG Maker MV/Projects/Arena/tmp/stonekeep-nfount1d-reuso/comparacao-original.png`**; primeira referência em `NFOUNT1D-first-frame.png` no mesmo diretório ignorado. Ambas contêm pixels originais e **não entram no Git/pacote**. Foram mostradas na avaliação local. A prancha versionada abaixo contém somente arte existente do projeto:

![Prancha de candidatos existentes, sem aplicação funcional](evidencias/stonekeep-nfount1d-reuso/candidatos.png)

Ordem: fonte circular ativa / NWELL1 / NWELL2. A prancha local acrescenta a referência D à esquerda. Tudo em pixels nativos1:1, sem redimensionar fontes ou retocar desenhos. **Igualdade de pixels na prancha não equipara escala física DOS/MV**; tiles de48px servem apenas para descrever os candidatos do projeto. Recortes são vistas dos componentes consumidos, não novos assets exportados.

| Peça | Identidade/material/câmera | Diferenças relevantes |
| --- | --- | --- |
| Original D | Figura alada sobre bacia/pedestal retangular de alvenaria escura, água azulada, detalhes laterais ornamentados;109×110 no quadro original | “Dragão/gárgula” é descrição visual, não identificação canônica de espécie. A câmera original não deve ser copiada automaticamente para um mapa ortogonal |
| Fonte Rihad | Pequena bacia circular de pedra cinza, jato central e água azul-petróleo, vista elevada compatível com a grade | Não tem criatura alada nem pedestal retangular; compartilha pedra/água, mas não identidade. Não há parede/chão incorporados; há margens e resíduos de alfa fraco, não base física |
| Componente do atlas de interiores | É a mesma pintura da fonte circular, recomposta em2×2tiles | Igualdade de todos os pixels com o corpo do runtime confirmada; **não é segundo candidato independente** |
| NWELL1 ativo | Poço circular, travessa/manivela de madeira, sem cobertura; vista ortogonal elevada | Falta criatura, pedestal e jato; função visual diferente, não substituto de NFOUNT1D |
| NWELL2 ativo | Poço com postes e cobertura vermelha | Cobertura/estrutura sem correspondência com D; não adaptar sua arquitetura por associação |

Arquivo Rihad `img/characters/!$Arena_Rihad_Fountain_Reuse_V01.png`,288×576, hash `ac65be9c6c34810d47b2df07ec77ed9d0078086d5b8da8f90f8c1374d6d7389b`. O exportador existente copiou sem nova pintura a fonte do atlas `Arena_Rihad_Interiors_V01_D.png`, módulo inicial540,2×2. A origem é a interpretação de fonte de interiores descrita em `RIHAD_INTERIORES_V01.json`, cujo estado é avaliação visual pendente; estar ativo não transfere aprovação para Stonekeep.

## Consumidor e colisão existentes — apenas referência

`m02-scenery.cjs` usa a folha `$` nativa3×4: célula96×144, direção2, pattern1, directionFix=true, walkAnime=false, stepAnime=false, lista de evento vazia. As três colunas da primeira linha repetem a pintura; não representam animação de água. Outras linhas vazias. **O consumidor conhecido do projeto é estático**, embora o original tenha quadros variáveis.

Âncora normal do sprite `(0.5,1)` → local(48,144). Corpo significativo com alfa≥16: `(17,62)–(79,125)`, cerca62×63; suporte bruto do alfa `(2,48)–(90,138)` inclui resíduos fracos. A discrepância para o corpo aproximado histórico `(18,63)–(78,125)` depende do limiar, não de pixels alterados. Não usar qualquer desses retângulos como collider.

Perfil urbano atual `urbanFountain`: células `(x,y−1),(x+1,y−1),(x,y),(x+1,y)`, offset visual(+24,0), evento lógico preservado, prioridade normal e sprite through=true; colisão é compilada separadamente na camada2 com tile767/flags15. O footprint96×96 é físico proposto em Rihad; o quadro96×144 inclui projeção alta. O atlas de interiores tem outro perfil de origem. Não intercambiar essas origens/contratos automaticamente.

[Histórico da correção](plugins/Arena_RihadDecor.md#fonte-e-seções-de-entrada--26112026): a base anterior de um tile permitia atravessar pedestal/bordas, defeito confirmado na prévia; correção alinhou25fontes com máscara2×2 e offset+24px. Testes técnicos focais registrados; avaliação manual dos ajustes permanece pendente. Atividade no runtime não certifica o encaixe ou a fidelidade. Nenhum teste histórico foi reexecutado ou declarado aprovado aqui; Rihad ficou intacta.

## Encaixe estático em Stonekeep e decisão

Na janela consultada X152–155/Y91–94, todas as regiões são4, sem água. Chave opcional/evento841 está em(150,93), três tiles a oeste; não pode perder aproximação/coleta. Nenhum evento coincide com(153,93) na consulta. O envelope hipotético da máscara urbana ocuparia(153,92),(154,92),(153,93),(154,93); isso só mostra onde ela cairia, **não testa conectividade, retorno, oclusão ou a física original**. Não alterar piso, paredes ou vizinhos para acomodar uma peça. Elevação visual pode cobrir tiles ao norte sem torná-los sólidos.

**Conclusão: nova arte necessária para identidade fiel de NFOUNT1D.** Reuso direto da fonte circular não é coerente com a característica distintiva da referência. Escala, offset ou máscara não corrigem a ausência da criatura e do pedestal; os poços tampouco. Não gerar nada nesta entrega e não substituir a peça por conveniência.

**Contrato preliminar/limites:** preservar o ponto lógico(153,93); não há asset escolhido para cadastro e **nenhuma máscara física recomendada/aprovada** para esta peça. Escala, orientação ortogonal, âncora e base devem ser definidos depois da identidade visual de uma futura amostra, separando volume da figura alada e área de contato da bacia. A âncora(48,144), offset+24 e base2×2 descritos acima são do consumidor atual, não proposta aprovada de Stonekeep. Eventual simplificação estática de um original com4quadros requer decisão explícita. Sem cura, descanso, som, interação, loot ou recompensa.

Próximo passo sujeito a orientação: autorizar um briefing/amostra própria de NFOUNT1D preservando criatura alada, pedra e bacia retangular, com câmera ortogonal; só depois avaliar contrato físico em protótipo. Não produzir, prototipar ou distribuir por associação a esta comparação.

## Reprodução, verificações e retenção

```powershell
python tools/compare-stonekeep-nfount1d.py --json
# Somente se forem necessárias as montagens de avaliação, sem escrever em img/art/data:
python tools/compare-stonekeep-nfount1d.py --boards --json
node tools/verify-delivery.cjs --root . --base 248ea2456481407ea26d3e212f1e621b53d754bf --delivery HEAD --contract tools/delivery-contracts/stonekeep-nfount1d-reuso.json --format text
```

Consulta padrão somente leitura/stdout; `--boards` escreve explicitamente a comparação original apenas na referência tmp indicada e a prancha sem originais em `doc/evidencias/stonekeep-nfount1d-reuso/`. Não reexporta arquivos runtime. Sem código da branch avaliada executado para gerar mapas: GitReader e leitura de blobs foram usados para cadastros/consumidores; o pequeno auxiliar Pillow lê blobs fixados e reaproveita o leitor RLE, sem reconstrução ou geração artística. [Dados mecânicos](evidencias/stonekeep-nfount1d-reuso/consulta.json), [checks](evidencias/stonekeep-nfount1d-reuso/checks.json), [verificador](evidencias/stonekeep-nfount1d-reuso/verifier.json).

Conferência mecânica cobre hashes/dimensões/alfa, igualdade runtime-atlas, flat/projeção/regiões e ausência de diff protegido. Forma, adequação de câmera, qualidade e decisão de reuso são avaliação visual humana; alfa não determina collider. Não foi observado jogo original ou executado navegador, save, emulador ou build. Manter esta worktree enquanto a proposta aguarda avaliação. Referências tmp únicas: preservar durante avaliação; nenhuma limpeza geral/cópia de cache ou projeto por caso. Apenas branch de revisão publicada, sem merge main/develop, Pages, tag/release ou fechamento de marco. Pages continua `mq02-test-42bd59e`; demais propostas/seleção mundial separadas, WARDROBE sem distribuição/nichos pendentes e testes manuais/M02-BAL adiados.
