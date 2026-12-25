# Estudo: grimório e seleção de magias

Pesquisa de 25/12/2026, branch `feature/qualidade-estudo-grimorio`, origem `97ea6376b7da0cef2a24caa43f3ddff8cf6e9cc3` (develop). Nada foi implementado. O original foi lido, não executado.

## Conclusão

O original trata magia em dois lugares: a exploração serve para **lançar** e a ficha serve para **consultar e organizar**. O projeto já resolve melhor custo, bloqueio e cancelamento durante a batalha. Faltam duas coisas do original: repetir a última magia com um comando e lançar magia fora da batalha. A segunda depende de regra nova.

Cada afirmação abaixo leva uma destas marcas: **[Dado]** arquivo ou recurso existente; **[Código]** interpretação estática, sem confirmação em jogo; **[Manual]**; **[Secundária]** wiki; **[Proposta]**. **Comportamento observado: nenhum.** A existência de um recurso não prova seu uso.

## Lançar durante a exploração

1. **Abrir.** [Código] A tecla C e o ícone de magia chegam à mesma rotina (0x2598A). [Dado] O painel P1.IMG traz um ícone de estrela dourada. [Código] Para quem não conjura, NOSPELL.IMG é desenhada sobre a posição do ícone (0x295DA).
2. **Escolher.** [Código] Uma lista pequena abre perto do canto inferior direito, com os nomes ordenados e **sem custo** (0x2A2FB). Setas, Page Up/Down, Home/End e Enter funcionam; clicar no item já selecionado confirma. Esc ou botão direito fecha sem lançar.
3. **Pagar.** [Código] O custo é o valor da magia dividido pelo nível. Silêncio ou pontos insuficientes bloqueiam com aviso, sem gasto. Se for possível lançar, os pontos saem **antes** da escolha de alvo (0x2A40F).
4. **Escolher o alvo.** [Código] Magia no próprio personagem não pede alvo. Toque, distância e área ao redor mostram, nesta ordem, "Pick spell target", "Fire spell at target" e "Release spell in your area" (0x29EC9).
5. **Cancelar o alvo.** [Código] O botão direito devolve o custo guardado (0x28542).
6. **Repetir.** [Código] Shift+C ou botão direito no ícone usam a última escolha, sem abrir a lista. Sem escolha anterior, a lista abre. O jogo guarda a **posição** na lista do personagem, não a magia; apagar uma magia pode, portanto, mudar o que será repetido. [Manual] [Secundária] Guia p. 32 e páginas Controls e Magic confirmam o atalho.

[Dado] Das 64 magias com nome em SPELLSG.65, 36 têm alvo no próprio personagem. [Código] Uma delas, Wanderlight, ainda assim pede mira, por causa de outro sinal no registro.

[Secundária] A página Bugs descreve ganho de pontos ao cancelar um item ofensivo. [Código] A leitura é compatível: um dos caminhos de item não atualiza o custo guardado, e o cancelamento devolveria o da última magia. É um defeito a não copiar.

## Consultar na ficha

- [Código] Na página 2, um botão alterna equipamento e magias (0x13CA5); quem não conjura recebe "You are not a spellcaster!". [Dado] EQUIP.IMG mostra EXIT, SPELLBOOK e DROP; SPELLBK.IMG e EQUIPB.IMG trazem os rótulos trocados.
- [Código] A lista mostra sete nomes por vez. Clicar na magia já selecionada abre a folha (0x13406). [Secundária] A wiki fala em clique duplo. [Manual] O guia, p. 17 e 31, diz que a lista mostra o custo; **isso diverge do código**, que só o desenha na folha.
- [Dado] CHARSPEL.IMG tem Name, Level, Balance, Spell Cost, Spell Name, Target, Save Vs., Casting Cost e Effects, além de Next Spell, Previous Spell, Delete Spell e Exit. [Código] Apagar pede confirmação. [Manual] Não se lança magia pela ficha.

## Comparação com o projeto

| Tema | Original | Projeto atual |
| --- | --- | --- |
| Onde lançar | Exploração em tempo real | Só em batalha; Cura e Dardo de fogo são exclusivas de combate |
| Lista | Só nomes | Ícone, nome, custo e descrição |
| Acesso rápido | Repetir a última | Atalhos 1 a 6 (até 8) e favoritos |
| Repetir | Um comando | Não há. O motor guarda a última habilidade, mas `setArenaCategory` abre sempre no primeiro item |
| Bloqueio | Aviso após escolher | Item esmaecido, com motivo |
| Alvo | Cursor na cena | Único alvo automático; escolha só com vários inimigos |
| Cancelar | Devolve pontos já descontados | Nada é descontado antes da ação |
| Consulta | Folha com efeitos | Menu Habilidade, somente leitura |

Fontes do projeto: `Arena_BattleUI.js`, `Arena_Abilities.js`, `Skills.json`, `CONSULTA_HABILIDADES_QUALIDADE.md`, `FAVORITOS_ATALHOS_QUALIDADE.md` e `HABILIDADES_M01_09.md`.

**Preservar pela identidade:** a separação entre lançar e consultar, o nome e a ideia de grimório, a repetição rápida e a dispensa de alvo nas magias pessoais.

**Modernizar:** custo sempre visível, motivo do bloqueio antes da escolha, cobrança só na execução, repetição ligada à magia e não à posição, e caminho completo por teclado e toque.

## Recomendações

1. **Já atendido:** custo, motivo do bloqueio, alvo único e cancelamento sem gasto na batalha. Manter como está.
2. **Melhoria futura:** repetir a última habilidade em batalha com um comando, conferindo de novo custo, arma e alvo. Não há requisito vigente que o exija.
3. **Expansão de escopo:** lançar magias pessoais na exploração por lista curta ou favoritos. Exige decidir quais magias valem fora do combate, o custo e o efeito no equilíbrio. Hoje a regra aprovada é "somente em combate".

Nenhuma nova correção foi identificada. O segundo Enter em Habilidade com um só personagem já consta do diagnóstico anterior (`97b70e5`).

## Próximo recorte possível

O criador de magias existe como recurso (SPELLMKR.IMG, SPELLMKR.TXT, BUYSPELL.IMG, FORM*.IMG, SPPARTS.RCI) e depende da Guilda, de ouro e das 32 vagas de magias próprias. Não foi estudado.

## Reprodução e limitações

```powershell
python -I tools/check-spellbook-original.py <pasta ARENA> <tmp/warrior/exe-unpacked.bin> <tmp/original-review/index.json> tmp/grimorio
```

- A ferramenta confere hashes, trechos de código e textos, e decodifica sete imagens em `tmp/`, fora do Git. Requer Pillow, o executável já descompactado e o índice do BSA, ambos existentes no `tmp/` do repositório principal.
- As cores das peças da ficha saem incorretas com PAL.COL; só os rótulos foram usados.
- Endereços referem-se ao executável descompactado. Nomes de rotinas e intenção são interpretação.
- Dados e fontes: [manifesto](referencias/estudo-grimorio-fontes.json). Testes manuais continuam adiados.
