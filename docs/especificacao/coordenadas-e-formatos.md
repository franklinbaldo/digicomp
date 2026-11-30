---
type: Documento
title: "Especificação do DR-70: coordenadas, CRD X, paralelos e formatos numéricos"
description: "Coordenadas planetárias e terrestres, troca de coordenadas CRD X, paralelos e os três formatos numéricos do DR-70, conforme o manual de 1978."
timestamp: 2026-11-29T23:30:00-04:00
estado: provisorio
---

# Coordenadas e formatos numéricos

Parte da [especificação operacional](README.md), complemento de [funções](funcoes.md). Fonte: seção XV, folhas 190–197 (pp. XV-01 a XV-08), e a leitura de formatos numéricos, folhas 62–66 e 194–211.

## Coordenadas

Todas **declaradas**.

| Coordenada | Definição | Folha |
| --- | --- | --- |
| `LONG` terrestre | "degrees/minutes/seconds (0-180) east or west of the Greenwich Meridian." | 190 (p. XV-01) |
| `LAT` terrestre | "degrees/minutes/seconds (0-90) north or south of the equator." | 190 |
| `P LON` | "signs/degrees/minutes/seconds along the ecliptic", a partir de 0° Áries; tropical pelo equinócio vernal, sideral pela estrela fixa da seção I. | 191 (p. XV-02) |
| `P LAT` | "(0-90) north or south of the ecliptic" | 191 |
| `RA` | "(0-360) eastwards along the celestial equator. It may also be measured as hours of time. Measurement begins at 0° Aries." | 191 |
| `DECL` | "(0-90) north or south of the celestial equator" | 192 (p. XV-03) |

- **declarado**, folha 91: a longitude planetária é mostrada "in the familiar signs/degrees/minutes/seconds format: it measures longitude in the ecliptic."
- **declarado**, folha 193 (p. XV-04): "Planetary longitude is expressed in the zodiacal number format; planetary latitude, right ascension and declination are expressed in 60-base." "Each coordinate key should be prefixed or followed by the key that activates the number format required by the coordinate in use."
- **inconsistência do manual**, luz N/S para declinação: folha 67, "if declination, is north of ecliptic"; folha 192, "Declination is the angular measure of degrees/minutes/seconds (0-90) north or south of the celestial equator." Ver [display](display.md).

## Troca de coordenadas (CRD X)

- **declarado**, folha 54 (p. I-07): "Given either planetary longitude or right ascension and one other coordinate, DR-70 will calculate the other two."
- **declarado**, folha 192: "The CRD X key is used for coordinate exchange. Given a pair of planetary coordinates, CRD X will calculate a third. (Exception: Declination and P LAT cannot be used as the "given" pair.)" Os dois restantes podem ser calculados, "but only one at a time. The CRD X operation must be repeated to obtain the remaining right-hand coordinate."
- **declarado**, folha 193: "The angle of the ecliptic to the equator is slowly but constantly changing... You must tell DR-70 the date for which you want it to calculate coordinates. The appropriate adjustment will be made internally." Folha 195: "Unless otherwise instructed by the user, DR-70 will operate with the date last used (for any chart on the machine)."

Tabela **declarada**, folha 193:

| Par dado | CRD X calcula |
| --- | --- |
| A. P LON e P LAT | RA ou DECL |
| B. P LON e DECL | RA ou P LAT |
| C. P LON e RA | P LAT ou DECL |
| D. RA e P LAT | P LON ou DECL |
| E. RA e DECL | P LON ou P LAT |

"Do not use declination and planetary latitude as the "given" pair. DR-70 will not accept them as a pair for the coordinate exchange operation."

