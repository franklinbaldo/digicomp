---
type: Documento
title: "Especificação do DR-70: resultado da segunda leitura"
description: "Resultado da segunda leitura independente dos 83 itens de pendência da especificação do DR-70, em quatro tabelas: resolvidas, inconsistências do manual, não respondidas pelo manual e ainda incertas."
timestamp: 2026-11-29T23:30:00-04:00
estado: provisorio
---

# Segunda leitura

Parte da [especificação operacional](README.md). Registra o que a segunda leitura independente fez com os 83 itens da lista de pendências da primeira leitura. O que continua aberto está em [pendências](pendencias.md).

## Fontes e método

Seis arquivos em [`data/manual-1978/leituras/`](../../data/manual-1978/leituras/): `m1-segunda-leitura-039-075a.txt`, `-039-075b.txt`, `-076-101.txt`, `-102-233.txt`, `-234-299.txt` e `-300-363.txt`. Cada leitor viu só as imagens das páginas, não a especificação, e deu por item um veredito com evidência literal e folha. As mudanças foram aplicadas nas partes da especificação, com a nota "conferido em segunda leitura".

Os scans são nativamente de 300 dpi. Recortes renderizados acima disso (400, 500 ou 600 dpi, como citam os leitores) não acrescentam detalhe; servem só para ampliar o que já está em 300 dpi.

Correções verificadas pelo coordenador nas imagens, que prevalecem sobre os arquivos:

- O resumo "D. Summary Of Printer Notation In TRANSIT SEARCH" está na folha 336 (p. XX-37), não na 337. A folha 337 está em branco.
- A regra de horário de verão com "+" para nascimentos a leste aparece duas vezes: na folha 94 e no primer, folha 9 ("+ Any special 'Savings-Time' that may be in effect"). É instrução ao operador para preparar a hora GMT, não comportamento da máquina: o aparelho recebe a hora já ajustada.

Sete itens receberam dois vereditos, um por parte da pergunta, e aparecem em duas tabelas com sufixo a ou b: A10, D17, E01, E03, E07, E12, E15. Contagem por veredito, contando as partes: 46 resolvidas, 15 inconsistências do manual confirmadas, 25 não respondidas pelo manual, 4 ainda incertas.

## Resolvidas

