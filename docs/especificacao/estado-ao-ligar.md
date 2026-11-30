---
type: Documento
title: "Especificação do DR-70: estado ao ligar"
description: "Todos os valores de partida a frio declarados no manual de 1978 e a carta de partida a frio com as posições que o manual dá para ela."
timestamp: 2026-11-29T23:30:00-04:00
estado: provisorio
---

# Estado ao ligar

Parte da [especificação operacional](README.md). Fonte principal: seção II, folhas 56–58 (pp. II-01 a II-03), com valores espalhados por outras seções.

## Ligar e RESET

- **declarado**, folha 56 (p. II-01): tomada de 110 volts com três pinos; chave na fenda da traseira do painel lateral direito; ao girar no sentido horário ouve-se o ventilador. "Once the fan is on, DR-70 is all set to cast a natal horoscope in a tropical (classical geocentric) zodiac. It will function with its pre-programmed 'cold-start' values until new values are specified by the user."
- **declarado**, folha 56: os valores de partida a frio "are functional when you start the computer. They are also the values to which DR-70 returns when the RESET key is pressed."
- **declarado**, folha 76 (p. VI-01): o SHIFT deve estar na posição normal; "If it is not, press it once: the light will go out as the key returns to its normal position." O estado do SHIFT ao ligar **o manual não diz** (folhas conferidas em segunda leitura: 56, 76, 100). A folha 56 manda pressioná-lo para acender; a folha 76 ressalva "If it is not".
- **declarado**, folha 75 (p. V-06): RESET apaga "All user-defined information".

## Valores de fundo

**declarado**, folha 57 (p. II-02), tabela "cold start background":

| Item | Valor de partida a frio | Confirmação em outra folha |
| --- | --- | --- |
| Chart Number | Chart One | folha 90: "the C1 light was illuminated" |
| Chart Type | Natal | folha 90: "the NATAL light was illuminated on the display" |
| Zodiac Type | Tropical | folha 91 |
| Planetary Coordinate | Planetary Longitude | folha 91 |
| Date | "December 31, 1899" | |
| Time | "0:00 GMT" | |
| Latitude | "0.00 N*" | folhas 96, 191: norte quando não há modificador |
| Longitude | "0.00 W*" | folhas 97, 191: oeste quando não há modificador |

## Teclas definíveis

**declarado**, folha 58 (p. II-03): "There are six more user-definable keys with cold-start values". "The number formats in which these keys operate appear in parentheses in the right column."

| Tecla | Valor | Formato | Confirmação |
| --- | --- | --- | --- |
| `AYAN` | 23°20'56" | 60-Base | folha 51: "It cold-starts to Stahl's Ayanamsha of 23°20'56"."; folha 58: "AYANamsha 23°20'56" (60-Base)"; conferido em segunda leitura a 300 dpi; folha 60 |
| `ORB` | 10° | 60-Base | folhas 80, 127; folha 260 (p. XIX-27): "the "cold-start" orb setting of 10 degrees" |
| `MEM` | 1.0 | "any" | uso e formato além do valor inicial: **o manual não diz** nas folhas 58 e 74, que remetem à seção XVI ("Details of its use are outlined in section XVI."); a reformatação da memória está na folha 211, ver [coordenadas e formatos](coordenadas-e-formatos.md) |
| `INTVL` | 1.0 | 10-Base | "(Used with printer only)" (f. 74); unidade dada pela série `*33`, que parte de `33.00`, dias decimais (folha 304, ver abaixo) |
| `DYF` | "1 degree/year" | 60-Base | |
| `90D` | 360° | 60-Base | folha 131 (p. XI-02): "cold-start 90-dial of 360°" |

## Outros valores de partida a frio

