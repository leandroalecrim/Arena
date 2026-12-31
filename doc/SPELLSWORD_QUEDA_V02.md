# Spellsword — revisão da queda v02

**V02 candidata aguardando avaliação visual. V01 reprovada.** Nenhuma integração ou cadastro funcional.

O responsável reprovou `e490b90139e63e296fba3be981844f4f88583b27`: leitura de agachamento, palma sustentando a descida, acomodação do quadril e tronco apoiado, em vez de derrota involuntária. A v01 inteira permanece intacta para rastreabilidade; seus checks técnicos anteriores não equivalem a aprovação de movimento. Esta revisão não modifica a imagem aprovada de espera, mapa, caminhada, ataque, conjuração ou reação ao dano.

Branch `feature/opcional-hammerfell39-spellsword-queda-v02`, base explícita `e490b90139e63e296fba3be981844f4f88583b27`. [Briefing](arte/spellsword-queda-v02/briefing.json) e [contrato de escopo](../tools/delivery-contracts/spellsword-queda-v02.json) fixados antes da geração, commit `eb48eb5`. Worktree seletiva única em `D:/RPG Maker MV/Projects/Arena-worktrees/spellsword-queda-v02`, retida durante avaliação.

## Revisão das poses

| Momento | V01 reprovada | Intenção e alteração visível da v02 |
|---|---|---|
| Perda de equilíbrio | Corpo quase vertical, seguido de agachamento | Tronco já inclina e as pernas cedem lateralmente; mão livre reage no ar |
| Descida/apoios | Palma apoiada antes do contato lateral | Tronco desce em diagonal, sem etapa separada de sustentação pela palma |
| Contato | Quadril acomoda e mantém o tronco alto | Ombro/lado chegam ao chão; braço livre cede junto ao corpo |
| Final | Cabeça e tórax elevados, pernas acomodadas | Cabeça baixa junto ao chão, olhos fechados, braço relaxado e tronco sem apoio no cotovelo |

Essas diferenças foram inspecionadas nos quadros e montagens. São alterações de desenho, **não declaração de que a leitura de peso, naturalidade ou derrota foi aprovada**. A percepção do ciclo completo, inclusive o início mais inclinado e o contato, precisa da avaliação do responsável.

## Referências e produção

Uma chamada nativa de geração de imagens para seis poses novas, com o mestre de combate aprovado como referência principal. A v01 não foi usada como referência positiva de geração; é somente comparação negativa preservada. Mesmo rosto sem barba, cabelo louro curto, malha de aço, couro vinho, botas/joelheiras e espada simples de guarda de latão na mão direita anatômica. Não há sangue, ferimento, magia, som ou equipamento novo. A espada acompanha a mão direita e termina à frente do corpo, sem ser solta ou colocada deliberadamente por um gesto independente.

Consultados pesquisa de [dano/derrota humana](HUMANOS_DANO_DERROTA_ORIGINAL.md), extrações CHN/LTR existentes e precedente técnico da queda do Mage. As famílias examinadas não fornecem quadros próprios de queda. A sequência é adaptação, sem alegar reprodução literal ou observação no DOS. Não se fez nova pesquisa do executável. [Fontes/hashes](arte/spellsword-queda-v02/sources.json) e [prompt efetivo](arte/spellsword-queda-v02/prompts.json).

## Arquivos para avaliação

- [Folha candidata](../art/candidates/spellsword-queda-v02/Arena_Combat_spellsword_fall_v02.png):1152×160 RGBA, seis células192×160.
- [Prancha sequencial1:1/2×](arte/spellsword-queda-v02/prancha-queda-1x1-2x.png).
- [Comparação v01/v02](arte/spellsword-queda-v02/comparison-v01-v02.png), com o mesmo timing e rótulos de reprovação/candidatura.
- [Preview v02](arte/spellsword-queda-v02/preview.gif): uma reprodução e pausa final de3s, sem retorno à espera.
- [Mestre](../art/masters/spellsword-queda-v02/source.png), [registro/contatos](arte/spellsword-queda-v02/registration.json), [exportações/hashes](arte/spellsword-queda-v02/exports.json) e [descritor](arte/spellsword-queda-v02/motion.json).

Todos os previews são **montagens externas**, não execução funcional. A espera inicial aprovada é reutilizada intacta. O GIF não contém extensão de repetição; reabrir para rever. Mantidos seis quadros e8/10/10/10/12/36 atualizações da v01, `loop:false` e `impact:null`. Não se acelerou o GIF para mascarar a pose. Não há retorno, ressurreição ou lançamento de efeito.

