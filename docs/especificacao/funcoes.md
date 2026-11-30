---
type: Documento
title: "Especificação do DR-70: tipos de carta, zodíacos, casas, aspectos, SCAN e 90-dial"
description: "Os sete tipos de carta, três zodíacos, sete sistemas de casas, a tabela dos onze aspectos com graus e códigos, orbes, SCAN, A ORB, ASP e 90-dial, conforme o manual de 1978."
timestamp: 2026-11-29T23:30:00-04:00
estado: provisorio
---

# Funções

Parte da [especificação operacional](README.md). Coordenadas, CRD X e formatos numéricos estão em [coordenadas e formatos](coordenadas-e-formatos.md). Fonte principal: seção I, folhas 48–54 (pp. I-01 a I-07), e seções VI, X e XI.

## Visão geral

**declarado**, folha 48 (p. I-01): "seven kinds of charts (called 'Chart Types')", "in three zodiac types", "with houses in terms of seven systems"; o aparelho "allows you to simultaneously operate on four charts (two natal, two derived) through a chart classification according to 'Number' and 'Type'." Técnicas de análise: aspectos e orbes, pontos médios, partes arábicas, funções cosmobiológicas, harmônicos, comparação de cartas, paralelos. Outras: operações matemáticas e troca de coordenadas.

## Tipos de carta

| Tipo | Regra do manual | Folha |
| --- | --- | --- |
| Natal | Horóscopo da hora e lugar do nascimento, pode ser horário; "All the derived charts refer to and are developed from the natal chart." Luz NATAL: "also used for horary and transits". | 49 (p. I-02), 68 |
| Primary directions | "complex and will be discussed in section XIII" | 49 |
| Secondary | "Each day after birth is related to a corresponding year of life. The positions of the planets ten days after the birthday, for example, define the secondary chart for the tenth year." | 49 |
| Tertiary | "Once each month the transiting Sun and Moon form the same angle that was between them at birth... Each recurrence of the natal Sun-Moon angle is corresponded to a year of life. Note that the angle must be the same with respect to whether the Moon is approaching or separating from the Sun. For 'n' years, take the 'nth' time that the transiting Sun and Moon form the same angle as is between them in the natal chart." | 49 |
| Solar return | Calculada a cada ano para o momento em que o Sol em trânsito volta à posição natal, para a localidade do nativo. | 50 (p. I-03) |
| Lunar return | Mensal; "During the first year of life, for example, approximately thirteen of these charts can be drawn." | 50 |
| Solar arc | "(1) The Sun's position for Secondary progression (2) The Natal Sun (3) Subtract the two (4) Add this difference to all the natal planets." | 50 |

Notas:

- **declarado**, conferido em segunda leitura, folha 49 (p. I-02): "(For dates other than the birthday, the tertiary chart is constructed with reference to the recurrence of the natal angle that affects the date in question.)"
- **declarado**, folha 82 (p. VI-07): "Steps two through five of the natal chart construction need not be repeated. Unless otherwise directed by the user, DR-70 will use the same time, latitude and longitude as was entered for the natal chart."
- **declarado**, folha 85 (p. VI-10): trânsitos são cartas NATAL em C2 e "may be calculated without actually displaying the positions of the transiting planets."
- Data derivada: `DR DT ENTER` mostra "the date for which a chart is actually calculated" (folha 71).

## Zodíacos

| Zodíaco | Regra do manual | Folha |
| --- | --- | --- |
| Tropical | Doze signos iguais de 30°; "0 deg Aries ... position occupied by the Sun at the familiar vernal equinox." | 50 |
| Sidereal | "The Sidereal year is just over twenty minutes longer than the Tropical year... 0 deg Aries of the Tropical system lags behind 0 deg Aries in the Sidereal system by approximately 50.26 seconds per calendar year." "DR-70 has a user-definable Ayanamsha. It cold-starts to Stahl's Ayanamsha of 23 deg 20' 56"." | 51 (p. I-04) |
| Heliocentric | "DR-70 uses the heliocentric-tropical zodiac." "Heliocentric coordinates in DR-70 are always presented in the tropical system only." Para heliocêntrico sideral: "subtracting precessed Ayanamsha from the heliocentric longitudes obtained from DR-70. See page XVI-25." | 52 (p. I-05) |

