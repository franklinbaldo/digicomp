---
type: Documento
title: "Especificação do DR-70: entrada de dados"
description: "Entrada de número e tipo de carta, zodíaco, coordenada, data, hora com ajuste para GMT, latitude, longitude, modificadores de hemisfério e dial de casas, com os valores assumidos."
timestamp: 2026-11-29T23:30:00-04:00
estado: provisorio
---

# Entrada de dados

Parte da [especificação operacional](README.md). Fonte principal: seção VII, folhas 90–100 (pp. VII-01 a VII-11), com as seções II, III, VI e XV. Os valores de partida a frio estão reunidos em [estado ao ligar](estado-ao-ligar.md).

## Ordem dos passos

A seção VII numera dez passos: número da carta, tipo, zodíaco, coordenada, data, hora, latitude, longitude, cúspides, posições (folhas 90–99).

**declarado**, folha 97 (p. VII-08): "After Chart Number and Type have been specified or implied, the order of the remaining steps is flexible. Latitude can be entered first, date can be entered after longitude, etc. Also, within any step that involves number input (date, time, latitude, longitude), the term that defines the entry can be pressed anywhere before ENTER in the key sequence." Exemplo: "5 . 5 1 . 3 TIME 5 ENTER". "Any of these keys can be pressed more than once within a sequence ... Press it a dozen times if you like." Depois de ENTER, "the data is entered, and subsequent pressing of the DATE, TIME, etc., keys will refer to the next item of data."

**declarado**, folha 98 (p. VII-09): "Chart type, zodiac, coordinate, date, time, latitude and/or longitude can be changed at any stage of input or calculations. Positions will be re-calculated for the re-defined background information. Chart type can be changed without the loss of natal data already calculated. See section XII."

## Número da carta

- **declarado**, folha 90: "Press C1 or C2 as required." Padrão: Chart One.
- **declarado**, folha 53 (p. I-06): "Two natal charts can be temporarily stored in the DR-70. So long as the computer remains on, the data for both charts is operational." "Requests for its data are prefixed by the C1 (Chart One) key." "To get or use information pertaining to Chart Two, begin by pressing the C2 key."
- **declarado**, folha 90: "DR-70 handles four charts simultaneously through a classification according to chart number and type." Folha 48: "two natal, two derived".
- Endereçamento, **declarado**, conferido em segunda leitura, folha 53: "Directions or progressions of 'Chart One, Natal' are referred to as 'Chart One, Derived'. Directions or progressions of 'Chart Two, Natal' are referred to as 'Chart Two, Derived'." "'Derived' is further specified by the Chart Type (SEC, TERT, etc.)". As quatro cartas são C1 ou C2 combinado com NATAL ou um tipo derivado.
- O que acontece com uma terceira carta natal **o manual não diz** (folhas conferidas em segunda leitura: 48, 53, 90).
- **declarado**, folha 84 (p. VI-09): C2 com SHIFT em qualquer posição; "The C1 light goes out; the C2 light comes on."

## Tipo de carta

**declarado**, folha 90: "Press the key that indicates the chart type you want." Teclas `NATAL`, `PRIM`, `SEC`, `TERT`, `<SUN> RTN`, `<MOO> RTN`, `<SUN> ARC`, com SHIFT aceso pela regra do [teclado](teclado.md). Padrão: Natal. Definições em [funções](funcoes.md).

## Zodíaco

**declarado**, folha 91 (p. VII-02): "Select zodiac type in this step by pressing TROP SIDL or HELIO as required." "If no zodiac type is specified from cold-start, Tropical will be used."

## Coordenada

**declarado**, folha 91: `P LON`, `P LAT`, `RA` ou `DECL`. "Only one of these coordinates can be displayed at one time." "If no coordinate is specified, planetary longitude will be used." "DR-70 will display positions according to the user-indicated coordinate for that chart (number and type) until otherwise directed by the user." Detalhes em [coordenadas e formatos](coordenadas-e-formatos.md).

## Data

