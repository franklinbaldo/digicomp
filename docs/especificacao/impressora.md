---
type: Documento
title: "Especificação do DR-70: impressora"
description: "Gramática do cabeçalho, rótulos de campo, leiaute numérico, formato de data e as funções CHART, TABLE, PRINT e LIST da impressora do DR-70, conforme o manual de 1978."
timestamp: 2026-11-29T22:00:00-04:00
estado: provisorio
---

# Impressora

Parte da [especificação operacional](README.md). Fonte: seção 3 da leitura do capítulo XIX (folhas 234–298, pp. XIX-01 a XIX-65, folha = 233 + n), a leitura de formatos numéricos e o apêndice I. O achado sobre o último token está também em [Manual de 1978: o último token do cabeçalho](../manual-1978-token-de-formato.md). "Fac-símile" é reprodução da fita de papel; "tipografado" é texto do próprio manual.

## As quatro funções

| Função | Definição declarada | Tecla e SHIFT | Folha |
| --- | --- | --- | --- |
| CHART | "Chart function: prints out all basic data automatically. (XIX)"; o CHART "first prints a header indicating Chart Number, Chart Type, Zodiac Type, Coordinate, date, time, latitude and longitude for the chart in use" | legenda superior de CHART/PRINT; `[CHART] [ENTER]` com SHIFT aceso (f. 356) | 60, 247 (p. XIX-14) |
| TABLE | "Table function: prints data in tabular form. (XIX)" | legenda inferior de LIST/TABLE; SHIFT normal (f. 342, 344) | 60 |
| PRINT | "Print function: prints out user-calculated data. (XIX)" | legenda inferior de CHART/PRINT; SHIFT normal (f. 353) | 60 |
| LIST | "List function: prints out changes in planet or house cusp positions for user-specified time increments. See section XIX." | legenda superior de LIST/TABLE; SHIFT aceso (f. 354) | 60 |

Teclas e séries que só servem à impressora: `INTVL`, "(Used with printer only)" (folha 74); séries `*12`, `*30`, `*33`, `*34`, `*35` ([funções estrela](funcoes-estrela.md)).

## Cabeçalho, linha 1

Forma observada: `C1 NATAL TROP P.LONG PLAC 10B`.

- **declarado**, folha 259 (p. XIX-26): "C1 NATAL tells you that the table is of data from "Chart One, Natal." TROP means that this chart is in a Tropical zodiac. P LONG means that the coordinate in use is Planetary Longitude (zodiacal degrees). PLAC means that the cusps of C1 Natal are calculated according to Placidus." O texto tipografado escreve "P LONG" sem ponto.
- **declarado**, folha 240 (p. XIX-07): as chamadas do fac-símile dão a ordem CHART NUMBER, CHART TYPE, ZODIAC TYPE, COORDINATE, HOUSE SYSTEM.

### Rótulos de campo

**declarado**, folha 256 (p. XIX-23), "A full listing of printer notation as used in the CHART function", tipografado:

| Campo | Valor e token |
| --- | --- |
| Número da carta | Chart One `C1`; Chart Two `C2` |
| Tipo de carta | Natal `NATAL`; Primary Directions `PRIM`; Secondary Progressions `SEC`; Tertiary Progressions `TERT`; Solar Return `<SUN>RTN`; Lunar Return `<MOO>RTN`; Solar Arc `<SUN>ARC` |
| Zodíaco | Tropical `TROP`; Sidereal `SIDL`; Heliocentric `HELIO` |
| Coordenada | Planetary Longitude `P.LONG`; Planetary Latitude `P.LAT`; Right Ascension `RA`; Declination `DECL` |
| Casas | Placidus `PLAC`; Dalton `DALTON`; Koch `KOCH`; Porphyry `PORP`; Regiomontanus `REGIO`; Meridian `MER`; Campanus `CAMP` |
| Estações | Stationary Retrograde `†`; Stationary Direct `+` |

- O ponto em `P.LONG` e `P.LAT` "is clearly present at 400 dpi" na tabela e nos fac-símiles; em alguns fac-símiles está apagado ou ausente (**incerto**, folhas 244, 253, 262, 281; na folha 293 parece vírgula).
- A leitura de formatos transcreve os retornos como "Solar Return RTN, Lunar Return RTN", sem glifo; a do capítulo XIX, com glifo. Conflito nas [pendências](pendencias.md).
- Nas impressões só aparecem `PLAC` e, no apêndice, `PORP` (folhas 355–358). `DALTON`, `KOCH`, `REGIO`, `MER` e `CAMP` só estão na tabela tipografada. O dial chama as posições `PLACID`, `MERID`, `PORPH`.

### Campos acrescentados

- Direções primárias: `C1 PRIM TROP DIR P.LONG PLAC 10B` (folha 272, p. XIX-39, fac-símile). `DIR` não é explicado no capítulo; a luz DIR/CONV do display é declarada na folha 68.
- Quando o primeiro operando não é o planeta selecionado, a linha 1 termina com ele: `C1 SEC TROP P.LONG PLAC 10B <SUN>` (folhas 243, 292).

### Último token

