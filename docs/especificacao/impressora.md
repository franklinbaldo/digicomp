---
type: Documento
title: "Especificação do DR-70: impressora"
description: "Gramática do cabeçalho, rótulos de campo, leiaute numérico, formato de data e as funções CHART, TABLE, PRINT e LIST da impressora do DR-70, conforme o manual de 1978."
timestamp: 2026-11-29T23:30:00-04:00
estado: provisorio
---

# Impressora

Parte da [especificação operacional](README.md). Fonte: seção 3 da leitura do capítulo XIX (folhas 234–298, pp. XIX-01 a XIX-65, folha = 233 + n), a leitura de formatos numéricos e o apêndice I. O achado sobre o último token está também em [Manual de 1978: o último token do cabeçalho](../manual-1978-token-de-formato.md). "Fac-símile" é reprodução da fita de papel; "tipografado" é texto do próprio manual. O leiaute do corpo da impressão está em [leiaute da impressão](impressora-leiaute.md).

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

- **declarado**, folha 259 (p. XIX-26): "C1 NATAL tells you that the table is of data from "Chart One, Natal." TROP means that this chart is in a Tropical zodiac. P LONG means that the coordinate in use is Planetary Longitude (zodiacal degrees). PLAC means that the cusps of C1 Natal are calculated according to Placidus." **inconsistência do manual** na grafia: a tabela de notação (f. 256) e os fac-símiles trazem `P.LONG` (f. 242, 253, 259, 262, 265); o texto tipografado escreve "P LONG means that the coordinate in use is Planetary Longitude" (f. 259) e "P LON" (f. 257, "with P LON as a coordinate"; f. 265, "coordinate = P LON").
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

