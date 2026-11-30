---
type: Documento
title: "Especificação do DR-70: hipóteses de trabalho"
description: "As quatro inferências de que a especificação depende, separadas do que o manual declara: o que se observou, o que não se observou e o que confirmaria ou derrubaria cada uma."
timestamp: 2026-11-30T00:10:00-04:00
estado: provisorio
---

# Hipóteses de trabalho

Parte da [especificação operacional](README.md). O manual de 1978 não declara tudo de que uma reimplementação precisa. O que ele declara está nas outras partes, com a marca **declarado** e a citação. O que segue é o resto: quatro pontos, um deles já confirmado por observação, em que a especificação adota uma leitura que o manual não afirma.

Uma hipótese de trabalho pode ser usada nos marcos seguintes do [roadmap](../roadmap.md), desde que apareça rotulada como hipótese em todo lugar onde for usada, inclusive em código e em resultados. Um resultado que dependa de uma delas herda o grau **inferido**. Nenhuma vira fato por repetição; só por uma observação que a confirme.

## H1. O último token do cabeçalho é o formato numérico ativo

| | |
| --- | --- |
| **Sabemos** | Cabeçalhos de TABLE, LIST e PRINT terminam em `10B` ou em `ZOD`; os de CHART não têm o campo (folhas 242–298, 353–358). Os dois fac-símiles com `ZOD` seguem uma sequência com a tecla `ZOD` (folhas 353 e 357–358). A folha 357 imprime `PORP 10B`, manda pressionar `ZOD` e a impressão seguinte é `PORP ZOD`. O formato numérico persiste até ser trocado (folha 194). `10 B` é a tecla do formato de base 10, padrão ao ligar (folha 199). |
| **Inferimos** | Que o campo mostra o formato numérico ativo. |
| **Não sabemos** | O que se imprime com o formato de base 60: nenhum fac-símile o mostra. Nenhuma página define o campo. |
| **Confirmaria** | Uma impressão com `60B` no cabeçalho depois da tecla `60B`. |
| **Derrubaria** | Uma impressão com `ZOD` sem a tecla `ZOD` na sequência, ou com `10B` logo depois dela. |

Detalhe e histórico em [o último token do cabeçalho](../manual-1978-token-de-formato.md).

## H2. O glifo de nodo invertido é o nodo sul

**Estado em 30/11/2026: observada.** No [corpus de referência](../corpus-de-referencia.md), as cinco folhas de desenvolvimento com mapa em caixas trazem o glifo invertido no mesmo grau e minuto do nodo norte, em signo oposto. Deixa de ser hipótese de trabalho quanto à posição; o nome continua sendo do projeto.

| | |
| --- | --- |
| **Sabemos** | A tecla do nodo é descrita como "North lunar node key" e "refers to the north lunar node only" (folhas 62 e 77). Nas impressões aparece também um glifo igual ao do nodo, invertido (folhas 239, 247). |
| **Inferimos** | Que o glifo invertido representa o nodo sul. O rótulo `<SNODE>` é do projeto. |
| **Não sabemos** | O nome que o fabricante dá ao glifo. O manual não o nomeia. O mesmo vale para o círculo com cruz, rotulado `<POF>` pelo projeto. |
| **Confirmaria** | A posição impressa do glifo estar sempre a 180° da do nodo norte nos fac-símiles. É conferência do marco M2, não leitura de texto. |
| **Derrubaria** | Um fac-símile em que as duas posições não sejam opostas. |

## H3. Um único orbe vale para todos os aspectos

| | |
| --- | --- |
| **Sabemos** | O orbe ao ligar é de 10° (folhas 127 e 260). O manual fala do orbe sempre no singular e os exemplos o alteram com um único valor (folhas 259–262). |
| **Inferimos** | Que não há orbe por aspecto: o valor definido vale para todos. |
| **Não sabemos** | Se alguma função aplica internamente um orbe diferente a aspectos menores. O manual diz apenas que, dentro do orbe, os aspectos maiores têm precedência (folha 127). |
| **Confirmaria** | Tabelas de aspectos em fac-símile cujas células respeitem todas o mesmo limite. |
| **Derrubaria** | Uma célula de aspecto menor ausente dentro do orbe definido, ou presente fora dele. |

## H4. Mês e dia se digitam sem zero à esquerda

| | |
| --- | --- |
| **Sabemos** | Os exemplos de entrada digitam `8 . 7 . 1860` (folhas 76, 82, 85). A impressora mostra datas das duas formas: `8.7.1860` na linha `DATE` do cabeçalho de CHART e, com zero, em linhas `DRDT` e de LIST, como `09.11.1860` e `08.01.1895` (capítulo XIX, leitura única). |
| **Inferimos** | Que a entrada sem zero é a forma esperada. |
| **Não sabemos** | Se a máquina aceita também a entrada com zero à esquerda. Nenhum exemplo a mostra, e o item não passou pela segunda leitura. |
| **Confirmaria ou derrubaria** | Só um exemplar: é pergunta para a trilha humana (M6). |

Para a reimplementação a consequência é pequena: aceitar as duas formas não contradiz nenhuma observação.

## O que não é hipótese

Ficam fora desta lista, por já terem lugar próprio:

- **Inconsistências do manual** (15): o manual imprime duas formas e a especificação registra as duas. Ver [segunda leitura](segunda-leitura.md).
- **O que o manual não diz** (25): a especificação declara a lacuna e não a preenche. As duas de maior peso são a regra de arredondamento e a faixa de datas aceitas, que só os números dos fac-símiles podem responder, no marco M3.
- **Leituras incertas** (4): estão em [pendências](pendencias.md), com as alternativas.