| ID | Folha | Resultado |
| --- | --- | --- |
| A08 | 64–66 | Cinco títulos numerados de formato; "6. Related Information" não é formato. |
| A10a | 52 | O sujeito de "it completely breaks down" acima de 73° é DALTON. |
| A11 | 77, 190, 195 | Dois mecanismos por contexto: `SE` na entrada; `CHS` e sinal de menos, sem luz S, no CRD X. |
| A12 | 61, 96–97 | Duas teclas, `NW` e `SE`; as caixas `N`, `S`, `W`, `E` são as mesmas teclas pelo sentido. |
| A13 | 57, 79, 99 | Sem conflito: 57 e 79 contam depois da Lua; 99 substitui a tecla do Sol. |
| A17 | 93–94 | Impresso "CC:04"; a nota de mesmo conteúdo está em VII-04, sem que o manual o diga. |
| A18 | 126 | Espaço em branco antes de "07"; nenhum caractere impresso. |
| A22 | 78, 98, 256 | Dois conjuntos de rótulos, do dial e do cabeçalho, ambos impressos. |
| A23 | 265 | Tabela "(Zodiac format)" imprime `10B`, sem tecla `ZOD` na sequência. |
| A24 | 307, 334–336 | A Part VI existe; o resumo VI.D está na folha 336 (p. XX-37) e não explica o token. |
| A26 | 57 | Omissões confirmadas como impressas: sem sinal de minuto no nodo, sem travessão em Vênus. |
| B02 | 54, 63 | `A ORB` é uma tecla só, sobre `-`. |
| B03 | 253, 256 | Retornos sempre com glifo: `<SUN>RTN`, `<MOO>RTN`. |
| B04 | 194 | Persistência do formato na folha 194 (p. XV-05), não na 195. |
| C03 | 96–97 | Os dois exemplos põem o modificador depois dos dígitos e antes de ENTER; regra geral não declarada. |
| C05 | 65, 99 | Declarado na folha 99: "Other planets are displayed in signs/degrees/minutes." |
| C06 | 260, 343–345 | Em cima graus, embaixo minutos de orbe, por três pares conferidos. |
| C09 | 354 | "The list will begin with 3.02.1979"; primeiro incremento declarado. |
| C11 | 198, 208 | A folha 208 traz impresso "XVI-11". |
| D01 | 242–293 | Token lido `10B` pela comparação com 0, 8 e B da folha 242. |
| D02 | 249, 253, 296, 298, 356 | Cabeçalhos de CHART sem token, sem traço de glifo. |
| D05 | 253 | Nenhum ponto visível antes do ano; ausência ou apagamento indistinguível. |
| D07 | 60 | Fileira 0 com sete células de c3 a c9; C1, C2 de uma fileira; ENTER em c8–c9. |
| D09 | 95 | Ordem: menos, marca de aceite elevada, `0.43`. |
| D10 | 53, 346 | Desenho de quintil, septil, quincunce e sesquiquadratura descrito; iguais nas duas folhas. |
| D11 | 52 | 73 e 66 claros. |
| D12 | 50, 51, 58 | "23°26'", "50.26" e "23°20'56"" legíveis. |
| D13 | 92, 100, 127, 131–132 | Primeira caixa é o ícone de SHIFT: normal em 92, 131, 132; aceso em 127. |
| D14 | 98 | Ponteiro entre PORPH e REGIO, mais perto de REGIO; legenda Regiomontanus. |
| D15 | 57, 62, 64 | Glifo do nodo norte, "North lunar node key". |
| D16 | 353 | Glifo de Leão, pela forma. |
| D17a | 342, 355, 358 | Glifos de Juno e Vesta iguais aos de `H06` e `H12`, só pela forma. |
| D18 | 344 | Glifo do planeta em branco no aviso. |
| D19 | 47 | "v.5", sem mancha. |
| D20 | 60, 62 | Óbelo (÷). |
| D21 | 131 | Urano em 71.20, Plutão em 39.29, pela forma. |
| D22 | 49, 100 | Duas frases citadas literalmente; "many" das cartas derivadas, não todas. |
| E01a | 304, 335 | `*33` parte de `33.00`, dias decimais, só na Table 3 da folha 304. |
| E03a | 354 | A regra de reversão está impressa só sob a série 35. |
| E07a | 48, 53, 90 | Quatro cartas = C1 ou C2 com NATAL ou tipo derivado. |
| E12a | 51 | Sinal impresso "±"; partida do valor de partida a frio ou do usuário; 1900 é a data de referência. |
| E14 | 80, 102 | As três funções são ASP, A ORB e SCAN. |
| E15a | 286, 298 | Hora impressa `20°45'`, com sinal de grau. |
| E17 | 64, 69 | Dez planetas e nodo; asteroides só pelas luzes A–D. |
| E18 | 128 | O manual dá só a instrução "go by the first answer". |
| E19 | 208–211 | Regras das pp. XVI-11 a XVI-14 transcritas; a folha 212 não foi lida. |

## Inconsistências do manual confirmadas

| ID | Folha | Resultado |
| --- | --- | --- |
| A01 | 94, 9 | Horário de verão: "Subtract one hour" e resumo oeste com "-"; resumo leste e primer com "+". |
| A02 | 65, 67, 78, 99, 131 | Sol `5.14.53.04` (65, 67) e `5.14.52.45` (78, 99, 131); 90-dial `44.52.45` contra "44.53.04". |
| A03 | 79, 131 | Lua `1 15.20` no display e na folha 131; roda desenhada 15 21. |
| A04 | 80–81, 127 | Sol-Mercúrio `0 5.18` (80, 81) e `0 5.28` (127). |
| A05 | 82, 87 | Sol progredido `6.18.40.44` (82) e `6.18.40.41` (87, não 88). |
| A06 | 86–88 | Resultados do texto ausentes das grades. |
| A07 | 56–57 | "Six lights" e cinco luzes desenhadas e nomeadas. |
| A09 | 67, 192 | Declinação "north of ecliptic" e "of the celestial equator". |
| A10b | 52 | "use PLACID" acima de 66° e PLACID pode mostrar "Error". |
| A14 | 60–61, 72–74, 83, 345 | `RECLL` e `RECL`. |
| A15 | 60–61, 78, 355, 357 | `HOUSE` e `HSE`. |
| A16 | 195–196 | Referência "XIV-06" para a página XV-06. |
| A20 | 43, 47 | Seção XX anunciada e ausente do sumário; "34, 34" repetido. |
| A21 | 256–259, 265 | `P.LONG` na notação; "P LONG" e "P LON" no texto. |
| A25 | 78, 99 | Cúspide `5  27.36` com espaço e `5.27.36` com ponto. |