| Regra | Grau | Folha |
| --- | --- | --- |
| "Month / Day / Year in full". "DR-70 separates month, day and year with a decimal point. The year must be entered in full." | declarado | 92 (p. VII-03) |
| Sequência: `[o] [DATE] [8] [.] [7] [.] [1] [8] [6] [0] [ENTER]` para 7 de agosto de 1860; display `8.7.1860`, depois `⌐8 . 7 . 1 8 6 0`. | declarado | 76–77, 92 |
| Mês e dia sem zero à esquerda nos exemplos de entrada. | inferido dos exemplos | 76, 82, 85 |
| Datas antes de Cristo: "(For B.C. dates, a minus sign is used.)", dito só do display. Qual tecla dá o sinal e em que ponto da sequência de data **o manual não diz** (folhas conferidas em segunda leitura: 60, 62, 65, 91, 92; as folhas 93–95 não foram conferidas para esta pergunta). | declarado o display; entrada não declarada | 65 (p. IV-02) |
| A primeira caixa da sequência na folha 92 é o ícone de SHIFT normal, anel aberto, e não um glifo. Legenda da folha 100: "The normal shift position is indicated in key sequences by: [o]". A primeira leitura a dava como pouco legível. | declarado, conferido em segunda leitura a 600 dpi | 92, 100 |

## Hora

**declarado**, folha 92: requisitos "24-hour clock / GMT of birth"; legenda "(hrs.) (min.) (sec.)". Entrada horas.minutos.segundos com pontos: `[o] [TIME] [5] [.] [5] [1] [.] [3] [5] [ENTER]`, display `5.51.35` (folhas 77, 95).

**declarado**, folha 92: "The normal conversion of clock time to true local time at the place of birth is not required on DR-70. Sidereal time and longitude corrections are handled internally. Only two simple adjustments of clock time are required."

### Relógio de 24 horas

**declarado**, folha 93 (p. VII-04): "A.M. times are converted to the 24-hour clock by simply dropping the A.M. notation: the numbers remain the same." "P.M. times are converted ... by adding twelve hours to their number value, then dropping the P.M. notation." "Clock times from midnight to 1:00 A.M. are read on the 24-hour clock as 0: hours plus 'n' minutes. Example: 12:17 A.M. is read as 0:17." "Clock times from noon to 1:00 P.M. require no numerical adjustment. Example: 12:17 P.M. is read as 12:17."

### Ajuste para GMT

| Regra | Grau | Folha |
| --- | --- | --- |
| Fuso: "simply add or subtract the number of hours that correspond to the number of time zones that the birthplace is distant from Greenwich. Use whole numbers only.*" Oeste soma, leste subtrai. | declarado | 93 |
| Exceção: "*Exception: For India, subtract 5 1/2 hours." | declarado | 93 |
| Horário de verão, forma 1: "Subtract one hour from clock time when Daylight Savings Time is in effect." (f. 94, p. VII-05); resumo para nascimentos a oeste: "clock time adjusted to 24-hour clock / + time zones from Greenwich / - one hour when DST in effect" (f. 94). | inconsistência do manual | 94 |
| Horário de verão, forma 2: resumo para nascimentos a leste, "clock time adjusted to 24-hour clock / - time zones from Greenwich / + one hour if DST in effect" (f. 94); a mesma soma aparece no primer, "+ Any special 'Savings-Time' that may be in effect" (f. 9). | inconsistência do manual | 94, 9 |
| Referência cruzada: a folha 94 imprime "Exception: Midnight-1 A.M. and Noon-1 P.M. See Note, p. CC:04." Lida "CC:04", letras CC, dois-pontos, 04. Não existe página com esse rótulo; a nota de mesmo conteúdo está na folha 93 (p. VII-04), "*Note: Clock times from midnight to 1:00 A.M. ...". O manual não diz que a referência é VII-04. | declarado o texto, conferido em segunda leitura | 94, 93 |
| Nova York 10:17 A.M.: 10:17 + 0:00 = 10:17; + 5:00 (cinco fusos a oeste) = 15:17; - 0:00 (sem horário de verão) = 15:17 "ready to ENTER". | declarado | 94 |
| Leningrado 3:17 A.M., mesmo instante: dois fusos a leste, 1:17. | declarado | 93 |
| Alan Leo: 5:51.35 sem ajuste; "Alan Leo's birth time is a rare case: it requires no adjustment." "The vast majority of birth times require adjustments." | declarado | 77, 94 |
| Hora de trânsito digitada com dois grupos, `[TIME] [1] [2] [.] [0] [0] [ENTER]`, "GMT Noon", sem display mostrado. Regra para hora sem segundos: **o manual não diz** (folhas conferidas em segunda leitura: 77, 85, 93–96, 99); o único dado é `. 4 3` exibido como `0.43` (f. 95). | declarado o exemplo | 85 (p. VI-10), 95 |

