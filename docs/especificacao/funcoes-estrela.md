---
type: Documento
title: "Especificação do DR-70: funções estrela"
description: "Forma de entrada das funções estrela, tabela das séries com valores de tecido, significados e partida a frio, e regras de busca seletiva, casas iguais e listagem, conforme o apêndice I do manual de 1978."
timestamp: 2026-11-29T23:30:00-04:00
estado: provisorio
---

# Funções estrela

Parte da [especificação operacional](README.md). Fonte: apêndice I, folhas 338–358 (pp. AI-01 a AI-21).

## O que são

**declarado**, folha 338 (p. AI-01): "Star functions are one of the most versatile features of DR-70. They tell the computer to perform a variety of operations which are not specifically shown on the keyboard." Folha 340 (p. AI-03): "The first step in accessing or defining a * -function is to light the shift and press the * key." "Other series interact with a variety of other keyboard functions."

## Forma de entrada

| Regra | Grau | Folha |
| --- | --- | --- |
| Forma geral: "(shift lighted) [*] (shift normal) [X][X] [Y][Y] [ENTER]"; "Each is indicated by a two-digit number code (XX= series; YY = tissue)." | declarado | 340 |
| "The first two digits pressed after * indicate the "series" to be activated." "The last two digits pressed after * indicate the "tissue", i.e., a variable within the series already selected." | declarado | 340 |
| Dígitos: "use white keys 0-9; do not use grey keys 10-11-12" | declarado | 340 |
| "(Note that the decimal point may be omitted in * entries.)" Exemplo "01.09 (or 1.09)". | declarado | 347, 343 |
| Ao concluir, o display mostra a marca de aceite e a entrada: `⌐ 0109`, `⌐ 1001`. | declarado | 338, 347 |
| Rechamada: "(shift lighted) [*] (shift normal) series # [RECL]"; `[*] [1] [0] [RECL]` mostra `10.01`. | declarado | 345 (p. AI-08) |
| Na impressora a definição sai como `* = 3401`. | declarado (fac-símile) | 353 (p. AI-16) |
| Série 12 digitada como `12.10` para comprimento dez. | declarado | 354 (p. AI-17) |

## Tabela das séries

Tabela mestra **declarada**, folha 341 (p. AI-04); colunas da página: série, função, tecido, página. "(P) indicates series is used only with printer functions."

| Série | Função | Valores de tecido | Partida a frio | Página impressa |
| --- | --- | --- | --- | --- |
| 01 | "Defines A-B-C-D keys. Function variable according to tissue in use." | "01-08: Not yet programmed. 09: Asteroids A = Ceres; B = Pallas C = Juno; D = Vesta" | não declarada | 05 |
| 10 | "Selective Aspect Search: First aspect for SCAN/A ORB." | códigos de aspecto 01 a 11 | `10.01`, conjunção (f. 341, 346) | 09 |
| 11 | "Selective Aspect Search: Last aspect for SCAN/A ORB." | códigos de aspecto 01 a 11 | `11.11`, sesquiquadratura: "*-11 cold starts at 11.11" (f. 346) | 09 |
| 12 (P) | "Defines length of LIST. Not to be confused with #33, which identifies INTVL applied in LIST." | "00-99: number pressed = length of LIST (00=100, cold-start; 01 = 1; 02 = 2, etc.)" | `12.00`: "Cold-start value 12.00 sets list length at 100." (f. 352) | 15 |
| 30 (P) | "Tells printer which of two operands to increment when LISTing two-chart operations." | "00 or 01: increment first operand only (cold-start); 02: increment second operand only; 03: increment both operands." | `30.00` (f. 352) | 15 |
| 33 (P) | "Identifies INTVL as decimal days or decimal hours." | "00: decimal days; 01: decimal hours" | `33.00`, só na folha 304 (ver notas) | 15 |
| 34 (P) | "Tells printer whether or not to print number of zodiacal signs in cases where the number is not between 1-12 (used in harmonics)." | "00: No (cold-start); 01: Yes" | `34.00` | 15 |
| 35 (P) | "Tells printer whether to begin a LIST with date/time entered or to go immediately to first increment." | "00: Start with date/time entered (cold-start); 01: go to first increment" | `35.00` | 17 |
| 46 | "Indicates origin of first-house cusp when Equal House system is in use." | "00: same as Placidus cusp for date/time/location in use (cold-start). 01: first-house cusp= number in MEM" | `46.00` | 18 |
| 47 | "Sets PORPH on house dial to either Porphyry or Equal House system." | "00: Porphyry (cold-start); 01: Equal House" | `47.00` | 18 |