| Item | Valor | Grau | Folha |
| --- | --- | --- | --- |
| Formato numérico | base 10: "From 'cold-start' DR-70 responds to digit keys used in mathematical operations in terms of the 10-Base number format." | declarado | 199 (p. XVI-02) |
| Modificadores | "DR-70 cold-starts to NW." | declarado | 191 (p. XV-02) |
| Dial de casas | o manual o descreve como seletor girado à mão: "Select a house system by turning the House Dial to the system desired." (f. 98); "Turn the house dial ... to PLACID." (f. 78). Posição ou estado de partida a frio: **o manual não diz** (folhas conferidas em segunda leitura: 78, 82, 98). A primeira leitura inferia que o dial não tem estado de partida a frio. | declarado o seletor; partida a frio não declarada | 78, 82, 98 |
| Séries estrela | `10.01`, `11.11`, `12.00`, `30.00`, `33.00`, `34.00`, `35.00`, `46.00`, `47.00`; `01` sem valor declarado | declarado; `33.00` só na folha 304; `01` não declarado | 304, 341, 346, 352 ([funções estrela](funcoes-estrela.md)) |
| Ayanamsha como referência | "("Ayanamsha" indicates the difference in sidereal and tropical longitudes as of Jan. 1, 1900. It is internally precessed approximately 50.26"/year ± from the cold-start or user-defined figure as required by the date in use.)" O sinal impresso é "±"; a primeira leitura transcrevia "+/-". | declarado, conferido em segunda leitura a 300 dpi | 51 (p. I-04) |
| Data juliana | "Julian Date indicates the number of days (fractions included) that a date is plus-or-minus from January 0, 1900." | declarado | 75 (p. V-06) |

## Carta de partida a frio

Carta do instante de partida a frio, 0:00 GMT de 31 de dezembro de 1899, latitude 0.00 N, longitude 0.00 W, Chart One, Natal, tropical, longitude planetária.

**declarado**, folhas 56–57: com o SHIFT aceso, `[<SUN>] [ENTER]` mostra no display `10.09.38.36`, legenda "sign/deg/min/sec", com as luzes `<SUN>`, `<CAP>`, `C1`, `NATAL`, `TROP`. "9 deg 38' 36" Capricorn is the Sun's position ... 0:00 GMT on December 31, 1899. The Sun and Capricorn lights indicate that 10.09.38.36 applies to the Sun's position and should be read as 9 deg 38' 36" of the tenth sign, Capricorn." A seguir, "each time you press ENTER, DR-70 will display the next planet".

| Corpo | Posição dada pelo manual | Display | Grau |
| --- | --- | --- | --- |
| Sol | 9°38'36" Capricórnio | `10.09.38.36` | declarado |
| Lua | 25°18' Sagitário, "the ninth sign" | `9 25.18` | declarado; espaçamento entre `9` e `25.18` como desenhado |
| Mercúrio | 18°22' Sagitário | não mostrado | declarado |
| Vênus | 5°46' Aquário | não mostrado | declarado |
| Marte | 13°29' Capricórnio | não mostrado | declarado |
| Júpiter | 1°02' Sagitário | não mostrado | declarado |
| Saturno | 27°39' Sagitário | não mostrado | declarado |
| Urano | 10°07' Sagitário | não mostrado | declarado |
| Netuno | 25°14' Gêmeos, retrógrado | não mostrado | declarado |
| Plutão | 15°15' Gêmeos, retrógrado | não mostrado | declarado |
| Dragon's Head | "20°16 Sagittarius (retrograde)", sem sinal de minuto impresso | não mostrado | declarado, conferido em segunda leitura a 300 dpi |

Notas da leitura:

- **declarado**, folha 57: "Seconds are displayed for the Sun only. If seconds come out to .00, they will not be displayed even for the Sun."
- **declarado**, conferido em segunda leitura, folha 57: "the next planet ( <MER> - <NNODE> )". O glifo do fim do intervalo é o do nodo norte, arco com um pequeno círculo em cada ponta, o mesmo da tecla "North lunar node key" (f. 62) e da fileira de luzes (f. 64). Não há conflito com a folha 99 ("( <MOO> - <NNODE> )"): as folhas 57 e 79 descrevem o que ENTER mostra depois de a Lua já ter sido exibida; a folha 99 descreve a substituição da tecla do Sol, que começa na Lua. A primeira leitura dava o glifo como incerto e o intervalo como conflitante.
- **declarado** como impresso, conferido em segunda leitura, folha 57: a linha de Vênus ("Venus 5°46' Aquarius") não tem o travessão das demais, e a do Dragon's Head não tem sinal de minuto. Parecem omissões de datilografia; o manual não comenta.
- Os números de signo 10 (Capricórnio) e 9 (Sagitário) são declarados; os de Aquário e Gêmeos não aparecem nesta página.
- **inconsistência do manual**, folhas 56–57: "Six lights will appear on the display" contra cinco luzes no desenho e na folha 57; ver [display](display.md).
- Valores da Lua a Plutão lidos em recorte de 250 dpi, minutos com boa confiança, segundo a leitura.
