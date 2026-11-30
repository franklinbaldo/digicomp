---
type: Documento
title: "Especificação do DR-70: teclado"
description: "Tabela das teclas do DR-70 linha a linha com as duas legendas e a definição de cada uma, regra do SHIFT e teclas de legenda única, conforme o manual de 1978."
timestamp: 2026-11-29T23:30:00-04:00
estado: provisorio
---

# Teclado

Parte da [especificação operacional](README.md). Fonte: seção III do manual, folhas 60–63 (pp. III-01 a III-04), com complementos das seções II, V, VI e VII. Graus e convenções no [README](README.md).

## Regra do SHIFT

- **declarado**, folha 60 (p. III-01): a tecla que responde "is determined by the position of the Shift Key (lower left)"; SHIFT é "Shift/lock key: lights and locks in place when pressed down. Upper-case terms are then operational. See section V."
- **declarado**, folhas 70–71 (pp. V-01, V-02): "When locked in place, the shift key lights up." "The shift key will remain lighted until you press it again. Then the light will go out, and the key will return to its normal position." "Failure to shift as required is a common pitfall for newcomers to DR-70."
- **declarado**, folha 73 (p. V-04): "The clear key is the upper-case term of the C / CE key".
- **declarado**, folha 60 (p. III-01): a legenda **superior** de cada tecla é a de SHIFT aceso e a **inferior** a de SHIFT normal. "Most of DR-70's keys have both upper and lower case terms on them. The one DR-70 will respond to is determined by the position of the Shift Key (lower left)." e, na descrição da tecla, "Shift/lock key: lights and locks in place when pressed down. Upper-case terms are then operational." Conferido na imagem da folha em segunda leitura. As folhas 72–73 são coerentes: C, impresso acima de CE, é "upper-case", e esquecer o SHIFT faz a tecla do Sol entrar como o dígito 1.
- **declarado**, folha 71 (p. V-02): as teclas de legenda única "C1, C2, ENTER, RESET" "can be used when the shift key is in either position".
- Notação nas sequências, **declarado**, folha 100 (p. VII-11): "The normal shift position is indicated in key sequences by: [o]"; "The "shift lighted" position is indicated in key sequences by: [-*-]".

## Disposição

**declarado**, conferido em segunda leitura, folha 60 (p. III-01), lida a 300 dpi. O desenho tem cinco fileiras e dez colunas; a numeração c0 a c9 é do leitor, não do manual. A fileira 0 tem só sete células, de c3 a c9: `NATAL`/`HOUSE`, `PRIM`/`10`, `SEC`/`11`, `TERT`/`12`, `<SUN> RTN`/`JL DT`, `<MOO> RTN`/`ST`, `<SUN> ARC`/`DR DT`; c0 a c2 não têm caixa nessa fileira. As fileiras 1 a 4 têm dez posições. Na coluna c9 ficam `C`/`CE` (fileira 1), `C1` (fileira 2) e `C2` (fileira 3), cada uma célula de uma fileira só; `ENTER` é uma célula que ocupa c8 e c9 na fileira 4. A primeira leitura deixava em aberto se C1 e C2 eram células altas e numerava as colunas da fileira 0 de modo inconsistente. Folha 71 (p. V-02): "Keys with only a single term on them ( C1 , C2 , ENTER , RESET ) can be used when the shift key is in either position."

## Tabela de teclas

Legendas como impressas na tecla, superior / inferior. Definições **declaradas**, folha indicada; o grau da ligação superior = SHIFT aceso é o da regra acima.

### Fileira 0