O ajuste de horário de verão, nas duas formas, é instrução ao operador para preparar a hora GMT antes de digitá-la, não comportamento da máquina: o aparelho recebe a hora já ajustada (folha 92: "Only two simple adjustments of clock time are required.").

### Mais ou menos doze

**declarado**, folha 95 (p. VII-06): "Corrections of clock time to GMT frequently involve a change of effective chart-date. DR-70's Plus-or-Minus Twelve feature allows you to keep the date already entered." "DR-70 is programmed to accept times that fall within a range of plus-or-minus twelve hours allotted to any given date. Times from -12:00 to +36:00 can be entered." "The CHS (change-sign) key is used in entering minus times." "Plus-or-Minus Twelve refers to the forty-eight-hour range of times that DR-70 will accept."

Exemplo, folha 95: Leningrado 1:17 A.M.; 1:17 + 0:00 = 1:17; "- 2:00 (two time zones east)"; "- :43 (subtract in 60-base)"; "Normally, you would call this time either 11:17 P.M. or 23:17 of the previous date." Teclas `TIME . 4 3 CHS ENTER`; display `-  ⌐ 0.43`, "is displayed as the completed time-entry". **declarado**, conferido em segunda leitura a 300 dpi: da esquerda para a direita, o sinal de menos, a marca de aceite elevada e `0.43`; no exemplo positivo acima, a marca fica na extrema esquerda, antes do 5.

## Latitude

| Regra | Grau | Folha |
| --- | --- | --- |
| "Latitude of birthplace must be entered." Requisitos "latitude of birth / north or south". | declarado | 96 (p. VII-07) |
| Formato graus.minutos.segundos, legenda "(d./m./sec.)"; faixa "degrees/minutes/seconds (0-90) north or south of the equator." | declarado | 96, 190 (p. XV-01) |
| Sequência: `[o] [LAT] [5] [1] [.] [2] [9] [.] [3] [0] [N] [ENTER]`; display `⌐51.29.30` com `-N-`. | declarado | 96 |
| "DR-70 cold-starts to north latitude: if no coordinate modifier is included in the latitude entry, north will be used." | declarado | 96 |

## Longitude

| Regra | Grau | Folha |
| --- | --- | --- |
| "Longitude of birth must be entered." Requisitos "longitude of birth / west or east". | declarado | 96–97 |
| Faixa "degrees/minutes/seconds (0-180) east or west of the Greenwich Meridian." | declarado | 190 |
| Sequência: `[o] [LONG] [0] [.] [0] [.] [3] [0] [W] [ENTER]`; display `⌐0.0.30` com `-W -`. | declarado | 97 |
| "DR-70 cold-starts to west longitude: if no coordinate-modifier is included in the longitude entry, west will be used." | declarado | 97 |

Latitude e longitude podem ser dispensadas: "Latitude and longitude entries are not required. House cusps are not a matter of concern." para trânsitos (folha 85, **declarado**). Para cartas derivadas, **declarado**, conferido em segunda leitura, folha 100 (p. VII-11): "Note: Time, latitude, and longitude entries are not required for many of the "derived" charts. See section XII." O manual diz "many", não todas; a seção XII não foi lida.

## Modificadores de hemisfério