**declarado**, conferido em segunda leitura a 300 dpi, folha 50: a eclíptica "presently makes an angle of 23°26' to the equator of the earth". Na folha 51, "approximately 50.26 seconds per calendar year". "Positions can be calculated in planetary latitude, right ascension and declination as well -- see Section XV."

## Sistemas de casas

Ordem da folha 48 e do dial (folha 98): Placidus, Dalton, Koch, Porphyry, Regiomontanus, Meridian, Campanus.

- **declarado**, folha 52: Placidus e Dalton têm "same Ascendant and Midheaven" e diferem nas cúspides intermediárias, mais com a latitude. DALTON usa "approximation method" das "Dalton's Tables of Houses"; PLACID "uses a more accurate method... Answers in PLACID come back more slowly than the answers for DALTON."
- **declarado**, folha 52: "With the exception of Meridian (also called Zariel), each of the remaining house systems on DR-70 is latitude-dependent. Each uses the Ascendant ... as its first-house cusp." A primeira cúspide do Meridian "is calculated differently". Remete a Dona Marie Lorenz, "Tools of Astrology: Houses".
- Limites de latitude em [precisão e limites](precisao-e-limites.md).
- Casas iguais: posição `PORPH` com a série `*47` em `47.01` ([funções estrela](funcoes-estrela.md)).

## Aspectos

**declarado**, folha 53 (p. I-06): ASP "displays the simple angle between two points in degrees and minutes." Tabela de aspectos da folha 53 e códigos da tabela de onze aspectos da folha 346 (p. AI-09):

| Código | Aspecto | Graus | Classe (f. 53) | Glifo (desenho) |
| --- | --- | --- | --- | --- |
| 01 | Conjunction | 0 | maior | círculo com traço |
| 02 | Opposition | 180 | maior | glifo de oposição |
| 03 | Square | 90 | maior | quadrado aberto |
| 04 | Trine | 120 | maior | triângulo |
| 05 | Sextile | 60 | maior | estrela de seis pontas |
| 06 | Quintile | 72 | menor | letra semelhante a `Q` com cauda pequena |
| 07 | Septile | 51°26' | menor | `S` atravessado por traço vertical, semelhante a `$` |
| 08 | Quincunx | 150 | menor | V invertido com barra no alto |
| 09 | Semi-sextile | 30 | menor | V com barra embaixo |
| 10 | Semi-square | 45 | menor | ângulo agudo |
| 11 | Sesquiquadrate | 135 | menor | quadrado pequeno com cauda curta pendendo da base |

- Nomes, graus e códigos **declarados**. Desenho de quintil, septil, quincunce e sesquiquadratura **declarado** como desenho, conferido em segunda leitura a 400–500 dpi nas folhas 53 e 346, com as mesmas formas nas duas; a sesquiquadratura é pequena e de baixo contraste e não se resolve além de quadrado com cauda. A primeira leitura descrevia a sesquiquadratura como semelhante a `Q` com barra. Os demais glifos seguem a primeira leitura. Septile vem como "51°26'", sem mais dígitos.
- Ordem de busca, **declarado**, folha 53: "DR-70 searches for aspects in this order. Displaying the first one found within the required orb. Thus if ORB is set to 10 deg, a 40 deg aspect will be picked up as a 10 deg semi-sextile, not a 5 deg semi-square. (See Appendix, p.09)". Folha 346: "The search begins with conjunctions and ends with sesquiquadrates."
- **declarado**, folha 54: "When one of these aspects is found, DR-70's A ORB and SCAN functions display both the kind of aspect and its orb plus-or-minus from exact."
- **declarado**, folha 80: no display, o tipo de aspecto aparece pelos graus: "30 = semi-sextile, 45 = semi-square, 60 = sextile, 0 = conjunction, 120 = trine".
- Busca seletiva pelas séries `*10` e `*11` em [funções estrela](funcoes-estrela.md).

