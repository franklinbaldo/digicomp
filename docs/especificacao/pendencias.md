---
type: Documento
title: "Especificação do DR-70: pendências para a segunda leitura"
description: "Discrepâncias internas do manual de 1978, conflitos entre leituras, itens inferidos, leituras incertas e perguntas abertas de que a especificação depende, cada um com folha."
timestamp: 2026-11-29T22:00:00-04:00
estado: provisorio
---

# Pendências

Parte da [especificação operacional](README.md). É a lista de trabalho da segunda leitura independente. Nada aqui foi resolvido; cada entrada registra as formas em disputa. Pela regra 3 do [roadmap](../roadmap.md), divergência se resolve olhando a imagem, nunca por cálculo.

## A. Discrepâncias dentro do manual

| ID | Folha | Discrepância |
| --- | --- | --- |
| A01 | 94 (p. VII-05) | Horário de verão: a regra diz "Subtract one hour"; o resumo para nascimentos a leste diz "+ one hour if DST in effect". |
| A02 | 65, 67, 78, 99, 131 | Sol natal de Alan Leo: display `5.14.53.04` (f. 65, 67) e `5.14.52.45` (f. 78, 99, 131); texto "14°53'04"" (f. 99, 131); 90-dial `44.52.45` no display e "44.53.04" na anotação (f. 131). |
| A03 | 79 | Lua natal: display `1 15.20`, roda desenhada "15 21". |
| A04 | 80, 127 | Conjunção Sol-Mercúrio no SCAN: `0 5.18` (f. 80) e `0 5.28` (f. 127). |
| A05 | 82, 88 | Sol progredido: `6.18.40.44` (f. 82) e `6.18.40.41` (f. 88). |
| A06 | 86–88 | Resultados de SCAN do texto (`0 0.12`, `- 120 0.39`, `- 45 0.02`) sem célula correspondente nas grades das folhas 87 e 88. |
| A07 | 56 | "Six lights will appear on the display"; o desenho mostra cinco. |
| A08 | 64–66 | "five different display formats"; seguem seis títulos de formato. |
| A09 | 67, 192 | Luz N/S para declinação "north of ecliptic" (f. 67); declinação medida do equador celeste (f. 192). |
| A10 | 52 | Limites de casas: "For latitudes above 66 deg, use PLACID" junto de "PLACID will display 'Error'"; sujeito de "it completely breaks down" acima de 73° não identificado. |
| A11 | 77, 190, 195 | Sul: modificador `SE` na entrada (f. 77, 190); `CHS` e sinal de menos, sem luz S, na troca de coordenadas (f. 195). |
| A12 | 61, 96–97 | Hemisfério: tabela com duas teclas, `NW` e `SE`; sequências com caixas `N`, `S`, `W`, `E`; texto "NW and/or SE". |
| A13 | 57, 79, 99 | Série de planetas: intervalo "(<MER> - <NNODE>)" (f. 57, 79) e "(<MOO> - <NNODE>)" (f. 99); a autoentrada mostra a Lua logo após o Sol. |
| A14 | 61, 83, 345 | Grafia `RECLL` (teclado) e `RECL` (sequências). |
| A15 | 61, 355, 357 | Grafia `HOUSE` (teclado) e `HSE` (apêndice). |
| A16 | 196 | Referência "page XIV-06" para CRD X; a informação está em XV-06 (f. 195). |
| A17 | 94 | Referência impressa "p. CC:04". |
| A18 | 126 | "on page 07 of section VIII" com lacuna antes do número. |
| A19 | 60 | Definições de A, B, C, D terminam em "see" sem alvo. |
| A20 | 47, 43 | Sumário sem seção XX, embora o prefácio (f. 43) diga "Section XX is a comprehensive index"; série "34, 34" repetida no sumário do apêndice. |
| A21 | 256, 259 | `P.LONG` na tabela de notação e nos fac-símiles; "P LONG" no texto tipografado; tecla `P LON`. |
| A22 | 98, 256 | Nomes do dial (`PLACID`, `MERID`, `PORPH`) e do cabeçalho (`PLAC`, `MER`, `PORP`). |
| A23 | 265 | Tabela de pontos médios "in the zodiac format" com cabeçalho `10B`, contra a leitura de que o token acompanha o formato. |
| A24 | 307, 332–336 | A folha 307 promete explicar os cabeçalhos numa "Part VI"; as folhas 332–336 não o fazem. |
| A25 | 78, 99 | Cúspide no display: `5 27.36` com espaço (f. 78) e `5.27.36` com ponto (f. 99). |
| A26 | 57 | Dragon's Head "20 deg 16" sem sinal de minuto; Vênus sem o travessão das demais linhas. |