| Legenda superior | Definição | Legenda inferior | Definição |
| --- | --- | --- | --- |
| `NATAL` | "Natal key: sets chart type to natal." (f. 61) | `HOUSE` | "House key: necessary prefix for house cusp calculations." (f. 61) |
| `PRIM` | "Primary directions key: sets chart type to primary directions." (f. 61) | `10` | "10: not a digit key. Prefixed by ZOD: means Capricorn. Prefixed by HOUSE: means tenth house cusp (M.C.)" (f. 61) |
| `SEC` | "Secondary progressions key: sets chart type to secondary progression." (f. 62) | `11` | "11: not a digit key. Prefixed by ZOD: means Aquarius. Prefixed by HOUSE: means eleventh house cusp." (f. 62) |
| `TERT` | "Tertiary progressions key: sets chart type to tertiary progressions." (f. 62) | `12` | "12: not a digit key. Prefixed by ZOD: means Pisces. Prefixed by HOUSE: means twelfth house cusp." (f. 62) |
| `<SUN> RTN` | "Solar return key: sets chart type to solar return." (f. 62) | `JL DT` | "Julian Date: used to enter or display Julian Dates." (f. 62) |
| `<MOO> RTN` | "Lunar return key: sets chart type to lunar return." (f. 63) | `ST` | "Sidereal time key: used to enter or display sidereal time." (f. 63) |
| `<SUN> ARC` | "Solar arc key: sets chart type to solar arc." (f. 63) | `DR DT` | "Derived-date key: displays actual date for which a derived chart is constructed. See section XII." (f. 63) |

### Fileira 1

| Legenda superior | Definição | Legenda inferior | Definição |
| --- | --- | --- | --- |
| `RESET` (única) | "Reset key: returns machine to cold-start values." (f. 60) | | |
| `A` | "A: user-definable key; see" (f. 60; a frase termina em "see", ver notas) | `ORB` | "Orb: user-definable orb setting for aspects, directions, etc." (f. 60) |
| `P LON` | "Planetary longitude key: sets planetary coordinate to zodiacal longitude." (f. 61) | `RECLL` | "Recall key: recalls user-defined information. See section V." (f. 61) |
| `TROP` | "Tropical key: sets zodiac type to Tropical." (f. 61) | `DATE` | "Date key: used to enter and recall user-selected dates." (f. 61) |
| `<SUN>` | "Sun key" (f. 61) | `1` | "1: used as house cusp or as arithmetical integer." (f. 61) |
| `<MOO>` | "Moon key" (f. 62) | `2` | "2: used as house cusp or arithmetical integer." (f. 62) |
| `<MER>` | "Mercury key" (f. 62) | `3` | "3: used as a house cusp or arithmetical integer." (f. 62) |
| `PART` | "Arabian parts key: computes Arabian parts." (f. 62) | sinal de divisão | "Division key: divides in decimal, 60-base and zodiacal number formats." (f. 62) |
| `*` | "Asterisk key: user-definable function key. See section XIII and appendix." (f. 63) | `ZOD` | "Zodiacal number format key: sets calculations to zodiacal number format (signs, degrees, minutes, seconds)." (f. 63) |
| `C` | "Clear key: blanks display; resumes background information (chart number, type, etc.) of last answer displayed. See section V." (f. 63) | `CE` | "Clear-entry key: clears number-display register only; background information most recently specified remains in effect." (f. 63) |

### Fileira 2

| Legenda superior | Definição | Legenda inferior | Definição |
| --- | --- | --- | --- |
| `LIST` | "List function: prints out changes in planet or house cusp positions for user-specified time increments. See section XIX." (f. 60) | `TABLE` | "Table function: prints data in tabular form. (XIX)" (f. 60) |
| `B` | "B: user-definable key; see" (f. 60) | `AYAN` | "Ayanamsha: user-definable ayanamsha for use in sidereal calculations. Cold-starts at 23°20'56"." (f. 60) |
| `P LAT` | "Planetary latitude key: sets planetary coordinate to planetary latitude." (f. 61) | `MEM` | "Memory function: stores user-defined information for later use in calculations." (f. 61) |
| `SIDL` | "Sidereal key: sets zodiac type to Sidereal." (f. 61) | `TIME` | "Time key: used to enter and recall user-selected times." (f. 61) |
| `<VEN>` | "Venus key" (f. 61) | `4` | "4: used as house cusp or as arithmetical integer." (f. 61) |
| `<MAR>` | "Mars key" (f. 62) | `5` | "5: used as house cusp or arithmetical integer." (f. 62) |
| `<JUP>` | "Jupiter key" (f. 62) | `6` | "6: used as a house cusp or arithmetical integer." (f. 62) |
| `MDPT` | "Midpoint key: calculates midpoints." (f. 63) | `X` | "Multiplication key: multiplies in decimal, 60-base and zodiacal number formats." (f. 63) |
| `C-D` | "Converse-direct key: used only with primary directions. See section XIII." (f. 63) | `60B` | "60-base key: sets calculations to 60-base number format (degrees/min/sec; hours/min/sec)" (f. 63) |
| `C1` (única) | "Chart one key: see section I, p. 06." (f. 63) | | |