Notas:

- As páginas da última coluna são páginas impressas AI, como no manual; folha = 337 + n.
- Só aparecem as séries 01, 10, 11, 12, 30, 33, 34, 35, 46, 47; as lacunas da numeração não são explicadas (folha 341).
- Série 33, **declarado**, conferido em segunda leitura, folha 304 (p. XX-05), "Table 3. Other * Functions Associated with TRANSIT SEARCH", linha 33: "00 - decimal days (cold-start)  01 - decimal hours". As folhas 341 e 352 ("33.00 identifies the INTVL setting as 'decimal days'") e a folha 275 não marcam o valor de partida a frio; a folha 335 (p. XX-35) traz "*33 = 33.00 (see Table 3)".
- Série 01, valor de partida a frio: **o manual não diz** (folhas conferidas em segunda leitura: 304, 338–343, 352). A folha 343 só manda conferir que a série esteja em "01.09 (or 1.09)".
- Série 01, observação nova da segunda leitura, ainda não conferida como item: a Table 3 da folha 304 dá para a série 01 o tecido "03 - Sets A-B-C-D to 'planet-select'", e o passo sete da folha 310 digita "0 1 0 3"; a folha 341 dá "01-08: Not yet programmed. 09: Asteroids". Está nas [pendências](pendencias.md).
- Série 20, observação nova da segunda leitura: a Table 3 da folha 304 tem uma linha 20, "Used with *12 ... 00 = 0 (cold-start) 01 = 100 02 = 200 03 = 300", que não está na tabela da folha 341; a folha 341 diz para a série 12 "00=100, cold-start". Está nas [pendências](pendencias.md).
- Série 30: "When set to either 30.00 (cold-start) or 30.01, this function cycles the first operand only" (folha 352); exemplo de `30.02` "on p.XIX-59".

## Série 01: teclas A, B, C, D