- **incerto**, ponto de `P.LONG` nos fac-símiles, segunda leitura a 400–600 dpi: normal nas folhas 242, 249, 265, 272, 296, 298 e 356; baixo e visível na 253; fraco na linha de base na 262 e no cabeçalho esquerdo da 281; ausente na 244 (talvez falha de impressão); marca pequena abaixo da linha com cauda, como vírgula, no cabeçalho direito da 281 e na 293. Não se pode mostrar que o manual imprime vírgula de fato.
- Retornos, **declarado**, conferido em segunda leitura a 400 dpi: a tabela da folha 256 dá "Solar Return ... <SUN>RTN", "Lunar Return ... <MOO> RTN", "Solar Arc ... <SUN>ARC"; as teclas e os cabeçalhos da folha 253 trazem `C1 <MOO>RTN TROP P.LONG PLAC` e `C1 <SUN>RTN TROP P.LONG PLAC`. Não há "RTN" sem glifo; a leitura de formatos o transcrevia assim.
- Nas impressões só aparecem `PLAC` e, no apêndice, `PORP` (folhas 355–358). `DALTON`, `KOCH`, `REGIO`, `MER` e `CAMP` só estão na tabela tipografada. O dial chama as posições `PLACID`, `MERID`, `PORPH` (f. 98): são dois conjuntos de rótulos, ambos impressos, conferidos em segunda leitura (ver [entrada de dados](entrada-de-dados.md#dial-de-casas)).

### Campos acrescentados

- Direções primárias: `C1 PRIM TROP DIR P.LONG PLAC 10B` (folha 272, p. XIX-39, fac-símile). O que significa `DIR` e se existe `CONV` no cabeçalho **o manual não diz** nas folhas 271–272, conferidas em segunda leitura; a folha 271 remete à seção XIII, não pesquisada. A luz DIR/CONV do display é declarada na folha 68.
- Quando o primeiro operando não é o planeta selecionado, a linha 1 termina com ele: `C1 SEC TROP P.LONG PLAC 10B <SUN>` (folhas 243, 292).

### Último token

- **declarado** como fac-símile, conferido em segunda leitura: o token se lê `10B`, não `108`. Na folha 242, a 400 dpi ampliada oito vezes, o último caractere foi comparado com o 0, o 8 e o B da mesma página: o 0 é oval cortado por uma diagonal; o 8 tem dois laços arredondados e simétricos; o último caractere do token não tem diagonal, tem haste vertical à esquerda com cantos retos, barra média plana e duas bossas à direita, como o B de "ORB" duas linhas abaixo. A tecla tipografada da folha 272 traz "10B" com B claro. Nas folhas 244, 257–259, 261, 262, 265, 281, 286 e 293 a forma é compatível com B em fidelidade menor. A primeira leitura deixava `10B` ou `108` em aberto.
- **declarado** como fac-símile, conferido em segunda leitura a 400 dpi: os cabeçalhos de CHART não têm token. Folha 298: `C1 NATAL TROP P.LONG PLAC`; folha 356: `C1 NATAL TROP P.LONG PORP`; também 249, 253 e 296. As linhas terminam limpas, com espaço livre à direita e sem resto de glifo. Os cabeçalhos de TABLE, LIST e PRINT têm o token (folhas 242, 257, 258, 281, 353, 355, 357).
- Valores observados: `10B` na maioria; `ZOD` só nas folhas 353 (p. AI-16) e 358 (p. AI-21). `60B` não aparece em nenhuma impressão.
- **declarado**, conferido em segunda leitura, folha 265 (p. XIX-32): a tabela de legenda "Alan Leo / Natal Midpoints / (Zodiac format)" imprime `C1 NATAL TROP P.LONG PLAC 10B`, e a sua sequência, "(shift normal) [TABLE] (shift lighted) [C1] [NATAL] [<SUN>] [MDPT] [<MOO>] [ENTER]", não tem tecla `ZOD`. O mesmo `10B` sai sob "Degree-minute format" (f. 262) e "SCAN format" (f. 259): o token não acompanha a legenda de formato da tabela. A segunda linha imprime `MID PT`, não `MDPT`.
- As duas impressões que terminam em `ZOD` seguem um aperto da tecla `ZOD`: na folha 353, `[PRINT] [1] [.] [9] [ZOD] [X] [<SUN>] [ENTER]`; na folha 358, o passo 5 entra `MEM` com `ZOD`. As tabelas das folhas 355 e 357, antes de qualquer `ZOD`, saem com `10B`.
- **declarado**, folha 194 (p. XV-05): "DR-70 remains in the last-specified number format until a new number format is specified."
- **inferido**: o token é o formato numérico ativo no momento da impressão. Nenhuma página o afirma (folhas conferidas em segunda leitura: 256, 259, 307, 332–358); a folha 259 explica `C1 NATAL`, `TROP`, `P LONG` e `PLAC` e para aí; `60B` nunca foi visto impresso. A folha 307 (p. XX-08) promete: "A full explanation of TRANSIT SEARCH headers will be given in Part VI of this section." A Part VI existe, "VI. Special Considerations" a partir da folha 334, e o seu resumo "D. Summary Of Printer Notation In TRANSIT SEARCH" está na folha 336 (p. XX-37); a folha 337 está em branco. O resumo trata de LIST, INTVL e das séries `*10`, `*11`, `*12`, `*20`, e diz "2. General key sequences will appear as in any table headers (see section XIX)."; não explica o token. A primeira leitura dizia que a Part VI não existia nas folhas 332–336.

## Cabeçalho, linhas seguintes

| Linha | Forma | Grau e folha |
| --- | --- | --- |
| TABLE, linha 2 | eco da operação: `<SUN> SCAN <MOO>`, `<SUN> SCAN C1 <SUN>`, `<SUN> SCAN C1 SEC <SUN>`, `<SUN> ASP <MOO>`, `<MOO> A-ORB <SUN>`, `<SUN> MID PT <MOO>`, `<SUN> PART <MOO> PART H01`, `PART NATAL <SUN> PART NATAL H01`; ou um corpo ou cúspide (`<SUN>`, `H01`) | fac-símiles do capítulo XIX |
| SCAN e A ORB, linha 3 | `ORB 10°00' 10.01 11.11`: "The first two terms identify the orb in use." "The second two terms identify the aspects DR-70 will search for in the SCAN" | declarado, folha 260 (p. XIX-27) |
| CHART, linha 2 | `DATE   8.7.1860 GMT     5.51.35` | fac-símile, folha 240 |
| CHART, linha 3 | `LAT   51°29'30"N  LONG    0°00'30"W`; segundos nulos omitidos: `42°15'N`, `71°07'W` | fac-símiles, folhas 240, 296–298 |
| CHART, linha 4 | posição do Sol `14<LEO>52 45`; chamada "Sun's position to seconds of arc" | declarado, folha 248 (p. XIX-15) |
| Carta derivada | acrescenta `DRDT 09.11.1860    5:48!42'`. **incerto**: a segunda leitura, a 400 e 600 dpi, vê separadores como dois-pontos, o segundo com o ponto de baixo em forma de vírgula, e apóstrofo reto depois de 42; não são os pontos de `5.51.35` da linha de cima nem há sinal de grau. Afasta `5.48.42` e `5°48'42"`; o mais próximo é `5:48:42'`, sem decisão | fac-símile, folha 249 |
| LIST, pré-cabeçalho | `C<n> <TIPO> DRDT MM.DD.YYYY      HH.MM` antes de cada item. Folha 286: `C1 NATAL DRDT 03.01.1979 ST   20.00` e `... ST   20°45'`. A hora `20°45'` é **declarada**, conferida em segunda leitura: a marca depois de 20 é o mesmo bloco elevado do sinal de grau em `71°07'W` (f. 298), e o texto diz "The next header is for 20°45' GMT = 12:45 P.M. PST.". O que significa `ST` **o manual não diz** na folha 286 | fac-símiles |

- **declarado**, folha 250 (p. XIX-17): "DR DT means "derived date", i.e., the "as if" birthday for which the chart is actually cast. Refer to p. XII-06. The next number is the GMT for which the derived chart is cast." "only two terms have changed from the header of the natal chart ... the date and the 'Chart Type' ... All other data was "carried over" from the natal chart."
- Espaçamento entre campos estimado em ±1 espaço (seção 5 da leitura do XIX, item 39).

Datas, horas, leiaute numérico, sufixos de movimento, carta em caixa, matrizes e exemplos de PRINT e LIST estão em [leiaute da impressão](impressora-leiaute.md).