### Fileira 3

| Legenda superior | Definição | Legenda inferior | Definição |
| --- | --- | --- | --- |
| `CHART` | "Chart function: prints out all basic data automatically. (XIX)" (f. 60) | `PRINT` | "Print function: prints out user-calculated data. (XIX)" (f. 60) |
| `C` | "C: user-definable key; see" (f. 60) | `90D` | "90-dial function: "mods" any zodiac or planetary coordinate system. See section XI." (f. 60) |
| `RA` | "Right ascension key: sets planetary coordinates to right ascension." (f. 61) | `NW` | "North/West key: appended to LAT, P LAT or DECL indicates north; appended to LONG indicates west." (f. 61) |
| `HELIO` | "Heliocentric key: sets zodiac type to Heliocentric." (f. 61) | `LAT` | "Latitude key: used to enter and recall terrestrial latitude." (f. 61) |
| `<SAT>` | "Saturn key" (f. 61) | `7` | "7: used as house cusp or as arithmetical integer." (f. 61) |
| `<URA>` | "Uranus key" (f. 62) | `8` | "8: used as house cusp or arithmetical integer." (f. 62) |
| `<NEP>` | "Neptune key" (f. 62) | `9` | "9: used as a house cusp or arithmetical integer." (f. 62) |
| `A ORB` | "Aspect-orb key: searches for major and minor aspects of a single planet or cusp within user-specified orb." (f. 63) | `-` | "Minus key: subtracts in decimal, 60-base and zodiacal number formats." (f. 63) |
| `SCAN` | "Scan function: performs high-speed search of entire chart pattern for major and minor aspects within user-specified orb. See section X." (f. 63) | `10B` | "Decimal number format key: sets calculations to decimal number format." (f. 63) |
| `C2` (única) | "Chart two key: see section I, p. 06." (f. 63) | | |

### Fileira 4

| Legenda superior | Definição | Legenda inferior | Definição |
| --- | --- | --- | --- |
| `SHIFT` (única) | ver regra acima (f. 60) | | |
| `D` | "D: user-definable key; see" (f. 60) | `DYF` | "Degree/year factor: user-definable "measure of time" for directions, progressions, etc." (f. 60) |
| `DECL` | "Declination key: sets planetary coordinate to declination." (f. 61) | `SE` | "South/East key: appended to LAT, P LAT or DECL indicates south; appended to LONG indicates east." (f. 61) |
| `INTVL` | "Interval key: user-definable time increment key. (See XIX)" (f. 61) | `LONG` | "Longitude key: used to enter and recall terrestrial longitude." (f. 61) |
| `CRD X` | "Coordinate exchange key: given either planetary longitude or right ascension and one other coordinate, calculates either of the other two coordinates." (f. 62) | `CHS` | "Change-sign key: (1) Changes sign of a number entered, i.e., +3 to -3 (2) Used for south and east in arithmetic involving latitude, longitude, declination." (f. 62) |
| `<PLU>` | "Pluto key" (f. 62) | `0` | "Zero: used as a digit in entries, calculations, etc." (f. 62; zero impresso cortado) |
| `<NNODE>` | "North lunar node key" (f. 62) | `.` | "Decimal point: sparates [sic] decimal fractions from integers; also used to separate "place values" for entered data." (f. 62) |
| `ASP` | "Aspect key: used to find the angle between two positions." (f. 63) | `+` | "Plus key: adds in decimal, 60-base and zodiacal number formats." (f. 63) |
| `ENTER` (única, duas posições) | "Enter key: doubles as calculate/request key; must be pressed to complete any operation. Exception: recall. See section V." (f. 63) | | |

## Notas sobre teclas