## Exportação e verificações

Reaproveitados exportador/checker da v01 em caminhos próprios, `battle_components.cutouts` e `sprite_candidate_checks.sha/check_hashed_images`. Alterações somente para nomes/registro v02, comparação e indicadores adicionais. Nenhum auxiliar compartilhado ou consumidor anterior alterado, nenhuma verificação enfraquecida. Mantidos grade/seis quadros, alfa, margens, hashes, descritor, escala comum, registro de piso e preview não repetido.

Uma densidade proporcional88/427 para o atlas completo, com alfa pré-multiplicado/Lanczos e pivôs fixos por coluna. A altura ocupada varia88/72/51/37/35/36px, sem exigir altura ou borda inferior constante. No segundo quadro, a sola fica acima da linha de piso registrada, refletindo a perna que cede; não foi puxada ao chão pelo alfa. A figura deitada não foi ampliada nem comprimida por quadro. Nenhuma reconstrução procedural de corpo, mão ou espada, deformação, rotação ou interpolação artística por código. O envelope coube em192×160.

Centros de cabeça estimados e contatos foram registrados para projetar a trajetória e inspecionar deslocamento/acomodação. A perda de equilíbrio inicial inclina o corpo em relação à origem fixa dos pés; não foi recentrada para ocultar esse movimento. Variações de bounding box e do eixo aparente da espada permanecem indicadores. Não são prova de peso, anatomia, fluidez ou pega correta. O início, a resposta do braço e a estabilidade perceptiva após o contato continuam pontos de avaliação humana.

```powershell
python tools/export-spellsword-queda-v02.py
python tools/check-spellsword-queda-v02.py
node tools/verify-delivery.cjs --root . --base e490b90139e63e296fba3be981844f4f88583b27 --delivery HEAD --contract tools/delivery-contracts/spellsword-queda-v02.json --format text
```

Resultados estruturados em `arte/spellsword-queda-v02/technical-check.json`, `repeatability.json` e `delivery-check.json`. **Checks técnicos passarem não significa leitura visual corrigida ou aprovada.** Não executados testes funcionais, bateria de campanha, save/load ou acesso a saves pessoais. Critérios de distribuição, cadáver persistente, loot e combate funcional são não aplicáveis. Ferramentas exigem execução explícita, sem aprovação, correção artística, merge ou publicação automática.

Resultado executado: `technical-pass_visual-pending`, onze referências originais disponíveis conferidas por hash, mestre aprovado/evidência estática e v01 fixados. Duas exportações com hashes idênticos de folha, descritor, manifesto, prancha, preview e comparação. Sintaxe Python, JSON e vínculos documentais passaram. Verificador `technical_pass`, zero divergências obrigatórias: escopo, arquivos protegidos, imagens fixadas, quatro propostas declaradas e declaração local do Pages preservados. Relatório versionado referente à produção `b2e74b6`; o commit final de evidências também é verificado antes da publicação da branch.

Indicadores de inspeção: centros estimados da cabeça em célula `[65,72]→[52,85]→[48,110]→[47,126]→[45,133]→[43,133]`; último delta de envelope `[-1,-1,+5,0]`px, com pequena extensão/acomodação de membros e lâmina; eixo aparente estimado30,24–35,06px. Não se interpreta isso como comprimento físico ou naturalidade certificados. A mudança inicial de inclinação, o pequeno assentamento entre os últimos quadros e a projeção da espada permanecem explicitamente para avaliação. O último quadro é mantido3s sem loop, sem transformação de deslizamento acrescentada pelo exportador. Nenhuma aprovação visual presumida.

## Preservação

V01, imagens aprovadas, runtime, dados, mapas, regras, recompensas e saves intactos. Sem merge em main/develop ou cadastro no piloto. Pages congelado em `mq02-test-42bd59e`, sem deploy, tag ou release. Demais propostas e seleção mundial separadas. WARDROBE sem distribuição, nichos físicos pendentes. Claude pausado; testes manuais integrados e M02-BAL adiados.

Uma worktree para a revisão, sem cópias por captura ou dependências/caches duplicados; fontes originais apenas lidas e fora do Git. Mestre utilizado versionado nos caminhos próprios; saída original da ferramenta retida em seu cache. V01 e referências necessárias preservadas, sem limpeza geral. Nenhuma outra animação, integração, cadáver de mapa ou inimigo iniciado.
