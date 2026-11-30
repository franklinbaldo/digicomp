---
type: Documento
title: "Especificação do DR-70: display e indicadores"
description: "Registro numérico, luzes A a N, marca de aceite, formatos de exibição e regras de sobrescrita do display do DR-70, conforme o manual de 1978."
timestamp: 2026-11-29T22:00:00-04:00
estado: provisorio
---

# Display e indicadores

Parte da [especificação operacional](README.md), complemento do [teclado](teclado.md). Fonte principal: seção IV, folhas 64–69 (pp. IV-01 a IV-06). O diagrama da folha 64 rotula as áreas de A a N.

## Indicadores A a N

Todos **declarados** salvo marca em contrário.

| Letra | Indicador | Regra do manual | Folha |
| --- | --- | --- | --- |
| A | Registro numérico | "Each digit of user-specified input is registered and illumined on the display in response to keys pressed." "Eight digits is the maximum for any number displayed." | 64 (p. IV-01) |
| B | Signos | "When using the zodiac number format, the symbol of the zodiacal sign in which the answer falls is illumined in red above the number-display." Fileira de doze glifos, `<ARI>` a `<PIS>`. | 64, 66 (p. IV-03) |
| C | Planetas | "The planet(s) in use are illuminated." Fileira `<SUN>` a `<PLU>`, um espaço, `<NNODE>`. | 64, 67 (p. IV-04) |
| D | ERROR | "If this light is illuminated, you have made an error. Use the CE key to clear the display and then try again. If the error light still appears, refer more carefully to the manual to see if you are making a procedural error. See section V. If you can find no procedural error and the light still appears, press the RESET key and start over." | 67 |
| E | O'FLOW (impresso "O' FLOW") | "Somewhere along the line, your calculation went beyond DR-70's capacity to compute with accuracy. If any answer is displayed, it is approximate at best." | 67 |
| F | N S E W | "N - coordinate, if latitude or planetary latitude, is north of equator; if declination, is north of ecliptic. S - same as above, only south. E - position is east of Greenwich Meridian (longitude) W - position is west of Greenwich Meridian (longitude)" | 67 |
| G | R SR SD | "R means planet is retrograde. SR means planet is stationary, will go retrograde. SD means planet is stationary, will go direct. R/SR means planet is retrograde, just separating from stationary point. R/SD means planet is still retrograde, but very near to stationary point; it will go direct. If no light, planet is direct." | 67 |
| H | DIR / CONV | "Indicates whether a primary direction is DIRect or CONVerse." | 68 (p. IV-05) |
| I | TERR | "Terrestrial light: illumined when the coordinate in use is right ascension or declination." | 68 |
| J | 60B | "Indicates that 60-base number format is in use for calculations." | 68 |
| K | Tipo de carta | NATAL "= Natal; also used for horary and transits"; PRIM "= Primary directions"; SEC "= Secondary progressions"; TERT "= Tertiary progressions"; SOLAR "= Solar return"; LUNAR "= Lunar return"; SOL ARC "= Solar arc" | 68 |
| L | Zodíaco | TROP "= Tropical (classical geocentric)"; SIDL "= Sidereal"; HELIO "= Heliocentric" | 68 |
| M | C1 / C2 | "C1 = Chart One C2 = Chart Two" | 68 |
| N | A B C D | "These lights are illumined in conjunction with user-defined functions on the * key. For example, when using asteroids: A = Ceres B = Pallas C = Juno D = Vesta" | 69 (p. IV-06) |

## Leitura combinada de TERR e NSEW

**declarado**, folha 68: "If terrestrial light is on, and 1. No NSEW light appears, coordinate is right ascension. 2. N or S appears, coordinate is declination. If terrestrial light is off, and 1. No NSEW light appears, coordinate is planetary longitude. 2. N or S appears, coordinate is either latitude or planetary latitude."

Ressalvas **declaradas**: a luz terrestre "is not associated with terrestrial longitude and latitude" e indica se a coordenada é do sistema eclíptico ou equatorial (folha 196, p. XV-07); na troca de coordenadas, "A minus sign (-) is used to indicate south declination. The S light will not be lighted." (folha 195, p. XV-06).

## Disposição das luzes

**declarado** como desenho, folha 64: duas fileiras inferiores, `NATAL PRIM SEC TERT SOLAR LUNAR DIR` e `TROP SIDL HELIO SOL ARC 60B TERR CONV`, cada termo precedido de um ponto. ERROR e O'FLOW também têm ponto. R, SR, SD e N, S, E, W empilhados à direita; A B C D empilhados à esquerda, com C1 e C2 ao lado.

Outras regras de luz:

