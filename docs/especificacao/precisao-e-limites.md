---
type: Documento
title: "Especificação do DR-70: precisão e limites declarados"
description: "Exatidão e faixas de datas declaradas pelo fabricante, limites de latitude dos sistemas de casas, faixas de entrada, capacidade do display e tempos de resposta citados no manual de 1978."
timestamp: 2026-11-29T23:30:00-04:00
estado: provisorio
---

# Precisão e limites

Parte da [especificação operacional](README.md). Estas são afirmações do fabricante. Pelo [roadmap](../roadmap.md), servem para orientar o marco M3; a diferença entre o aparelho e uma efeméride moderna é comportamento a reproduzir, não erro a corrigir.

## Exatidão declarada

Prefácio, folha 39 (sem página impressa visível). Todas **declaradas**, citadas literalmente.

| Corpo e período | Afirmação |
| --- | --- |
| Sol, 1800–2000 | "From 1800-2000, our Sun positions are accurate within two seconds of arc" |
| Lua, 1800–2000 | "our Moon positions are accurate within forty seconds of arc" |
| Demais planetas, 1800–2000 | "positions for the other planets are accurate within one minute of arc." |
| Sol e Lua, desde 300 d.C. | "Going back to 300 A.D., our Sun and Moon are both accurate within one minute of arc." |
| Sol, desde 100 a.C. | "And back to 100 B.C., our Sun is accurate within two minutes of arc." |
| Planetas fora de 1800–2000 | "Our positions for planets other than the Sun and Moon have not been examined against Naval Observatory tapes for dates outside the 1800-2000 range. With the exception of Pluto, however, accuracy may reasonably be expected to be within a degree." |
| Plutão | "The orbit of Pluto remains insufficiently defined by an easily tractable mathematical form. Our positions may be less accurate here than for the other planets; at present, we can't be sure." |
| Asteroides | "Asteroid positions have also been examined against tapes provided by the Naval Observatory. Corrections have been applied to ensure accuracy within thirty minutes of arc from 1928-1998. Due to the complex orbits of these bodies, our accuracy is less for earlier dates." |

Contexto, mesma folha: "All these accuracies as quoted above have been carefully examined against tapes provided by the U.S. Naval Observatory in Washington, D.C."; "Three years of intensive research and development"; a exatidão é dita "more accurate than most published ephemerides".

Outras afirmações de exatidão:

- **declarado**, folha 195 (p. XV-06): na troca de coordenadas, os pares D e E usam fórmulas diferentes para a longitude planetária; ""E" is more accurate."
- **declarado**, folha 52 (p. I-05): DALTON usa um "approximation method"; PLACID "uses a more accurate method".
- **declarado**, folha 67 (p. IV-04): com O'FLOW aceso, "If any answer is displayed, it is approximate at best."
- Arredondamento ou truncamento e casas decimais além do limite de oito dígitos: **o manual não diz** no display (folhas conferidas em segunda leitura: 39, 57, 64, 65). Só há "Eight digits is the maximum for any number displayed." (f. 64) e "If seconds come out to .00, they will not be displayed even for the Sun." (f. 57). Na impressora, só a primeira leitura do capítulo XIX registra a ausência (seção 3.3); a segunda leitura não abriu o capítulo para esta pergunta.

## Faixa de datas

- Faixa de datas aceitas pela máquina: **o manual não diz** (folhas conferidas em segunda leitura: 39, 65). As faixas acima são de exatidão, não de operação; as datas citadas vão de "100 B.C." a 1998. O único indício é que datas antes de Cristo se exibem com sinal de menos.
- **declarado**, folha 65 (p. IV-02): "(For B.C. dates, a minus sign is used.)"
- **declarado**, folha 75 (p. V-06): a data juliana conta "the number of days (fractions included) that a date is plus-or-minus from January 0, 1900."
- **declarado**, conferido em segunda leitura a 300 dpi, folha 51 (p. I-04): o ayanamsha "indicates the difference in sidereal and tropical longitudes as of Jan. 1, 1900. It is internally precessed approximately 50.26"/year ± from the cold-start or user-defined figure as required by the date in use." O sinal impresso é "±", não "+/-" como na primeira leitura. O ponto de partida é o valor de partida a frio ou o definido pelo usuário; 1º de janeiro de 1900 é a data a que o ayanamsha se refere. Qual sinal vale para qual data **o manual não diz**.
- Datas usadas nos exemplos das leituras: 1860, 1895, 1899, 1949, 1977, 1979 (folhas 57, 65, 74, 76, 85, 354).

