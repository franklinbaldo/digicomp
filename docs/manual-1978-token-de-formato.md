---
type: Documento
title: "Manual de 1978: o último token do cabeçalho da impressora"
description: "O cabeçalho das tabelas impressas pelo DR-70 termina em 10B ou ZOD conforme o formato numérico ativo; fac-símiles, grau de cada leitura e o que isso prevê para a figura de Carlson."
timestamp: 2026-11-29T20:40:00-04:00
estado: provisorio
---

# O último token do cabeçalho da impressora

Fonte: [F19](sources.md), localizada pelo [índice de páginas](manual-1978-indice.md). "Folha" é a página do PDF.

## Achado

O cabeçalho das saídas das funções TABLE, LIST e PRINT tem um sexto campo, depois do sistema de casas. Nos fac-símiles do manual ele assume dois valores:

| Folha | Página impressa | Primeira linha do fac-símile | Contexto no manual |
| --- | --- | --- | --- |
| 258 | XIX-25 | `C1 NATAL TROP P.LONG PLAC 10B` | Tabela de cúspides `H01`–`H12`, Placidus |
| 353 | AI-16 | `C1 NATAL TROP P.LONG PLAC ZOD` | Harmônicos; a sequência de teclas da mesma página inclui `ZOD` |
| 358 | AI-21 | `C1 NATAL TROP P.LONG PORP ZOD` | Tabela de cúspides `H01`–`H12`, casas iguais sobre Porphyry |

A folha 199 (p. XVI-02) apresenta a tecla `10 B`: seleciona o formato numérico de base 10, que é o padrão ao ligar. O manual tem ainda um formato de base 60 e um formato zodiacal, cada um com tecla própria.

**Leitura proposta:** o sexto campo é o formato numérico ativo no momento da impressão.

## Grau de cada afirmação

- **Conferido em imagem por dois leitores:** as três primeiras linhas da tabela acima e a tecla `10 B` da folha 199. Nas folhas 353 e 358, em 200 dpi, o token é `ZOD` sem ambiguidade: os zeros da mesma impressão são cortados (`H01`, `20`) e o `O` de `ZOD` não é.
- **Passagem única, a reconferir no M2:** que todos os demais cabeçalhos de TABLE e LIST terminam em `10B`; que os cabeçalhos da função CHART não têm o sexto campo; que na folha 355 (AI-18) a mesma tabela Porphyry, sem tecla de formato, sai com `10B`; que a tabela da folha 358 segue a entrada `MEM 2.20.30 ZOD ENTER`.
- **Ambíguo:** em `10B`, o último caractere também admite `8`.
- **Inferência:** a ligação entre o token e o formato numérico. Nenhuma página a declara. A tabela de notação da impressora (folha 256) e o resumo de notação do capítulo XX (folha 336) não mencionam o campo. A folha 307 promete uma explicação dos cabeçalhos numa "Part VI" que não a traz.
- **Não testado:** não há fac-símile impresso com o formato de base 60, então `60B` no cabeçalho é previsão sem observação.

Contra a leitura proposta pesa um ponto: na folha 265 (XIX-32) há uma tabela de pontos médios legendada "Zodiac format" cujo cabeçalho foi transcrito com `10B`. Ou o token não acompanha o formato em toda função, ou a legenda descreve a apresentação dos valores e não a tecla pressionada. Fica em aberto.

## O que muda para a figura de Carlson

O [dossiê de hipóteses](carlson-1985-output-hypotheses.md) registrava a terminação do cabeçalho da figura como `200`, `ZOD` ou `Z00`, sem critério para decidir. O manual fornece três fatos que estreitam a questão, sem resolvê-la:

1. `ZOD` é um valor que o DR-70 efetivamente imprime nessa posição. `200` não aparece em nenhum cabeçalho lido.
2. A impressora distingue zero cortado de `O`. Uma leitura da figura de Carlson em resolução suficiente decide entre `200` e `ZOD` pelo corte dos caracteres.
3. `H01`–`H12` no formato `H01  = 27<LEO>36` só ocorre na função TABLE de cúspides. Se a figura for saída do DR-70, contém saída dessa função, não só da função CHART.

Isto é previsão para o marco M4 do [roadmap](roadmap.md), não veredito. `KOCH` continua atestado apenas na tabela de notação do manual, nunca em fac-símile, e a figura de Carlson continua fora do corpus.
