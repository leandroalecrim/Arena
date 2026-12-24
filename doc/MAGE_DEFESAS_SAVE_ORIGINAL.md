# Mage — Shield e Spell Shield ao salvar e carregar

23/12/2026. Branch `feature/opcional-hammerfell39-mage-defesas-save`, base `2fca833fffcb0307e1255501bbfe9fe36c6330cc` (origin/develop). Trata a dúvida registrada na pesquisa de [magias defensivas](https://github.com/tjsp-lalecrim/Arena/blob/adb86c5/doc/MAGE_MAGIAS_DEFENSIVAS_ORIGINAL.md) (`adb86c5`). Também consulta a de [recuperação de magia](https://github.com/tjsp-lalecrim/Arena/blob/9467eb2/doc/MAGE_RECUPERACAO_MAGIA_ORIGINAL.md) (`9467eb2`). Nenhuma foi alterada. Entrega somente documental.

**Conclusão:** pela leitura do código, **o Shield é preservado por inteiro**. **O Spell Shield depende da vaga que o Mage ocupa** entre os oito inimigos ativos:

- **1ª à 3ª vaga:** sinal, chance e contador são gravados e restaurados.
- **4ª à 8ª vaga:** só o sinal é gravado. A chance e o contador ficam fora do arquivo.

**Certeza:** sólida para o que é gravado, porque código e tamanho dos arquivos concordam. O efeito após carregar é interpretação estática, sem observação no jogo.

## Onde cada dado fica

| Dado | Local | É salvo? |
| --- | --- | --- |
| Reserva de Shield | Registro do inimigo, `+0x41C` | Sim, nas oito vagas |
| Sinal de Spell Shield | Registro do inimigo, `+0x41A`, bit `0x1000` | Sim, nas oito vagas |
| Contador de Spell Shield | Tabela de tempos, linha da vaga, `+0x30` | Só da 1ª à 3ª vaga |
| Chance de Spell Shield | Tabela de tempos, linha da vaga, `+0x32` | Só da 1ª à 3ª vaga |

## Dados presentes nos arquivos

Endereços, bytes e hashes em [mage-defesas-save.json](evidencias/mage-defesas-save.json).

Os dez `SAVEENGN` da instalação têm 17.983 bytes. O tamanho é a soma exata dos quatro blocos gravados pelo código:

| Ordem | Tamanho | Conteúdo |
| --- | ---: | --- |
| 1 | 3.663 | Jogador, vagas dos inimigos e relógio |
| 2 | 8.432 | Oito registros de inimigos |
| 3 | 5.600 | Bloco não interpretado nesta tarefa |
| 4 | 288 | Início da tabela de tempos |

- Nos dez saves, cada vaga aponta para o registro de mesma ordem.
- Em quatro deles, uma **criatura** na 1ª vaga tem o sinal de Spell Shield, com chance 50 e contador gravados. Isso confirma o local dos campos no arquivo.
- **Nenhum save contém um Mage com Shield ou Spell Shield.** Nenhum tem defesa ativa da 4ª à 8ª vaga.

## Interpretação estática do código

### Por que parte da tabela fica fora

A tabela tem nove linhas de 64 bytes: uma do jogador e oito dos inimigos (`0x2D7B0`). São 576 bytes, mas o jogo grava e lê apenas 288 (`0x2613B`, `0x2633F`).

O corte cai no meio da linha da 4ª vaga, antes dos campos do Spell Shield. A causa não foi determinada; pode ser um engano entre tamanho em bytes e em palavras de 2 bytes, mas isso é **hipótese**.

### O que acontece após carregar

| Situação | Shield | Spell Shield |
| --- | --- | --- |
| Mage na 1ª à 3ª vaga | Continua com a reserva salva | Continua com a chance e o tempo salvos |
| Mage na 4ª à 8ª vaga, jogo recém-aberto | Continua com a reserva salva | Sinal ligado, mas chance e contador em zero |
| Mage na 4ª à 8ª vaga, mesma sessão | Continua com a reserva salva | Sinal ligado, com a chance e o contador que estavam na memória |

**Shield.** O uso consulta apenas o registro do inimigo (`0x2A93F`), que volta inteiro. Não há prazo a restaurar.

**Spell Shield com o jogo recém-aberto.** A área da tabela começa zerada no executável. Com contador zero, o sinal é desligado na próxima contagem de minuto (`0x2D734`). Até lá, o teste ainda ocorre, mas parte de uma chance zero, com o ajuste de nível. A defesa fica, portanto, muito reduzida e termina em seguida.

**Spell Shield na mesma sessão.** A leitura não limpa a parte não salva. O efeito pode herdar valores de outro momento da partida, para mais ou para menos. O resultado não é determinado pelo arquivo.

Assim, **ver o sinal no save não basta** para afirmar que o Spell Shield continuará funcionando.

### É o mesmo inimigo?

Sim, no caminho examinado. As vagas e os registros são gravados na mesma ordem e lidos de volta sem criar outro inimigo. A linha da tabela é achada pela posição da vaga, que também é preservada.

Um inimigo novo é outro caso: ele recebe a primeira vaga livre (`0x25E2F`) e não faz parte da restauração.

### Contador ou relógio?

O prazo é um **contador regressivo**, não uma hora final. Ele cai 1 quando o minuto do relógio do jogo muda (`0x15EF`, `0x1649`).

O relógio e o último minuto processado também estão no primeiro bloco do save. Por isso, não foi encontrada contagem do tempo real em que o jogo ficou fechado.

### Rotinas após a leitura

- Não foi encontrada gravação que apague o Shield ou o sinal de Spell Shield do Mage.
- Uma rotina refaz contadores e chances só para a criatura de número 42 na 1ª vaga (`0x19FBE`, `0x1A814`). Ela não vale para o Mage.
- Outra ajusta a lista geral de efeitos com duração (`0x2F11C`), que não é a tabela do Spell Shield.

## Comportamento de outra implementação

O OpenTESArena, no commit `db340fcd27dd`, descreve o formato em `ArenaTypes.h` e `ArenaTypes.cpp`:

- Oito inimigos, cada um com os campos de efeitos ativos e de valor de escudo.
- Um bloco final de 288 bytes, marcado como desconhecido.

Isso concorda com a divisão lida aqui. O projeto não identifica a tabela de tempos nem confirma o funcionamento após carregar.

## Caminhos examinados

- Gravação e leitura do `SAVEENGN`.
- Rotinas chamadas logo após a leitura, na busca por gravações nos campos das defesas.
- Contagem por minuto e uso de Shield e Spell Shield.

A busca por gravações cobriu acessos diretos aos campos. Um acesso por endereço calculado poderia escapar.

## Pontos que exigem observação no original

1. Se um Mage com Shield mantém a reserva após carregar.
2. Se o Spell Shield continua até o prazo em um Mage da 1ª à 3ª vaga.
3. Se o Spell Shield se perde no minuto seguinte em um Mage da 4ª à 8ª vaga, com o jogo recém-aberto.
4. Se carregar na mesma sessão muda esse resultado.

## Dúvidas restantes

- A vaga que o Mage ocuparia em cada encontro não foi determinada. A ordem de criação e as vagas livres influenciam.
- Não se sabe se o corte da tabela é intencional.
- Não há save com um Mage protegido para conferência direta.

Estes resultados tratam só de Shield e Spell Shield. Outros efeitos na mesma tabela não foram analisados.

## Pesquisa e adaptação

Este documento descreve o original. Ele não propõe formato de save, migração, duração nem regra para o remake, e não autoriza implementação.

## Verificação

O ACD.EXE descompactado usado está em `tmp/warrior/exe-unpacked.bin` do repositório principal. Para reconferir os trechos, a partir da raiz desta branch:

```powershell
node -e "const f=require('fs'),x=f.readFileSync(process.argv[1]),r=JSON.parse(f.readFileSync('doc/evidencias/mage-defesas-save.json'));const bad=r.executable.filter(e=>x.subarray(Number(e.at),Number(e.at)+e.hex.length/2).toString('hex')!==e.hex);console.log(r.executable.length+' trechos, '+bad.length+' divergentes')" "D:\RPG Maker MV\Projects\Arena\tmp\warrior\exe-unpacked.bin"
```

A instalação e os saves existentes foram apenas lidos. Nenhum save foi criado ou modificado, e nenhum teste do jogo foi executado. Os testes manuais continuam adiados; isto não é aprovação funcional.
