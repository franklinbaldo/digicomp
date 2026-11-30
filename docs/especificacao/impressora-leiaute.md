---
type: Documento
title: "Especificação do DR-70: leiaute da impressão"
description: "Formato de data e hora, leiaute numérico, sufixos de movimento, carta em caixa, matrizes de aspectos e exemplos de PRINT e LIST da impressora do DR-70, conforme o manual de 1978."
timestamp: 2026-11-29T23:30:00-04:00
estado: provisorio
---

# Leiaute da impressão

Parte da [especificação operacional](README.md), complemento de [impressora](impressora.md), que traz as quatro funções e o cabeçalho. Mesmas fontes e convenções: folha = 233 + n no capítulo XIX; "fac-símile" é reprodução da fita de papel.

## Formato de data e hora

- CHART imprime a data como digitada, mês.dia.ano: `8.7.1860` (folha 240).
- DRDT e LIST imprimem mês e dia com dois dígitos: `02.02.1979` glosado "February 2, 1979" (folha 276, p. XIX-43); `08.01.1895` glosado "August 1, 1895" (folha 282, p. XIX-49). **declarado** pelas glosas.
- **declarado** como fac-símile, conferido em segunda leitura a 400 e 600 dpi, folha 253: `DRDT 08.10 1895` e `DRDT 08.07 1895` têm ponto entre mês e dia e um espaço sem ponto antes do ano; os campos de hora da mesma linha têm pontos visíveis. Se o ponto nunca foi impresso ou se apagou a imagem não decide.
- Hora em H.MM.SS após `GMT`; uma hora digitada como 16 sai `16` (folhas 296–298).

## Leiaute numérico

| Elemento | Forma | Grau e folha |
| --- | --- | --- |
| Posição em TABLE | `<CORPO> = DD<SIGNO>MM`, grau com dois dígitos e zero à esquerda, minutos com dois dígitos, sufixo de movimento colado | fac-símiles, folhas 246, 257, 281 |
| Sol | `14<LEO>52 45`, segundos depois de um espaço; só o Sol tem segundos | fac-símiles |
| Cúspide | `H01  = 27<LEO>36`; rótulo `H` mais dois dígitos | fac-símile, folha 258 (p. XIX-25) |
| Carta | mesmos tokens `DD<SIGNO>MM[sufixo]`, precedidos do glifo do corpo; sem rótulos `H01`–`H12` | fac-símiles |
| Grau 30 | aparece como grau: `30<CAP>00`, `30<CAN>00` | fac-símiles, folhas 240, 258 |
| Arredondamento | o capítulo não diz se arredonda ou trunca | ausência registrada pela leitura |
| Zero | zero cortado ou pontuado, distinto do `O` de `ZOD` | fac-símiles; [nota do token](../manual-1978-token-de-formato.md) |

### Sufixos de movimento

**declarado**, folha 248 (p. XIX-15): "This 'dagger' indicates 'Stationary retrograde'. "R†", then, means the same as "RSR" on p. IV-04." "This 'plus' indicates 'Stationary direct'."R +", then, means the same as "RSD" on p. IV-04." Caixa da folha 249 (p. XIX-16): "† - the dagger - means stationary retrograde / + - the plus - means stationary direct / R† - means "retrograding from station-point" / R+ - means "retrograding toward station-point" / D† - means "direct, approaching SR-point" / D+ - means "direct, just leaving SD-point"". Na fita, `R` e `D` saem em altura reduzida; `+` e `†` elevados. **incerto**, segunda leitura a 400 dpi: os sobrescritos têm 6 a 8 pixels a 300 dpi e só se distinguem por traço alto (adaga) contra bolha redonda (mais); a atribuição do texto da folha 248, adaga para Plutão e mais para Vênus, confere com essa leitura, mas cada carta isolada (folhas 248, 296) não se decide pela imagem.

## Carta em caixa (CHART)