- **declarado**, folha 195: "If you get different answers for planetary longitude, for "D" and "E" given coordinate-pairs, there is nothing wrong with your machine. Different formulas are used. "E" is more accurate."
- Sequências **declaradas**, folha 194 (p. XV-05), "(Shift as required.)": exemplo 1 `[P LON] [ZOD] [A] [CRD X] [P LAT] [60B] [B] [CRD X] [RA] ([60B]) [C] [ENTER]`; exemplo 2 `[P LAT] [60B] [B] [CRD X] [P LON] [ZOD] [A] [CRD X] [RA] [60B] [C] [ENTER]`. A, B, C designam os valores. Sem valores de resultado.
- **declarado**, folha 194: o `60B` do RA pode ficar implícito no exemplo 1, não no 2; sem ele, "DR-70 will attempt to calculate right ascension in the zodiac number format. The answer, if any, will be useless."
- Sul: folha 195, `P LON ZOD A CRD X P LAT 60B B CHS CRD X RA (60B) C ENTER`; "A minus sign (-) is used to indicate south declination. The S light will not be lighted." e "3) If the "given" latitude or declination is south, the CHS (change-sign) key must be used." Na entrada de latitude o sul usa `SE`; os dois mecanismos estão em [entrada de dados](entrada-de-dados.md#modificadores-de-hemisfério).
- **declarado**, folha 196: a luz terrestre indica sistema eclíptico ou equatorial "(Exception: CRD X ; see "Related Information" page XIV-06.)". **inconsistência do manual**: a referência impressa é "XIV-06" (f. 196, p. XV-07), mas "Summary of CRD X:" e "Related Information" estão na folha 195, de cabeçalho "XV-06". Não se conferiu se existe uma página XIV-06 com outro conteúdo.

## Paralelos

- **declarado**, folha 196 (p. XV-07): mesma declinação é paralelo, ambos ao norte ou ambos ao sul; um norte e outro sul é contraparalelo; há quem use a latitude planetária.
- Sequências: `[<SUN>] [DECL] [SCAN] [<MOO>] [ENTER]`, "Read conjunctions only."; `[<SUN>] [P LAT] [SCAN] [<MOO>] [ENTER]` (folhas 196–197).
- **declarado**, folha 197 (p. XV-08): contraparalelos "cannot be Auto-Entered. Each must be individually calculated"; "PLANET (DECL) (CHS) ASP PLANET (CHS) ENTER", "Use CHS only if planet is south."

## Formatos numéricos

**declarado**, folha 198 (p. XVI-01): "It adds, subtracts, multiplies and divides in three number formats. The computer responds to the digit keys ... in terms of the number format in use." As teclas `+`, `-`, `X` e divisão operam "in decimal, 60-base and zodiacal number formats" (folhas 62–63).

| Formato | Tecla | Regra | Folha |
| --- | --- | --- | --- |
| Base 10 | `10B` (legenda inferior de SCAN; impressa `10 B` na f. 199) | "From 'cold-start' DR-70 responds to digit keys used in mathematical operations in terms of the 10-Base number format." "To access the 10-Base number format without cold-starting the computer, simply press: [10 B] DR-70 will respond to digit keys in the 10-Base number format until another number-format key is pressed." | 199 (p. XVI-02) |
| Base 60 | `60B` (legenda inferior de C-D) | "The 60-Base number format is used to measure time (hours, minutes, seconds), to divide circles and spheres (degrees, minutes, seconds), etc." "The 60 B light will appear on the display." "digits to the left of the first decimal point are read as either hours or degrees. Digits to the right of the first decimal point are read as minutes." "In 60-Base, digits to the right of the second decimal point are read as seconds." | 200–201 (pp. XVI-03, XVI-04) |
| Zodiacal | `ZOD` (legenda inferior de `*`) | "The ZODiac number format expresses divisions of the ecliptic in terms of zodiacal signs, degrees, minutes and seconds..." Exemplos: "1 + 1" mostra `1 00.00` com a luz de Áries; "4 13.00 ... 13 deg Cancer". | 203–204 (pp. XVI-06, XVI-07) |

Regras de estado, todas **declaradas**:

- Persistência, **declarado**, conferido em segunda leitura, folha 194 (p. XV-05): "In the present example, however, the 60B required for RA can be an implied key: DR-70 remains in the last-specified number format until a new number format is specified." e, em caixa, "DR-70 remains in the last-specified number format until a new number format is specified." A folha 195 (p. XV-06) não tem essa frase; a leitura de formatos a situava em "PDF 195 (XV-05 area)".
- Indicação: "If ZOD, a zodiacal sign will be illumined for the number in use; if 60B, the 60B light will be illumined; if neither of these two systems are indicated, decimal is in use." (folha 194). Luz para base 10: o diagrama da folha 64 e as letras A–N não têm nenhuma, e a folha 68 só define "J. 60B: Indicates that 60-base number format is in use for calculations." Que não exista luz de base 10 **o manual não diz** em frase (folhas conferidas em segunda leitura: 60, 64, 68); a primeira leitura o dava como inferido pela omissão.
- Teste, folha 209 (p. XVI-12): "a) Blank the number register by pressing the CE key. b) Press any digit key (0-9): if the zodiacal sign corresponding to the digit you pressed appears on the display, DR-70 is in Zodiac; if no sign appears, DR-70 is in 10-Base."
- Operações binárias, folha 209: "At the conclusion of a binary arithmetical operation, DR-70 resumes the number format used as first operand in the calculation."
- Formato implícito, folha 209: "If DR-70 is already in the number format required by the term in use, the number format key can be implied."
- As folhas 208–211 trazem impressos os rótulos XVI-11 a XVI-14 (conferido em segunda leitura; a primeira leitura deduzia a folha 208 da numeração).
- Mistura de formatos, **declarado**, conferido em segunda leitura, folha 208 (p. XVI-11, "Additional Comments on Number Formats"): "each number must be associated with the number format appropriate to itself"; exemplo do quinto harmônico com `ZOD` e `X 5 10B`.
- Associação a operandos, folha 210 (p. XVI-13): "The number format key ... can be pressed either immediately before or immediately after the term with which it is to be associated." O exemplo dá `3 16.40`: "The operation concludes in the zodiac number format."
- Reformatação, folha 211 (p. XVI-14): "5. Changing the Number Format of any Number: MEM", por `MEM 60 B RECL`, `MEM 10 B RECL`, `MEM ZOD RECL` e "MEM NEW FORMAT ENTER". A folha 211 termina no passo b) do procedimento; a folha 212 não foi lida.
- A folha 209 diz "The last number format we specified was 10-Base" e o resultado sai em zodiacal porque o primeiro operando era `ZOD`; o próprio manual o explica pela regra das operações binárias.
- No formato zodiacal, `10`, `11`, `12` precedidos de `ZOD` significam Capricórnio, Aquário e Peixes (folhas 61–62).
- Formato numérico e token final do cabeçalho da impressora: ver [impressora](impressora.md).