## Orbes

- **declarado**, folha 53: "A user-definable orb setting determines the orb (arc plus-or-minus from exact) these aspects will be allowed." Partida a frio 10° (folha 58).
- **declarado**, folha 83 (p. VI-08): `[ORB] [1] [ENTER]`; `[ORB] [RECL]` mostra `1.00`. "This orb may be set to any number from 0-360°."
- **declarado**, folha 127 (p. X-02): "Within a specified orb, DR-70 emphasizes major aspects over minor ones. To search for minor aspects, set orb to one or two degrees."
- **declarado**, folhas 347, 349: `[ORB] [7] [ENTER]` para 7°; `[ORB] [1] [.] [3] [0] [ENTER]` para "1 1/2 degrees", impresso `1°30'`.
- Um orbe único vale para todos os aspectos: **inferido**. O manual não o diz (folhas conferidas em segunda leitura: 259–262). A folha 260 fala do orbe no singular, "The first two terms identify the orb in use. It is the "cold-start" orb setting of 10 degrees.", e os cabeçalhos das folhas 259 e 262 trazem um só `ORB 10°00'`; nenhuma página mostra orbe por aspecto.

## SCAN

| Regra | Folha |
| --- | --- |
| "The SCAN function searches the entire chart pattern for major and minor aspects within a specified orb." | 126 (p. X-01) |
| Busca "in the same order as is listed for the A ORB function on page    07 of section VIII". Conferido em segunda leitura a 300 dpi: antes de "07" há um espaço largo, sem tinta; o manual imprime só "07". | 126 |
| "It displays them in the +/- / aspect / orb format only. The degree/minute format is never used; aspects other than those listed as major and minor are ignored." | 126 |
| Percorre "the appropriate Triangle, Square or Rectangle as required by the operands". | 126 |
| "When the function has searched out all the aspects within the orb (for instance, one degree), "End" will appear on the display." | 126 |
| Fórmula: "1) Set ORB 2) PLANET OR HOUSE# SCAN PLANET OR HOUSE# ENTER" | 127 |
| Planeta contra casa: "not recommended unless you are working with a printer. See section XIX. If working without a printer, use A ORB: see page IX-10." | 128 (p. X-03) |
| Entre duas cartas: "It will stop only when it finds an aspect within the specified orb." | 83 |
| Ponto médio: `[ZOD] [SCAN] [<SUN>] [ENTER]` depois de `[<SUN>] [MDPT] [<MOO>] [ENTER]`; "If DR-70 displays a slightly different answer for the second time through the Line, go by the first answer." Conferido em segunda leitura; o manual não dá causa nem tamanho da diferença, só a instrução. Exemplos: `-60 0.14`, `-60 0.13`, `-60 5.04`. | 128 |

Exemplo **declarado**, folha 127: `[<SUN>] [SCAN] [<MOO>] [ENTER]` com orbe de partida a frio dá `- 120 0.28`, depois `0 5.28` (Sol-Mercúrio), depois `- 30 3.28` (Sol-Vênus), até "End". Ver as inconsistências abaixo.

## A ORB e ASP

- **declarado**, conferido em segunda leitura, folha 102 (p. VIII-01): "There are three methods of calculating aspects on DR-70. Each method requires the use of a different function-key. At present, we will discuss the simplest of the three methods: the ASPect function." "*Note: A ORB and SCAN functions provide much faster methods of getting major and minor aspects." As "three aspect functions" da folha 80 são ASP, A ORB e SCAN.

- **declarado**, folha 126: A ORB "stops once it has considered the aspects of the particular planet or cusp used as first operand; the second operand is cycled once through the appropriate (planet or house) Line; the first operand is not cycled".
- **declarado**, folha 63: ASP "used to find the angle between two positions"; com a impressora, "The ASP function prints out all aspects in degrees and minutes." (folha 263, p. XIX-30).
- **declarado**, folha 264 (p. XIX-31): "When used with the printer, the A ORB function never uses the degree-minute format."