## Não respondidas pelo manual

| ID | Folhas conferidas | Resultado |
| --- | --- | --- |
| A19 | 60, 74 | As definições de A–D terminam em "see"; o alvo não é dito. |
| B05 | 239, 247, 256 | O glifo de círculo com cruz não tem nome; `<POF>` e `<PFORT>` não são do manual. |
| C02 | 256, 259, 307, 332–358 | Nenhuma página diz o que é o último token; `ZOD` só depois da tecla `ZOD`; `60B` nunca visto. |
| C04 | 239, 247, 256 | O glifo invertido do nodo não tem nome. |
| C07 | 78, 82, 98 | Nenhuma posição de partida a frio do dial. |
| C08 | 60, 64, 68 | O diagrama não tem luz de base 10; nenhuma frase o diz. |
| C10 | 259–262 | Orbe dito no singular; nenhuma frase sobre orbe por aspecto. |
| D08 | 64, 66, 77 | Lâmpada ou segmento não é dito. |
| E01b | 304, 338–343, 352 | Valor de partida a frio de `*01`. |
| E02 | 338–358 | Tecido fora da tabela, série inexistente, `*10` > `*11`. |
| E03b | 352–356 | Se a reversão vale para outras séries. |
| E04 | 338–343 | A–D com `*01` diferente de `01.09`. |
| E05 | 60, 62, 65, 91, 92 | Como se digita o menos de data antes de Cristo. |
| E06 | 77, 85, 93–96, 99 | Hora sem segundos. |
| E07b | 48, 53, 90 | Terceira carta natal. |
| E08 | 56, 76, 100 | SHIFT ao ligar. |
| E09 | 67, 70–73 | Condições de ERROR além de "procedural error". |
| E10 | 64, 67 | Como R/SR e R/SD aparecem com três luzes. |
| E11 | 39, 57, 64, 65 | Arredondamento, truncamento e casas decimais no display. |
| E12b | 51 | Qual sinal vale para qual data. |
| E13 | 58, 74 | Uso e formato de MEM, DYF e INTVL além do valor inicial. |
| E15b | 286 | Significado de `ST`. |
| E16 | 271–272 | Significado de `DIR`; `CONV` não aparece. |
| E20 | 48, 52 | Limites de Koch, Porphyry, Regiomontanus, Campanus. |
| E21 | 39, 65 | Faixa de datas aceita. |

## Ainda incertas

| ID | Folha | Resultado |
| --- | --- | --- |
| D03 | 244, 253, 262, 281, 293 | Ponto de `P.LONG` ausente, fraco ou com forma de vírgula conforme a folha. |
| D04 | 249 | Separadores da hora DRDT como dois-pontos; nem `5.48.42` nem `5°48'42"`. |
| D06 | 248–249, 296 | `+` e `†` não se decidem por carta isolada. |
| D17b | 342 | Marcas depois de `56` (`R` ou "ot") e de `18` (`R` pequeno). |

## Conferência adicional do coordenador

- **N05, folha 357 (p. AI-20):** a sequência do passo 5 é `[MEM] [2] [.] [2] [0] [.] [3] [0] [ZOD] [ENTER]`, lida na imagem em 150 dpi. A primeira leitura estava certa; "MEM 20.30" foi leitura parcial da segunda.