## B. Conflitos entre leituras

| ID | Folha | Conflito |
| --- | --- | --- |
| B02 | 54, 63 | `A ORB`: uma tecla (leitura do teclado) ou duas, `[A]` e `[ORB]` (dúvida da leitura do prefácio). |
| B03 | 256 | Notação dos retornos: `<SUN>RTN` e `<MOO>RTN` (leitura do XIX) ou "RTN" sem glifo (leitura de formatos). |
| B04 | 194–195 | Persistência do formato numérico: folha 194 (leitura de coordenadas) ou "PDF 195 (XV-05 area)" (leitura de formatos). |
| B05 | 239, 247 | Glifo do círculo com X: `<POF>` na legenda da leitura do XIX, `<PFORT>` na sua seção 3.4. |

## C. Itens inferidos de que a especificação depende

| ID | Folha | Inferência e motivo |
| --- | --- | --- |
| C02 | 353, 355, 357–358 | Último token do cabeçalho = formato numérico ativo; deduzido da correlação com a tecla `ZOD`. `60B` é previsão sem observação. |
| C03 | 96–97 | Modificador de hemisfério vem depois dos dígitos e antes de ENTER; deduzido de dois exemplos. |
| C04 | 239, 247 | Nome `<SNODE>` do glifo invertido; o capítulo não o nomeia. |
| C05 | 57, 78 | Planetas que não o Sol exibidos como signo e graus.minutos; formato deduzido de exemplos. |
| C06 | 344 | Na matriz impressa, número de cima = graus e de baixo = minutos de orbe; a leitura do apêndice deduz de `-72 1.52` (f. 343). A folha 260 declara o mesmo para o capítulo XIX. |
| C07 | 98 | O dial não tem estado de partida a frio; é seletor físico. |
| C08 | 64–69 | Não há luz para base 10; deduzido da lista de luzes. |
| C09 | 354 | Linha `03.02.1979` como primeiro incremento da LIST. |
| C10 | 260 | Orbe único para todos os aspectos; deduzido da ausência de orbe por aspecto. |
| C11 | 198, 208 | Folha 208 para XVI-11, deduzida da numeração consecutiva. |

## D. Leituras incertas

