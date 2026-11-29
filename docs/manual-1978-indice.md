---
type: Documento
title: "Manual do DR-70 (1978): índice de páginas"
description: "Mapa das 363 folhas do manual F19 por seção, com contagem de páginas que mostram teclas e saídas; produto do marco M0 do roadmap."
timestamp: 2026-11-29T20:00:00-04:00
estado: provisorio
---

# Manual do DR-70 (1978): índice de páginas

Fonte: [F19](sources.md). "Folha" é o número da página no PDF; o manual tem numeração impressa própria por seção (`XIX- 25`, `AI-05`). O índice completo, uma linha por folha, está em [`data/manual-1978/page-index.jsonl`](../data/manual-1978/page-index.jsonl).

## Como foi feito e o que vale

As 363 folhas foram renderizadas em imagem e lidas uma a uma por seis leitores automáticos em paralelo, uma única passagem. Cada linha registra página impressa, seção, tipo, resumo e três marcadores: teclas, saída da máquina, valor numérico.

Isto é **triagem**, não transcrição. Serve para localizar páginas; nenhum valor do índice entra em corpus. Dois limites conhecidos:

- O marcador de saída junta impressão em matriz de pontos e desenho do display. Separar um do outro é trabalho do marco M2.
- Os resumos não foram conferidos por segunda leitura. Vinte e cinco folhas foram marcadas com legibilidade regular, vinte delas no capítulo XIX, por causa do tamanho da matriz de pontos.

## Seções

| Seção | Folhas do PDF | Total | Com teclas | Com saída |
| --- | --- | --- | --- | --- |
| Capa e folhas iniciais | 1–4 | 4 | 0 | 0 |
| Primer: mapa natal, progressões secundárias, trânsitos (exemplo Jimmy Carter) | 5–37 | 33 | 28 | 28 |
| Prefácio e sumário | 39–47 | 9 | 1 | 0 |
| I. Charts, Zodiacs, Houses, Functions | 48–55 | 8 | 5 | 0 |
| II. Starting the DR-70 | 56–59 | 4 | 2 | 2 |
| III. Keyboard | 60–63 | 4 | 0 | 0 |
| IV. Display | 64–69 | 6 | 0 | 4 |
| V. Self-help e luz de ERROR | 70–75 | 6 | 5 | 0 |
| VI. Basics | 76–89 | 14 | 11 | 10 |
| VII. Chart construction | 90–101 | 12 | 6 | 5 |
| VIII. Chart analysis (ASP) | 102–111 | 10 | 9 | 7 |
| IX. AUTO-ENTER | 112–125 | 14 | 13 | 10 |
| X. SCAN | 126–129 | 4 | 2 | 2 |
| XI. 90-dial | 130–133 | 4 | 2 | 1 |
| XII. Derived charts | 134–157 | 24 | 4 | 4 |
| XIII. Primary Directions | 158–169 | 12 | 10 | 7 |
| XIV. Chart comparison | 170–189 | 20 | 15 | 2 |
| XV. Coordinates | 190–197 | 8 | 4 | 0 |
| XVI. Mathematical operations | 198–225 | 28 | 26 | 3 |
| XVII. Timesavers | 226–229 | 4 | 2 | 0 |
| XVIII. Mid-stream entry | 230–233 | 4 | 4 | 0 |
| XIX. Printer (CHART, TABLE, PRINT, LIST) | 234–299 | 66 | 44 | 42 |
| XX. Transit Search | 300–337 | 38 | 26 | 20 |
| Appendix I: Star * functions | 338–359 | 22 | 20 | 13 |
| Index | 360–363 | 4 | 0 | 0 |

Há 27 folhas em branco, quase todas versos de abertura de seção.

## Exemplos nomeados

- **Jimmy Carter:** exemplo do primer, folhas 5–37.
- **Alan Leo:** exemplo recorrente do corpo do manual, citado em 97 folhas, do capítulo IV ao apêndice.

Os dois mapas são a base natural do corpus de referência do M2. A partição entre desenvolvimento e holdout se define por folha, antes de comparar qualquer número.

## Onde está o que cada marco precisa

| Marco | Seções |
| --- | --- |
| M1, teclas e display | III, IV, V, apêndice I |
| M1, convenções de entrada | Primer, VI, VII, XV |
| M1, precisão e faixa de datas declaradas | Prefácio (folha 39) |
| M2, exemplos resolvidos | Primer, VI–XIV, XIX, XX |
| M4, gramática da impressora | XIX, XX (resumo de notação na folha 336), apêndice I série de impressora |