| Item | Grau | Folha |
| --- | --- | --- |
| A, B, C, D: cada definição termina em "see", sem nada depois na linha ou abaixo; o manual não diz o alvo. O mais próximo é a folha 74: "The formulas for defining these keys are introduced along with their applications later in the manual. (See index)". | o manual não diz; folha conferida em segunda leitura a 300 dpi | 60 (p. III-01), 74 |
| Sinal de divisão de `PART`: óbelo, traço horizontal com um ponto acima e um abaixo (÷); folha 62: "Division key: divides in decimal, 60-base and zodiacal number formats." A primeira leitura deixava o desenho incerto. | declarado, conferido em segunda leitura | 60, 62 |
| `A ORB` é uma tecla só, legenda `A ORB` sobre `-`: folha 63, "Aspect-orb key: searches for major and minor aspects of a single planet or cusp within user-specified orb."; folha 54, "DR-70's A ORB and SCAN functions". A leitura do prefácio admitia duas teclas, `[A]` e `[ORB]`. | declarado, conferido em segunda leitura | 54, 63 |
| Nodo: "refers to the north lunar node only; nodes of other planets can not be calculated by means of this key." | declarado | 99 (p. VII-10) |
| Teclas 10, 11, 12: "In this display format (decimal), use only digit keys 0 - 9. Do not use keys 10 11 or 12." | declarado | 65 (p. IV-02) |
| Teclas brancas e cinzentas: "use white keys 0-9; do not use grey keys 10-11-12" | declarado | 340 (p. AI-03) |
| Grafia da tecla de rechamada: `RECLL` na tecla (f. 60), na caixa da f. 61 e nas folhas 72–74; `RECL` nas sequências da folha 83 ("[ORB] [RECL]") e da folha 345 ("series # RECL"). | inconsistência do manual | 60–61, 72–74, 83, 345 |
| Grafia da tecla de casa: `HOUSE` no teclado (f. 60–61) e em "HOUSE 1 ENTER" (f. 78); `HSE` no apêndice, "TABLE HSE 1 ENTER" (f. 355, 357). | inconsistência do manual | 60–61, 78, 355, 357 |
| Teclas de hemisfério: são duas, `NW` e `SE`. Folha 61: "North/West key: appended to LAT, P LAT or DECL indicates north; appended to LONG indicates west." e "South/East key: appended to LAT, P LAT or DECL indicates south; appended to LONG indicates east." As caixas `N`, `S`, `W`, `E` das sequências e diagramas das folhas 96–97 são as mesmas teclas desenhadas pelo sentido; o texto diz "Coordinate-modifier keys NW and/or SE" (f. 96). O manual não diz numa frase que a caixa `N` é a tecla `NW`. | declarado, conferido em segunda leitura | 61, 96–97 |
| ENTER: "The keys leading up to the ENTER key tell DR-70 what you want it to do. The ENTER key says, "Do it now."" | declarado | 71 (p. V-02) |
| ENTER pedido de data derivada: "press DR DT ENTER (Do not use the RECLL key with DR DT)" | declarado | 71 (p. V-02) |
| RESET: "All user-defined information is erased." | declarado | 75 (p. V-06) |
| JL DT e ST: "*Note: Do not redefine these keys without first referring to section XII, pages 06-07." | declarado | 75 (p. V-06) |
| CE: "If you press a wrong digit key in making an entry, press CE and start the entry again." | declarado | 97 (p. VII-08) |
| C: "1: Blanks number-display 2: Restores background of last calculated answer." "*A Recall (see below) is not considered a calculation." | declarado | 72–73 (pp. V-03, V-04) |

## Rechamada

**declarado**, folha 73 (p. V-04): "Each of the following keys will display its current value when followed by RECLL": (1) `DATE` `TIME` `LONG` `LAT`; (2) `ORB` `AYAN` `90D` `DYF` `INTVL`; (3) `MEM`; (4) `JL DT` `ST`. Regra de correção, folhas 73–74: "Any of these keys can be redefined directly without use of the CE key to blank the display. Simply overwrite the current value. Exception: To correct an error in input not yet entered, 1. Blank the display with CE 2. Redefine the key." A mesma regra vale para ORB, AYAN, 90D, DYF, INTVL e MEM (folha 74). Proibição, folha 99 (p. VII-10): "Do not use recall key to display positions that have already been calculated. Repeat the sequence by which the calculation was performed."