## Limites de latitude das casas

**declarado**, conferido em segunda leitura a 300 dpi, folha 52 (p. I-05), na ordem impressa: "DALTON is not meant for high latitudes. Above 73°, it completely breaks down: "Error" is always lighted for the intermediate cusps. Between 66° and 73°, DALTON may display an answer for a non-existent cusp. PLACID will not. PLACID will display "Error" to indicate that the Placidean system breaks down for the latitude and sidereal time in use. For latitudes above 66°, use PLACID." Os números 73 e 66 são claros.

| Faixa de latitude | DALTON | PLACID | Grau |
| --- | --- | --- | --- |
| até 66° | nenhuma restrição declarada | nenhuma restrição declarada | o manual não diz |
| 66° a 73° | "may display an answer for a non-existent cusp" | "PLACID will not."; mostra "Error" quando o sistema "breaks down for the latitude and sidereal time in use" | declarado |
| acima de 73° | "it completely breaks down: "Error" is always lighted for the intermediate cusps" | "For latitudes above 66°, use PLACID." | declarado |

- O sujeito de "it completely breaks down" é DALTON, a frase anterior (**declarado**, conferido em segunda leitura). A primeira leitura deixava o sujeito em aberto entre DALTON e o sistema placidiano.
- **inconsistência do manual**, folha 52: a recomendação "For latitudes above 66°, use PLACID." convive com "PLACID will display "Error" to indicate that the Placidean system breaks down for the latitude and sidereal time in use."; o manual não diz em que latitude isso ocorre.
- **declarado**, folha 52: "With the exception of Meridian (also called Zariel), each of the remaining house systems on DR-70 is latitude-dependent." Limites de latitude de Koch, Porphyry, Regiomontanus, Campanus e Meridian: **o manual não diz** (folhas conferidas em segunda leitura: 48, 52); a folha 52 remete a "Dona Marie Lorenz's Tools of Astrology: Houses".

## Faixas de entrada e capacidade

| Limite | Valor | Folha |
| --- | --- | --- |
| Dígitos no display | "Eight digits is the maximum for any number displayed." | 64 (p. IV-01) |
| Hora | "Times from -12:00 to +36:00 can be entered." | 95 (p. VII-06) |
| Fuso | "Use whole numbers only.*", exceção Índia 5 1/2 h | 93 (p. VII-04) |
| Latitude terrestre | 0–90 | 190 (p. XV-01) |
| Longitude terrestre | 0–180 | 190 |
| Latitude planetária, declinação | 0–90 | 191–192 |
| Ascensão reta | 0–360 | 191 |
| Orbe | "This orb may be set to any number from 0-360°." | 83 (p. VI-08) |
| 90-dial | "any interval from 0 to 360 [degrees]" | 130 (p. XI-01) |
| Comprimento da LIST | 1 a 100 (`12.00` = 100) | 341 (p. AI-04) |
| Cartas simultâneas | quatro, por número e tipo; duas natais guardadas "So long as the computer remains on" | 48, 53, 90 |
| Nodos | "refers to the north lunar node only; nodes of other planets can not be calculated by means of this key." | 99 (p. VII-10) |

## Tempos declarados

Todos **declarados**.

| Operação | Tempo | Folha |
| --- | --- | --- |
| PLACID contra DALTON | "Answers in PLACID come back more slowly than the answers for DALTON." | 52 |
| Aceite de data | marca de aceite "Usually ... immediately after the ENTER key is pressed"; "If [mark] does not appear within a few seconds, did you press ENTER ?" | 66, 77 |
| Cúspides com `HOUSE 1 ENTER` | "In a few seconds" | 78 (p. VI-03) |
| Rechamar o Sol natal de C1 | "Allow 10-15 seconds for the position of the natal Sun to be displayed" | 86 (p. VI-11) |
| Rechamar o Sol progredido de C1 | "Allow approximately ten seconds" | 87–88 |
| Primeiro trânsito em SCAN contra progressões | "Allow approximately fifteen seconds for the first transit to be displayed" | 88 (p. VI-13) |
| Primeiro resultado de SCAN com asteroides, sem impressora | "In about 15-20 seconds" | 343–344 (pp. AI-06, AI-07) |
| SCAN em geral | "high-speed" (tecla, f. 63); "fastest method of calculating aspects" (sumário do prefácio, f. 39–43) | 63, 39–43 |

**declarado**, folha 71 (p. V-02): até ENTER ser pressionado, "DR-70 busies itself with other matters (see section XVII, on Idle function)."