- **declarado**, folha 190 (p. XV-01): "These keys are "coordinate modifiers". When applied to latitude, planetary latitude or declination, NW reads as "north" and SE reads as "south". The same keys, when applied in a longitude (terrestrial only) sequence, read "west" and "east", respectively. They are not required when planetary longitude or right ascension is in use."
- **declarado**, folha 191 (p. XV-02): "DR-70 cold-starts to NW. Unless otherwise directed by the user, DR-70 will use "north" for LAT, P LAT, and DECL; it will use "west" for LONG."
- **declarado**, folha 57 (p. II-02): "*If latitude is not specified as either north or south, DR-70 will assume that north latitude is meant. If longitude is not specified as east or west, DR-70 will assume that the longitude is west."
- **declarado**, folha 77 (p. VI-02): "If the latitude of birth is south, coordinate-modifier key SE must be included in the latitude entry." O mesmo para longitude leste.
- Posição do modificador, **declarado** como exemplo, conferido em segunda leitura: nos dois exemplos ele vem depois dos dígitos e antes de ENTER, `LAT 5 1 . 2 9 . 3 0 N ENTER` (f. 96) e `LONG 0 . 0 . 3 0 W ENTER` (f. 97). A regra geral da folha 97 trata de "the term that defines the entry can be pressed anywhere before ENTER" e não nomeia o modificador; se ele pode vir em outra posição o manual não diz.
- **declarado**, conferido em segunda leitura: são dois mecanismos, conforme o contexto. Na entrada de latitude e longitude o sul e o leste usam `SE` (f. 77, 190). Na troca de coordenadas, folha 195 (p. XV-06): "1) A minus sign (-) is used to indicate south declination. The S light will not be lighted." e "3) If the "given" latitude or declination is south, the CHS (change-sign) key must be used." A tecla `CHS` serve "for south and east in arithmetic involving latitude, longitude, declination" (f. 62). O manual não concilia a folha 190, que aplica `SE` também à declinação, com a folha 195; ver [coordenadas e formatos](coordenadas-e-formatos.md).

## Dial de casas

**declarado**, folha 98 (p. VII-09): o dial é um seletor rotativo, "(above the left-hand side of the keyboard)" (folha 78), com posições de cima para baixo "PLACIDus, DALTON, KOCH, PORPHyry, REGIOmontanus, MERIDian, CAMPanus"; o segundo desenho rotula `PLACID`, `DALTON`, `KOCH`, `PORPH`, `REGIO`, `MERID`, `CAMP`. Exemplo um: "The dial will generate houses according to the system of Regiomontanus." Exemplo dois: "The dial is set to generate houses according to Placidus." **declarado**, conferido em segunda leitura a 300 dpi: no exemplo um o ponteiro aponta para a direita e um pouco para baixo, entre as marcas de PORPHyry e REGIOmontanus, mais perto de REGIOmontanus, e a legenda decide por Regiomontanus; no exemplo dois aponta para cima e à direita, para PLACID/DALTON. A primeira leitura punha o ponteiro do exemplo um entre KOCH e PORPH/REGIO.

Nomes, **declarado**, conferido em segunda leitura: o dial tem nomes longos com maiúsculas marcando a abreviação (exemplo um) e as formas curtas `PLACID`, `DALTON`, `KOCH`, `PORPH`, `REGIO`, `MERID`, `CAMP` (exemplo dois, f. 98; "Turn the house dial ... to PLACID.", f. 78). O cabeçalho da impressora usa outro conjunto, `PLAC`, `PORP`, `MER` (f. 256; ver [impressora](impressora.md)). São dois conjuntos de rótulos, ambos impressos.

Cálculo de casas, folhas 78, 98–100: `[o] [HOUSE] [1] [ENTER]` dá o Ascendente; ENTER sozinho avança de 2 a 12, cada cúspide precedida do número. "Houses are calculated with the shift key in the normal (unlighted) position." `10`, `11` e `12` "are used for requesting tenth, eleventh, and twelfth house cusps" (folha 99). A posição `PORPH` pode virar casas iguais pela série `*47` ([funções estrela](funcoes-estrela.md)).

## Posições planetárias

**declarado**, folhas 99–100: com SHIFT aceso, `[-*-] [<SUN>] [ENTER]`; "Substitute the appropriate planet ( <MOO> - <NNODE> ) for <SUN> above." (conferido em segunda leitura; o intervalo começa na Lua porque substitui a tecla do Sol) "Planets are calculated with the shift key in the lighted position." "Note that the Moon's north node is included in DR-70's planet series." O nodo sul "included by implication: it is always opposite". Sequência de autoentrada depois do Sol: Lua, depois "Mercury, Venus, Mars, Jupiter, Saturn, Uranus, Neptune, Pluto, Dragon's Head" (folhas 78–79).