| ID | Folha | Item e alternativas |
| --- | --- | --- |
| D01 | 242–293, 307–357 | Token `10B`: último caractere `B` ou `8`; `100` menos provável. |
| D02 | 298, 356 | Cabeçalhos de CHART sem token: ausência real ou token apagado ou cortado. |
| D03 | 244, 253, 262, 281, 293 | Ponto de `P.LONG` invisível ou com aspecto de vírgula. |
| D04 | 249 | Hora da DRDT `5?48?42'`: `5.48.42` ou `5°48'42"`. |
| D05 | 253 | `DRDT 08.10 1895` e `08.07 1895`: ponto antes do ano ausente ou apagado. |
| D06 | 248–249, 296–298 | Sufixos `+` e `†` difíceis de distinguir em várias cartas. |
| D07 | 60 | Geometria das células C1, C2 e ENTER; numeração de colunas da fileira 0. |
| D08 | 66, 77 | Natureza da marca de aceite `⌐` (lâmpada ou segmento); fora do diagrama A–N. |
| D09 | 95 | Posição da marca de aceite em relação ao sinal na hora negativa `- 0.43`. |
| D10 | 53, 346 | Desenho dos glifos de septil, quintil e sesquiquadratura. |
| D11 | 52 | Números 73 e 66 lidos sem ampliação. |
| D12 | 50, 51 | Ângulo "23 deg 26'" e "50.26"" lidos em resolução normal; o ayanamsha "23 deg 20' 56"" foi confirmado a 250 dpi só na folha 58. |
| D13 | 92, 131–132, 127 | Primeira caixa das sequências: `[o]`, outro ícone de SHIFT ou glifo do Sol. |
| D14 | 98 | Ponteiro do dial no exemplo um, entre KOCH e PORPH/REGIO. |
| D15 | 57 | Glifo do nodo no intervalo de planetas (nodo norte ou outro). |
| D16 | 353 | Signo da Lua no harmônico 9: Leão ou Câncer. |
| D17 | 342 | Glifos de signo de Juno e Vesta na tabela de asteroides; marca após `56` e `18`. |
| D18 | 344 | Texto do aviso "TABLE [ ] SCAN A" com glifo de planeta em branco. |
| D19 | 47 | Cabeçalho "v.5": "v." com mancha ou "v". |
| D20 | 60, 62 | Desenho do sinal de divisão de `PART`. |
| D21 | 131 | Glifos de Plutão (39.29) e Urano (71.20) na lista do 90-dial. |
| D22 | 49, 100 | Regra da terciária para datas fora do aniversário e dispensa de dados para cartas derivadas: resumidas pela leitura sem citação literal. |

## E. Perguntas abertas

| ID | Folha | Pergunta |
| --- | --- | --- |
| E01 | 341, 352 | Valor de partida a frio das séries `*01` e `*33`; deste depende a unidade do `INTVL` ao ligar. |
| E02 | 341, 346 | Comportamento com tecido fora da tabela, série inexistente ou `*10` maior que `*11`. |
| E03 | 354 | A regra de reversão ao desligar, RESET ou redefinição vale só para a série 35? |
| E04 | 338–342 | Comportamento de A–D com `*01` diferente de `01.09`. |
| E05 | 65 | Como se digita o sinal de menos de uma data antes de Cristo. |
| E06 | 85 | Regra para hora digitada sem segundos (`12.00`). |
| E07 | 48, 53, 90 | Como se endereçam as quatro cartas só com C1 e C2 e os tipos; o que acontece com uma terceira carta natal. |
| E08 | 56, 76 | Estado do SHIFT ao ligar. |
| E09 | 67, 70 | Lista das condições que acendem ERROR além de "procedural error". |
| E10 | 67 | Como o display mostra R/SR e R/SD com três luzes separadas. |
| E11 | 39, 57, 64 | Regra de arredondamento ou truncamento no display e na impressora; número de casas decimais além do limite de oito dígitos. |
| E12 | 51 | Sinal e ponto de partida da precessão do ayanamsha ("+/-" "as required"). |
| E13 | 58, 74 | Uso e formato de `MEM` ("any"), `DYF` e `INTVL` além do valor inicial. |
| E14 | 80 | Quais são as "three aspect functions" (só SCAN é nomeada na folha 80; ASP e A ORB pela tecla). |
| E15 | 286 | Significado do token `ST` no pré-cabeçalho de LIST e da hora `20°45'`. |
| E16 | 272 | Significado de `DIR` no cabeçalho de direções primárias e se há `CONV`. |
| E17 | 64–69 | Quais corpos além dos dez planetas e do nodo existem; asteroides só via `*01`. |
| E18 | 126, 128 | Diferença na segunda passagem pela "Line" no SCAN de pontos médios ("go by the first answer"). |
| E19 | 209 | Como se combina formato numérico em operações com MEM e operandos mistos (pp. XVI-11 a XVI-14 não transcritas). |
| E20 | 52 | Limites de latitude dos sistemas Koch, Porphyry, Regiomontanus e Campanus. |
| E21 | 39 | Faixa de datas que a máquina aceita, separada da faixa de exatidão. |