- Aparece em todo cabeçalho de TABLE e LIST lido no capítulo XIX e nunca nos cabeçalhos de CHART (folhas 240, 248–253, 296–298). É observação dos fac-símiles em passagem única; o texto não dá regra. Nas folhas 298 e 356 a ausência foi lida em baixa resolução (**incerto**: um token apagado ou cortado).
- Valores observados: `10B` na maioria; `ZOD` nas folhas 353 (p. AI-16) e 358 (p. AI-21). `60B` não aparece em nenhuma impressão.
- **incerto**: o último caractere de `10B` também se lê `8`; `100` é menos provável (seção 5 da leitura do XIX, item 1; leitura de formatos, item 1).
- **inferido**, sem declaração do manual: o token é o formato numérico ativo no momento da impressão. Na folha 353 a sequência `[PRINT] [1] [.] [9] [ZOD] [X] [<SUN>] [ENTER]` tem `ZOD`; na folha 357 a tecla `ZOD` entra em `MEM` antes da tabela da folha 358; o exemplo 1 da folha 355, sem tecla de formato, sai com `10B`. A tabela de notação da folha 256 e o resumo de notação da folha 336 (p. XX-37) não citam o campo; a folha 307 (p. XX-08) promete explicar os cabeçalhos numa "Part VI" que não o faz.
- Contra a inferência, a folha 265 (p. XIX-32) tem uma tabela de pontos médios "printer [sic] in the zodiac format" com cabeçalho `10B`.

## Cabeçalho, linhas seguintes

| Linha | Forma | Grau e folha |
| --- | --- | --- |
| TABLE, linha 2 | eco da operação: `<SUN> SCAN <MOO>`, `<SUN> SCAN C1 <SUN>`, `<SUN> SCAN C1 SEC <SUN>`, `<SUN> ASP <MOO>`, `<MOO> A-ORB <SUN>`, `<SUN> MID PT <MOO>`, `<SUN> PART <MOO> PART H01`, `PART NATAL <SUN> PART NATAL H01`; ou um corpo ou cúspide (`<SUN>`, `H01`) | fac-símiles do capítulo XIX |
| SCAN e A ORB, linha 3 | `ORB 10°00' 10.01 11.11`: "The first two terms identify the orb in use." "The second two terms identify the aspects DR-70 will search for in the SCAN" | declarado, folha 260 (p. XIX-27) |
| CHART, linha 2 | `DATE   8.7.1860 GMT     5.51.35` | fac-símile, folha 240 |
| CHART, linha 3 | `LAT   51°29'30"N  LONG    0°00'30"W`; segundos nulos omitidos: `42°15'N`, `71°07'W` | fac-símiles, folhas 240, 296–298 |
| CHART, linha 4 | posição do Sol `14<LEO>52 45`; chamada "Sun's position to seconds of arc" | declarado, folha 248 (p. XIX-15) |
| Carta derivada | acrescenta `DRDT 09.11.1860       5?48?42'`; separadores **incertos** (`5.48.42` ou `5°48'42"`) | fac-símile, folha 249 |
| LIST, pré-cabeçalho | `C<n> <TIPO> DRDT MM.DD.YYYY      HH.MM` antes de cada item; na folha 286 um token `ST` segue a data, sem explicação, e a hora pode sair `20°45'` | fac-símiles |

- **declarado**, folha 250 (p. XIX-17): "DR DT means "derived date", i.e., the "as if" birthday for which the chart is actually cast. Refer to p. XII-06. The next number is the GMT for which the derived chart is cast." "only two terms have changed from the header of the natal chart ... the date and the 'Chart Type' ... All other data was "carried over" from the natal chart."
- Espaçamento entre campos estimado em ±1 espaço (seção 5 da leitura do XIX, item 39).

## Formato de data e hora

- CHART imprime a data como digitada, mês.dia.ano: `8.7.1860` (folha 240).
- DRDT e LIST imprimem mês e dia com dois dígitos: `02.02.1979` glosado "February 2, 1979" (folha 276, p. XIX-43); `08.01.1895` glosado "August 1, 1895" (folha 282, p. XIX-49). **declarado** pelas glosas.
- **incerto**, folha 253: `DRDT 08.10 1895` e `08.07 1895` sem ponto visível antes do ano.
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

**declarado**, folha 248 (p. XIX-15): "This 'dagger' indicates 'Stationary retrograde'. "R†", then, means the same as "RSR" on p. IV-04." "This 'plus' indicates 'Stationary direct'."R +", then, means the same as "RSD" on p. IV-04." Caixa da folha 249 (p. XIX-16): "† - the dagger - means stationary retrograde / + - the plus - means stationary direct / R† - means "retrograding from station-point" / R+ - means "retrograding toward station-point" / D† - means "direct, approaching SR-point" / D+ - means "direct, just leaving SD-point"". Na fita, `R` e `D` saem em altura reduzida; `+` e `†` elevados e às vezes difíceis de distinguir (seção 5 da leitura do XIX, itens 36–38).

## Carta em caixa (CHART)

- **declarado**, folha 241 (p. XIX-08): "A simple way to read the houses on this square chart is to remember that the succedent houses appear on the four corners". Diagrama: topo 11 10 9 8; esquerda 12, 1; direita 7, 6; base 2 3 4 5.
- **declarado**, folha 248: cúspide 10 no centro da borda superior, cúspide 1 na borda esquerda; "His second house cusp is 17 <VIR> 07, his third house cusp is 12 <LIB> 46, etc., in a counterclockwise direction around the chart."
- **declarado**, folha 247: "Planets are sorted only according to house position; their actual position within the house (i.e., distance from the cusps) is not spatially indicated. Printing simply starts at the top of the space provided for each house and works down."
- Conteúdo, folhas 239, 247: "cusps, planets, <NNODE>, <SNODE> and <POF>". O nome `<SNODE>` é **inferido** pela leitura (glifo invertido do nodo, nunca nomeado no capítulo).

## Matrizes de aspectos

- SCAN e A ORB, **declarado**, folha 260: "The first aspect found is: 0 degrees of orb / <TRI> type of aspect / 28 minutes of orb". "It is read as "Sun - trine - Moon, with an orb of 0°28'."" Cada célula tem três linhas: graus de orbe, glifo, minutos de orbe.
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
