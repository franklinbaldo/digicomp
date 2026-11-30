---
type: Documento
title: "Especificação do DR-70: pendências depois da segunda leitura"
description: "Lista de trabalho do que continua aberto na especificação do DR-70 depois da segunda leitura: leituras ainda incertas, itens inferidos de que a especificação depende, respostas parciais e observações novas, cada um com folha."
timestamp: 2026-11-29T23:30:00-04:00
estado: provisorio
---

# Pendências

Parte da [especificação operacional](README.md). É a lista de trabalho do que continua aberto. O que a segunda leitura resolveu, confirmou como inconsistência do manual ou deu como não respondido pelo manual está em [segunda leitura](segunda-leitura.md). Pela regra 3 do [roadmap](../roadmap.md), divergência se resolve olhando a imagem, nunca por cálculo.

## A. Leituras ainda incertas

Resolução tentada: segunda leitura a 400–600 dpi sobre scans de 300 dpi nativos.

| ID | Folha | Item e alternativas |
| --- | --- | --- |
| D03 | 244, 253, 262, 281, 293 | Ponto de `P.LONG`: ausente na 244, fraco na 262 e 281, com forma de vírgula na 281 (direita) e 293. Falha de impressão ou vírgula real. |
| D04 | 249 | Hora da DRDT: separadores como dois-pontos, o segundo com ponto inferior em vírgula, apóstrofo depois de 42. `5:48:42'` é o mais próximo; `5.48.42` e `5°48'42"` afastados. |
| D06 | 248–249, 296 | Sufixos `+` e `†`: só traço alto contra bolha; a atribuição do texto da folha 248 confere, mas cada carta isolada não se decide. |
| D17b | 342 | Marca depois de `56` (Pallas): `R` com cauda ou "ot"; depois de `18` (Juno): `R` pequeno. Comparar com "R indicates that it is retrograde" (f. 336). |

## B. Itens inferidos de que a especificação depende

Estes quatro itens são as [hipóteses de trabalho](hipoteses-de-trabalho.md) H1 a H4 (C02, C04, C10 e N01, nessa ordem). Ficam aqui só como referência cruzada; o tratamento de cada um está naquele documento.

| ID | Folha | Inferência e estado |
| --- | --- | --- |
| C02 | 194, 265, 353, 355, 357–358 | Último token do cabeçalho = formato numérico ativo. Nenhuma página o diz; `60B` nunca visto impresso. Ver [impressora](impressora.md). |
| C04 | 100, 239, 247 | Glifo invertido do nodo (`<SNODE>`) = nodo sul. O manual não nomeia o glifo; o círculo com cruz (`<POF>`) também não tem nome nem explicação (B05). |
| C10 | 259–262 | Um orbe único para todos os aspectos. O manual fala do orbe no singular e não diz mais. |
| N01 | 76, 82, 85 | Mês e dia digitados sem zero à esquerda: inferido dos exemplos de entrada; fora da lista da segunda leitura, não conferido. |

## C. Respostas parciais e pontos não alcançados

| ID | Folha | O que falta |
| --- | --- | --- |
| A16 | 196 | Conferir se existe uma página XIV-06 com outro conteúdo. |
| C07 | 78, 82, 98 | Só três folhas conferidas; a ausência de posição inicial do dial no resto do manual não foi estabelecida. |
| D05 | 253 | Ponto antes do ano invisível; nunca impresso ou apagado não se decide. |
| E05 | 93–95 | Folhas não conferidas para o sinal de menos da data antes de Cristo. |
| E11 | 234–298 | Arredondamento na impressora: só a primeira leitura do capítulo XIX registra a ausência. |
| E13 | XVI, XIX | Uso de MEM, DYF e INTVL: as seções XVI e XIX não foram lidas para isso; a folha 211 cobre a reformatação de MEM (E19). |
| E16 | 271 | `DIR` e `CONV`: a seção XIII, a que a folha 271 remete, não foi pesquisada. |
| E19 | 212 | Continuação do procedimento de MEM depois do passo b) da folha 211. |

## D. Observações novas da segunda leitura

| ID | Folha | Observação |
| --- | --- | --- |
| N02 | 304, 310, 341 | Duas listas de tecidos da série 01: "03 - Sets A-B-C-D to 'planet-select'" (f. 304; "0 1 0 3" na f. 310) e "01-08: Not yet programmed. 09: Asteroids" (f. 341). |
| N03 | 304, 341 | Série 20 só na Table 3 da folha 304 ("Used with *12 ... 00 = 0 (cold-start) 01 = 100 ..."), ausente da tabela da folha 341, que dá para a série 12 "00=100, cold-start". |
| N04 | 340, 342, 355 | Juno sai `10 03.18` no display (f. 340), e o seu glifo impresso (f. 342) tem a forma do de `H06` (f. 355); não conferido. |