- **declarado**, folha 338: "Series #01 defines the A-B-C-D keys." Folha 342 (p. AI-05): os asteroides "can be included in any standard DR-70 operation when * -series #01 = 0109".
- Sequência, folha 338: `[*]` com SHIFT aceso, depois SHIFT normal `[0] [1] [0] [9] [ENTER]`; display `⌐ 0109`.
- Uso, folha 339 (p. AI-02): com SHIFT aceso, `[A] [ENTER]` mostra `3 10.03` (Ceres, "10°03' of Gemini"); ENTER dá `1 25.56` (Pallas, 25°56' Áries), `10 03.18` (Juno), `4 07.26` (Vesta). As luzes A–D acendem (folhas 339, 343).
- **declarado**, folha 343: "Use asteroids (A-B-C-D) as first operand in binary operations (see section IX, pp. 02,03) whenever possible." Folha 344 (p. AI-07), aviso em caixa: "IMPORTANT: If working with printer, always use A-B-C-D as first operand. Never press, for example, TABLE    SCAN A." Conferido em segunda leitura a 300 dpi: entre TABLE e SCAN há um espaço de cerca de quatro caracteres, sem glifo nem colchete; o glifo do planeta ficou em branco no manual.
- Comportamento de A–D com a série 01 em valor diferente de `01.09`: **o manual não diz** (folhas conferidas em segunda leitura: 338–343). Folha 342: "When *-01 is set to 01.09, A-B-C-D may be included in any standard DR-70 operation."; 01.01 a 01.08 são "Not yet programmed".
- Impressão dos asteroides, folha 342 (p. AI-05), conferida em segunda leitura a 600 dpi: `A = 10 <GEM> 03`, `B = 25 <ARI> 56`, `C = 03 [glifo] 18`, `D = 07 [glifo] 26`. O glifo de Juno tem a mesma forma do glifo de `H06` na folha 355; o de Vesta, a forma em S de `H12` nas folhas 355 e 358. O manual não nomeia esses glifos por extenso; a identificação é só por forma. **incerto**: as marcas depois de `56` (`R` ou "ot") e de `18` (lida como `R` pequeno); compare-se "R indicates that it is retrograde" na folha 336.

## Séries 10 e 11: busca seletiva de aspectos

- **declarado**, folha 346: "The aspects included between the *-series #10 setting and the *-series #11 setting will be included in the SCAN and A ORB aspect searches." "The search begins with conjunctions and ends with sesquiquadrates." Os códigos são os da [tabela de aspectos](funcoes.md#aspectos).
- Só aspectos maiores: `10.01` a `11.05` (folha 349). Só menores: `10.06` a `11.11` (folhas 349–350). Um só aspecto: os dois com o mesmo código, por exemplo septis `10.07` e `11.07` (folha 351). Lista completa de volta: `10.01` e `11.11` (folha 351).
- **declarado**, folha 351: "Note: Selective aspect search, using *-10 and *-11, does not apply to primary direction aspects calculated using methods 2A or 2B (p. XIII-08)."
- Na impressora, a terceira linha do cabeçalho mostra os dois valores: `ORB 2°00' 10.01 11.11` (folha 344), `ORB 7°00' 10.01 11.05` (folha 348), `ORB 1°30' 10.06 11.11` (folha 350).
- O efeito de `*10` maior que `*11`, de tecido fora da tabela ou de série inexistente: **o manual não diz** (folhas conferidas em segunda leitura: 338–358). A folha 351 manda "set both *-10 and *-11 to the same number code" para um só aspecto.

## Séries de impressora

- **12**: comprimento da LIST; `12.10` dá dez itens (folha 354).
- **30**: operando que avança numa LIST de duas cartas.
- **33**: unidade de `INTVL`, dias ou horas decimais.
- **34**, folha 353: com `34.00` a impressão é `1 9 * <SUN> = 13<LEO>54 49`; com `34.01` sai `13<LEO>/41/54 49`, "number of signs". Para a Lua, `1 9 X <MOO> = 18 <LEO> 03 53`: "This time the number of signs is between 1-12, and is not printed." O glifo de signo da Lua é o de Leão, laço com cauda, o mesmo da linha do Sol na mesma folha e diferente do glifo em S de `H12` na folha 355 (**declarado** como desenho, conferido em segunda leitura a 600 dpi; a página não escreve o nome do signo).
- **35**, folha 354: exemplo com 12 GMT de 3.1.1979, INTVL = 1, `*33.00`, `*12.10`, `[*] [3] [5] [.] [0] [1] [ENTER]`, SHIFT aceso `[LIST] [<SUN>] [ENTER]`; a primeira linha impressa é `C1 NATAL DRDT 03.02.1979 12.00`. **declarado**, conferido em segunda leitura: "The list will begin with 3.02.1979 :"; a segunda linha é `03.03.1979 12.00`. A data digitada, 3.1.1979, não é impressa porque `*35` = `35.01`. A primeira leitura dava o primeiro incremento como inferido.
- **declarado**, folha 354, só para a série 35: "35.00 is the cold-start value ... DR-70 will return to 35.00 if: a) Redefined by user ( * (shift) 3 5 . 0 0 ) b) Reset is pressed c) Machine is shut off." Para as demais séries **o manual não diz** se a regra vale ou não (folhas conferidas em segunda leitura: 352–356, que só dão os valores de partida a frio de 34 e 47).

## Séries 46 e 47: casas iguais

- **declarado**, folha 355 (p. AI-18): série 46 "is used only when series 47 is set to 47.01." `47.00`, partida a frio, é Porphyry; `47.01` é casas iguais. `46.00`: primeira casa igual à cúspide placidiana; `46.01`: "(user-defined) number in MEMory".
- Exemplo 1, folhas 355–356: dial em `PORPH`, `[TABLE] [HSE] [1] [ENTER]`; "You are working with * 47.00, the cold-start setting for series #47."
- Exemplo 2, folhas 356–357: `[*] [4] [7] [0] [1] [ENTER]`; cúspides de 30° a partir de `27<LEO>36`.
- Exemplo 3, folhas 357–358: `[*] [4] [6] [0] [1] [ENTER]`; `[MEM] [2] [.] [2] [0] [.] [3] [0] [ZOD] [ENTER]` "using 20 <TAU> 30 as his first house cusp" (primeira leitura). A segunda leitura transcreve o passo 5 da folha 358 como "MEM 20.30 ZOD ENTER"; a diferença está nas [pendências](pendencias.md).
- Resumo em caixa, folha 358 (p. AI-21): "1) Turn house knob to Porphyry 2) Set tissue 47 to 01 [*] 4 7 0 1 ENTER ... 3) Enter value in memory MEM (desired value for ascendant) ENTER 4) Set tissue 46 to 01 [*] 4 6 0 1 ENTER"; "Houses will now be 30° each with the 1st cusp being equal to the Placidean ascendant."

## Perguntas abertas desta parte

A segunda leitura respondeu a série 33 e deixou sem resposta do manual a série 01, os tecidos fora da tabela, a série inexistente, `*10` > `*11` e a reversão das séries que não a 35; ver [segunda leitura](segunda-leitura.md). As marcas dos asteroides, as duas listas de tecidos da série 01, a série 20 e a sequência de `MEM` do exemplo 3 estão nas [pendências](pendencias.md).
