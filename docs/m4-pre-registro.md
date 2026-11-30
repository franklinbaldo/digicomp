---
type: Documento
title: "M4: pré-registro do teste da figura de Carlson"
description: "O que a gramática da impressora e o modelo numérico do DR-70 preveem para a figura 1 de Carlson (1985), e o que contaria como compatível, específico ou incompatível, escrito antes de examinar a figura."
timestamp: 2026-11-30T14:00:00-04:00
estado: provisorio
---

# M4: pré-registro do teste de Carlson

Marco M4 do [roadmap](roadmap.md). Pela regra 6, a figura só é confrontada depois de formato e modelo numérico estarem fixados sem ela. Estão: a [gramática da impressora](especificacao/impressora.md) e os [resultados do M3](m3-resultados.md). Este documento foi commitado antes de o coordenador abrir qualquer imagem da figura.

## O que já se sabe da figura

Pelo que o repositório registrava antes do manual, sem olhar a imagem nesta frente: a figura 1 de Carlson traz um cabeçalho lido como `C1 NATAL TROP P LONG KOCH 200`, com o último token em dúvida entre `200`, `ZOD` e `Z00`, e campos `H01` a `H12`. O artigo diz que os mapas do experimento foram construídos com o DR-70; não diz que a figura é impressão direta.

## Pergunta

A figura é compatível com saída da impressora do DR-70? E é específica dela, ou outro programa da época produziria o mesmo?

## Previsões de formato

Cada uma decorre do manual e pode falhar.

| | Previsão | Folha de apoio |
| --- | --- | --- |
| F1 | O cabeçalho tem seis campos nesta ordem: número do mapa, tipo, zodíaco, coordenada, sistema de casas, token final | 242, 258 |
| F2 | O token final é `10B` ou `ZOD`. Os zeros impressos têm corte e a letra `O` não tem; em `ZOD` nenhum caractere tem corte | 353, 357, 358 |
| F3 | A coordenada se imprime `P.LONG`, com ponto, que pode estar fraco | 242, 259 |
| F4 | Uma lista `H01` a `H12` vem com segunda linha de cabeçalho `H01` e linhas na forma `H01 = 27<LEO>36`: dois dígitos de grau, glifo do signo, dois dígitos de minuto | 258, 355 |
| F5 | Cabeçalho com token final e lista `H01`–`H12` são saída da função TABLE. Um mapa em caixas, se houver, é saída de CHART, com cabeçalho próprio sem o token e linhas `DATE … GMT …` e `LAT … LONG …` | 240, 258 |
| F6 | `KOCH` é a abreviatura do sistema de casas de Koch na tabela de notação | 256 |

## Previsões internas, sem efeméride

| | Previsão |
| --- | --- |
| I1 | As cúspides opostas diferem exatamente 180°: `H07` tem o grau e o minuto de `H01` no signo oposto, e assim para os outros cinco pares |
| I2 | Os signos das doze cúspides avançam na ordem do zodíaco |

## Previsões numéricas

Só se a figura trouxer data, hora e lugar legíveis.

| | Previsão | Tolerância |
| --- | --- | --- |
| N1 | `H10` e `H01` coincidem com o Meio do Céu e o Ascendente calculados para a data, a hora GMT e o lugar impressos, com longitude oeste positiva | 2', a do M3 para cúspides |
| N2 | As cúspides intermediárias coincidem com o sistema de Koch | 2' |
| N3 | Se houver posições de planetas com rótulo legível, coincidem com a longitude aparente do comparador dentro da tolerância de cada corpo no M3 | por corpo |

N2 usa uma implementação de Koch conferida antes contra uma biblioteca independente. Se não houver biblioteca disponível, N2 fica `NOT_RUN`.

Se a figura não trouxer entradas legíveis, N1 a N3 ficam `NOT_RUN` e o veredito se apoia só em formato e teste interno.

## Leitura da figura

Dois leitores independentes transcrevem a figura no mesmo formato JSON do [corpus](corpus-de-referencia.md), sem ver este documento nem o manual. O token final é lido por descrição da forma de cada caractere, comparando com os zeros e as letras do resto da mesma figura. Divergência se resolve pela imagem; o que a imagem não decide fica incerto.

A cópia usada é registrada com URL e SHA-256. Se houver mais de uma cópia, vale a de melhor resolução, e a outra serve de conferência.

## Veredito

| Veredito | Condição |
| --- | --- |
| **Incompatível** | Falha alguma previsão de formato ou interna que a imagem permita ler sem dúvida, ou N1 falha com entradas legíveis |
| **Compatível** | Nenhuma previsão legível falha |
| **Específico** | Compatível, e a figura mostra ao menos dois traços que o manual atesta e que os controles do repositório não mostram em outro programa da época: o token `10B` ou `ZOD` na sexta posição, o zero com corte ao lado de `O` sem corte, e a lista `H01 = …` |

Os controles são as saídas de outros programas já catalogadas: [Hewitt/Matrix](hewitt-matrix-software-output-control.md), [ACS](acs-comparator-provenance.md) e os [contemporâneos](astro-software-contemporaries.md). Só contam os que trazem fac-símile de saída. Se nenhum trouxer, "específico" fica **não avaliável** e o veredito máximo é "compatível".

## O que nenhum veredito diz

- Que a figura seja impressão direta, sem montagem ou redesenho. Compatibilidade de formato e de números não exclui recomposição fiel.
- Que os mapas do experimento tenham sido calculados corretamente. Isso é outra pergunta.
- Qualquer coisa sobre um exemplar. O oráculo é o manual, classe referência do fabricante.

A [hipótese H1](especificacao/hipoteses-de-trabalho.md) entra em F2 como hipótese: se o token da figura for `ZOD`, isso é coerente com H1 e não a prova.