## 90-dial

| Regra | Folha |
| --- | --- |
| "Cosmobiological functions are executed by means of DR-70's 90-dial key." | 54 (p. I-07) |
| "The name 90-dial may be misleading to beginners. The dial may actually be set to function at any interval from 0 to 360 [degrees]." | 130 (p. XI-01) |
| ""n" dial = n°; the rest of the chart is "mod"-ed with respect to "n"." | 130 |
| "All normal DR-70 functions can be used in this mod-ed framework. All the numbers of the natal and derived charts will be modified with respect to the dial setting in effect." | 132 (p. XI-03) |
| "A ORB and SCAN may be used, but the orb is not mod-ed. The user-defined orb setting remains constant." | 132 |
| Voltar ao normal: `[90D] [3] [6] [0] [ENTER]`. | 132 |
| "When in 90-dial, planetary longitude is handled in 60-base." | 194 (p. XV-05) |
| 90D "is also used on DR-70 for calculating primary directions." | 74 (p. V-05) |

Exemplo, folha 131 (p. XI-02): `[90D] [9] [0] [ENTER]`; o Sol, `5.14.52.45` antes, passa a `44.52.45`; a anotação diz "14°53'04" Leo has been mod-ed to 44.53.04." A anotação e o display divergem, como o Sol natal das folhas 65 e 67; ver [display](display.md). A primeira caixa antes de `90D` é o ícone de SHIFT normal, anel aberto (**declarado**, conferido em segunda leitura a 600 dpi, pela legenda da folha 100). Lista transformada da folha 131, conferida em segunda leitura a 400 dpi: Lua 15.20, Mercúrio 50.11, Vênus 18.21, Marte 20.10, Júpiter 38.26, Saturno 57.36, Urano 71.20, Netuno 89.04, Plutão 39.29, nodo 31.58. Os glifos de Urano (H com pequeno círculo embaixo, ao lado de 71.20) e de Plutão (círculo sobre cruz, distinto do de Vênus, ao lado de 39.29) foram identificados pela forma; a primeira leitura os dava como incertos. Folha 132: ponto médio Sol-Lua "was Gemini 15°07' ...will be 30.07."; aspecto Sol-Lua "was 119°32' ...will be 29.32.".

## Pontos médios, partes e harmônicos

- **declarado**, folha 54: partes arábicas "relate the zodiac to mundane (house) positions"; harmônicos "as a mathematical operation. See XVI-21".
- **declarado**, folhas 62–63: `PART` "computes Arabian parts"; `MDPT` "calculates midpoints". Exemplo: `[<SUN>] [MDPT] [<MOO>] [ENTER]` dá `3 15.07` (folha 128), Gêmeos 15°07' pela folha 132.
- **declarado**, folha 54: "Planets that have the same declination" formam paralelos; ver [coordenadas e formatos](coordenadas-e-formatos.md).

## Inconsistências nos exemplos

- **inconsistência do manual**, SCAN Sol-Mercúrio: `0 5.18` na folha 80 (p. VI-05), "their conjunction is 5°18' wide of exact", e na grade desenhada da folha 81; `0 5.28` na folha 127 (p. X-02). Dígitos sem ambiguidade a 300 e 400 dpi.
- **inconsistência do manual**, Sol progredido: `6.18.40.44` na folha 82 (p. VI-07) e `6.18.40.41` na folha 87 (p. VI-12). A primeira leitura situava o segundo valor na folha 88.
- **inconsistência do manual**, SCAN de trânsitos: o texto da folha 86 dá `0 0.12` ("within 12' of a conjunction with the natal Sun") e `- 120 0.39`; o da folha 88 dá `- 45 0.02` ("transiting Mercury is within 2' of an exact semisquare with Mr. Leo's progressed Sun"). Nenhuma célula das grades das folhas 87 e 88 traz esses valores; o único `0.12` é a célula Sol/Vênus da folha 88, que não se equipara ao texto.