- **declarado**, folha 53 (p. I-06): "The appropriate display lights are illuminated to indicate which Chart Number and Type is in use... the C2 and SEC lights appear red on the display." Folha 90 (p. VII-01): "The chart number in effect is illuminated in red on the display."
- **declarado**, folha 79 (p. VI-04): "R, SR, SD, etc., lights will appear to the right of the number register when the displayed planet is retrograde, stationary retrograde, stationary direct, etc."
- **declarado**, folha 67: com ASP, as luzes dos dois planetas acendem; no exemplo, `<SUN>` e `<MOO>` com `119.32`.
- **declarado**, folhas 83–84 (p. VI-08, VI-09): no SCAN entre duas cartas, luz constante é o planeta da primeira carta nomeada e luz piscando o da segunda; "If only one planet light is illuminated, the same planet is involved from both charts."
- **declarado**, folha 128 (p. X-03): "The Sun light is blinking" enquanto se exibe um aspecto do ponto médio com o Sol.
- **declarado**, folha 56 (p. II-01): no exemplo de partida a frio, "Six lights will appear on the display". O desenho mostra cinco (`<SUN>`, `<CAP>`, `C1`, `NATAL`, `TROP`). Discrepância nas [pendências](pendencias.md).
- **declarado**, folha 52 (p. I-05): "'Error' is always lighted for the intermediate cusps" acima de 73° (ver [precisão e limites](precisao-e-limites.md)).
- Indicadores de hemisfério depois da entrada: `-N-` à direita dos dígitos após a latitude (folha 96) e `-W -` após a longitude (folha 97), **declarado** como desenho.

## Marca de aceite

**declarado**, folha 66 (p. IV-03): a marca "appears when a date-entry, time-entry, latitude-entry or longitude-entry is complete. Until [it] appears, DR-70 has not accepted the input. Usually [it] will appear immediately after the ENTER key is pressed. If it doesn't, repeat the entry." Na folha 77 (p. VI-02) ela "appears in the left-hand corner of the number register"; "If [mark] does not appear within a few seconds, did you press ENTER ? If you did, and [mark] still does not appear, make the entry again." Aparece também ao fim de entradas `*` e `ORB` (`⌐ 0109`, `⌐ 1001`, `⌐ 7`; folhas 338, 347).

**incerto**, folhas 64, 66: o glifo parece um canto superior esquerdo; não está rotulado no diagrama A–N, e não se sabe se é lâmpada ou segmento.

## Formatos de exibição

**declarado**, folha 64: "DR-70 uses three number formats. The number format is in turn determined and/or modified internally by the function in use. All together, five different display formats are employed." Os títulos que se seguem nas folhas 64–66 são seis (decimal, 60 em duas variantes, zodiacal, data, aspecto-orbe); a contagem fica nas pendências.

| Formato | Exemplo do manual | Regra | Folha |
| --- | --- | --- | --- |
| Decimal | `1234.5678` | "The decimal point may appear anywhere in the series. The number to its left is always an integer. The number to the right of it is a decimal fraction. If no decimal point appears, the number is an integer." | 64–65 |
| Base 60, arco | `12.34.56` | "12.34.56 = 12°34'56"" | 65 (p. IV-02) |
| Base 60, tempo | `12.34.56` | "Twelve hours, thirty-four minutes, fifty-six seconds" | 65 |
| Zodiacal | `5. 14. 53. 04` (f. 65), `5.14.53.04` (f. 67) | signo/grau/minuto/segundo; "Seconds are displayed for the Sun's position only. Exception: chart comparison, when operations involving Suns of two charts are performed. (If seconds are .00, they will not be displayed even for the Sun.)" | 65, 67 |
| Data | `12.30.1977` | "12.30.1977 = December 30, 1977 ... (For B.C. dates, a minus sign is used.)" | 65 |
| Aspecto-orbe | `- 120 0.31` | "Both the kind of aspect found and its orb (plus-or-minus from exact) are displayed." Legenda "± aspect deg./min. of orb". | 66 |

- **declarado**, folha 65: "The decimal point is used to separate "place-values" in all display formats."
- **declarado**, folha 80 (p. VI-05): no aspecto-orbe, o primeiro número é o tipo de aspecto em graus e o segundo o orbe em graus.minutos ("0.28" é 28'); "If a minus sign appears, the aspect is short of exact."
- **inferido**, folhas 57, 78, 99: planetas que não o Sol e cúspides aparecem como número do signo seguido de graus.minutos. A separação entre signo e graus é desenhada como espaço em `9 25.18` (f. 57), `5 27.36` e `6 17.07` (f. 78), e como ponto em `5.27.36` (f. 99). **incerto** qual das duas é a forma do aparelho.
- Fim de busca: "End" aparece no display quando SCAN termina (folhas 80, 126).

## Sobrescrita e encadeamento

**declarado**, folha 66 (p. IV-03): "The latest item registered on the display remains active until overwritten. It may be either a user-defined input term (date, time, etc.,) or the answer to the last calculation performed. If followed by any function key (ASP, MDPT, +, -, etc.), it will be used as the first term in the new operation. This feature allows for chain-mathematics on DR-70." "Pressing any planet or digit key automatically overwrites the last item registered." "To blank the number-display register at any time, use the C or CE keys."

**declarado**, folha 75 (p. V-06), sobre travamento: "Computer does not respond at all to any keys"; "(If lights are on, press RESET as soon as possible to prevent possible damage to display panel.)"