- **declarado**, folha 241 (p. XIX-08): "A simple way to read the houses on this square chart is to remember that the succedent houses appear on the four corners". Diagrama: topo 11 10 9 8; esquerda 12, 1; direita 7, 6; base 2 3 4 5.
- **declarado**, folha 248: cúspide 10 no centro da borda superior, cúspide 1 na borda esquerda; "His second house cusp is 17 <VIR> 07, his third house cusp is 12 <LIB> 46, etc., in a counterclockwise direction around the chart."
- **declarado**, folha 247: "Planets are sorted only according to house position; their actual position within the house (i.e., distance from the cusps) is not spatially indicated. Printing simply starts at the top of the space provided for each house and works down."
- Conteúdo, folhas 239, 247: "cusps, planets, <NNODE>, <SNODE> and <POF>". Os nomes `<SNODE>` e `<POF>` são rótulos do projeto: **o manual não nomeia** nenhum dos dois glifos (folhas conferidas em segunda leitura: 239, 247, 256; a tabela de notação da folha 256 não os tem). O glifo de `<SNODE>` são dois laços pequenos sobre um U, o do nodo invertido; o de `<POF>` é um círculo com cruz vertical (+), não X, nas duas folhas. Que o glifo invertido seja o nodo sul é **inferido**; a folha 100 declara o nodo sul "included by implication: it is always opposite", sem ligá-lo a um glifo impresso.

## Matrizes de aspectos

- SCAN e A ORB, **declarado**, folha 260: "The first aspect found is: 0 degrees of orb / <TRI> type of aspect / 28 minutes of orb". "It is read as "Sun - trine - Moon, with an orb of 0°28'."" Cada célula tem três linhas: graus de orbe, glifo, minutos de orbe. No apêndice, **declarado**, conferido em segunda leitura a 300 dpi: na matriz da folha 344 a célula A/Mercúrio traz `1`, quintil, `52`, e o display da folha 343 dá `-72   1.52`; a célula A-B da folha 345 traz `0`, semiquadratura, `53`, e o display da folha 344 dá `45   0.53`. A legenda explícita só existe na folha 260.
- Linhas e colunas, folha 265 (p. XIX-32): "The printer sets first operand terms at the left, and second operand terms across the top of the table; this is exactly the reverse of the auto-enter flow diagrams in section IX."
- Cabeçalho de colunas, repetido como rodapé: `:<SUN> <MOO> <MER>:<VEN> <MAR> <JUP>:<SAT> <URA> <NEP>:<PLU> <NNODE>`, com `:` como separador de grupo (fac-símiles).
- ASP, **declarado**, folha 263 (p. XIX-30): "If an angle is less than 100°, the top number in a box reads as degrees, and the lower number reads as minutes." "But if the angle is 100° or more, then it is printed in three parts, as for the Sun - Moon angle above. The "1" at the top means 100°; the "19" in the middle means 19°; the 32 at the bottom means 32'."
- Pontos médios, folha 266 (p. XIX-33): "The midpoints are printer [sic] in the zodiac format. The Sun-Moon midpoint, for example, is at 15°07' Gemini." Célula: graus / signo / minutos.
- Partes, folha 269 (p. XIX-36): "This table should be read from left to right, e.g., the top line reads: Sun - part - Moon, etc.."

## PRINT e LIST, exemplos de sequência

- PRINT com harmônico, folha 353: `[PRINT] [1] [.] [9] [ZOD] [X] (shift lighted) [<SUN>] [ENTER]` imprime `C1 NATAL TROP P.LONG PLAC ZOD` e `1 9 * <SUN> = 13<LEO>54 49`.
- PRINT com aritmética, capítulo XIX: `[PRINT] [10B] [1] [+] [1] [ENTER]`; com `[10B]`, "[4] [5] [10B] [÷] [6] [0] [ENTER]" dá "0.75 ... 45 minutes = 0.75 decimal hours" (folhas 272, 278, 285).
- Orbes nos exemplos de LIST: `[ORB] [2] [ENTER]` (folha 282) e `[ORB] [.] [3] [0] [ENTER]` (folha 285), impressos `2°00'` e `0°30'`.
- LIST com série 35: ver [funções estrela](funcoes-estrela.md#séries-de-impressora).
