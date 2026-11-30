---
type: Documento
title: "Especificação operacional do DR-70 (marco M1)"
description: "Apresentação da especificação operacional do DR-70 extraída do manual de 1978: grau de evidência, convenção de páginas, legenda de glifos e lista das partes."
timestamp: 2026-11-30T00:10:00-04:00
estado: provisorio
---

# Especificação operacional do DR-70

Esta pasta é o produto do marco M1 do [roadmap](../roadmap.md): teclas, chaves e diais, formatos de entrada, programas, sistemas de casas, gramática da impressora, precisão e faixa de datas declaradas pelo fabricante. Descreve o comportamento que o manual de 1978 atribui ao aparelho, e não o aparelho em si.

## Fonte e grau de evidência

A única fonte é o manual F19 do [catálogo de fontes](../sources.md), classe **referência do fabricante** no roadmap. A especificação foi escrita só a partir das leituras de trabalho guardadas em [`data/manual-1978/leituras/`](../../data/manual-1978/leituras/):

- `m1-prefacio-secoes-i-ii-leitura-a.txt` (folhas 39–59);
- `m1-teclado-display-erro-leitura-a.txt` (folhas 60–75);
- `m1-secao-vi-basico-leitura-a.txt` (folhas 76–89);
- `m1-secao-vii-construcao-leitura-a.txt` (folhas 90–101);
- `m1-scan-dial90-coordenadas-leitura-a.txt` (folhas 126–133 e 190–197);
- `m1-apendice-funcoes-estrela-leitura-a.txt` (folhas 338–358);
- a seção 3, gramática de formato, de `xix-impressora-leitura-a.txt` (capítulo XIX);
- `formatos-numericos-leitura-a.txt` (formatos numéricos e último token do cabeçalho).

Os 83 itens da lista de pendências da primeira leitura passaram por uma segunda leitura independente, guardada em seis arquivos `m1-segunda-leitura-*.txt` na mesma pasta (folhas 39–75, 76–101, 102–233, 234–299 e 300–363). Esses leitores viram só as imagens das páginas, não a especificação. O resultado, item a item, está em [segunda leitura](segunda-leitura.md). Algumas correções foram verificadas pelo coordenador direto nas imagens e prevalecem sobre os arquivos.

Nada foi acrescentado por conhecimento astronômico ou geral.

O texto que não traz a nota "conferido em segunda leitura" vem de leitura de passagem única.

O que o manual declara e o que o projeto infere ficam separados. As quatro inferências de que a especificação depende estão em [hipóteses de trabalho](hipoteses-de-trabalho.md), cada uma com o que se sabe, o que se infere e o que a confirmaria ou derrubaria. As leituras incertas e as respostas parciais continuam em [pendências](pendencias.md).

## Graus usados

| Marca | Significado |
| --- | --- |
| **declarado** | O manual afirma. Definições e regras vêm entre aspas, no inglês original, como a leitura as transcreveu. |
| **inferido** | O leitor deduziu de exemplos ou da disposição da página; o motivo é dado. |
| **incerto** | A leitura da imagem admite mais de uma forma; as alternativas são dadas. |
| **inconsistência do manual** | O manual imprime duas formas incompatíveis; as duas ficam registradas com folha, sem escolha. |
| **o manual não diz** | A segunda leitura procurou e não achou resposta; as folhas conferidas são dadas. |

Um item sem marca explícita numa tabela herda o grau indicado no cabeçalho da tabela ou da seção. Um grau só passou a "declarado" quando a segunda leitura deu o item por resolvido; a nota "conferido em segunda leitura" o indica, e onde a segunda leitura contradisse a primeira fica uma linha dizendo o que a primeira lia.

## Como ler as referências de página

- "folha N" é a página do PDF, como no [índice de páginas](../manual-1978-indice.md).
- Entre parênteses vem a página impressa quando a leitura a dá: `(p. VII-06)`, `(p. AI-09)`.
- No capítulo XIX, a leitura registra que as folhas 234–298 correspondem às páginas impressas XIX-01 a XIX-65, consecutivas e sem lacuna; a folha é então 233 + n. No apêndice I, folha 338 é AI-01, e a folha é 337 + n, pela tabela de páginas da leitura.
- Na seção XX a relação não é constante: a folha 336 é a p. XX-37 e a folha 337 está em branco (verificado pelo coordenador nas imagens).
- Referências cruzadas do próprio manual ("see section XV, pages 01-02") são citadas como impressas.
- Sumário, **inconsistência do manual**: o prefácio diz "Section XX is a comprehensive index ." (folha 43, p. iii), mas o sumário da folha 47 termina em "XIX. Printer Functions", "Appendix I. Star ( * ) Functions" e "Index", sem numeral XX; a linha do apêndice imprime "Series 12, 30, 33, 34, 34, 35 ......... 15", com 34 repetido. O cabeçalho da folha 47 é "v.5", sem mancha (**declarado**, conferido em segunda leitura a 300 dpi).

## Legenda de glifos

Os glifos seguem a notação entre ângulos das leituras.

| Notação | Significado |
| --- | --- |
| `<ARI>` `<TAU>` `<GEM>` `<CAN>` `<LEO>` `<VIR>` `<LIB>` `<SCO>` `<SAG>` `<CAP>` `<AQU>` `<PIS>` | Signos de Áries a Peixes, na ordem da fileira de luzes do display (folha 64) |
| `<SUN>` `<MOO>` `<MER>` `<VEN>` `<MAR>` `<JUP>` `<SAT>` `<URA>` `<NEP>` `<PLU>` | Sol, Lua, Mercúrio, Vênus, Marte, Júpiter, Saturno, Urano, Netuno, Plutão |
| `<NNODE>` | Nodo norte lunar ("Dragon's Head", "North lunar node key") |
| `<SNODE>` | Glifo invertido do nodo nas cartas impressas; rótulo do projeto, o manual não o nomeia; ver [leiaute da impressão](impressora-leiaute.md) |
| `<POF>` | Glifo de círculo com cruz vertical (+) nas cartas impressas (a primeira leitura dizia X; a seção 3.4 dela o chama `<PFORT>`); rótulo do projeto, o manual não o nomeia nem o explica |
| `<CNJ>` `<OPP>` `<SQR>` `<TRI>` `<SXT>` `<Q>` `<SEP>` `<A08>` `<A09>` `<SSQ>` `<SQQ>` | Glifos de aspecto da impressora, códigos 01 a 11 da [tabela de aspectos](funcoes.md#aspectos) |
| `⌐` | Marca de aceite de entrada no display; ver [display](display.md) |
| `[o]` e `[-*-]` | Estado da tecla SHIFT nas sequências: normal (apagada) e acesa |
| `°` `'` `"` | Grau, minuto, segundo |

Sequências de teclas aparecem como `[KEY]`, com a legenda da tecla em inglês.

## Partes

1. [Teclado](teclado.md): tabela de teclas linha a linha, as duas legendas de cada tecla e a regra do SHIFT.
2. [Display](display.md): indicadores A–N, formatos de exibição, marca de aceite.
3. [Entrada de dados](entrada-de-dados.md): data, hora e ajuste para GMT, latitude, longitude, modificadores de hemisfério, número e tipo de carta, zodíaco, coordenada, dial de casas.
4. [Estado ao ligar](estado-ao-ligar.md): todos os valores de partida a frio e a carta de partida a frio.
5. [Funções](funcoes.md): tipos de carta, zodíacos, sistemas de casas, aspectos, orbes, SCAN, 90-dial.
6. [Coordenadas e formatos numéricos](coordenadas-e-formatos.md): coordenadas, CRD X, paralelos, formatos numéricos.
7. [Funções estrela](funcoes-estrela.md): tabela das séries `*` com valores, significados e partida a frio.
8. [Impressora](impressora.md): as quatro funções, gramática do cabeçalho, rótulos e último token.
9. [Leiaute da impressão](impressora-leiaute.md): formato de data, leiaute numérico, sufixos, carta em caixa, matrizes, exemplos de PRINT e LIST.
10. [Precisão e limites](precisao-e-limites.md): exatidão e faixas declaradas, limites de latitude das casas, tempos declarados.
11. [Segunda leitura](segunda-leitura.md): resultado da segunda leitura independente, item a item.
12. [Pendências](pendencias.md): o que continua aberto depois da segunda leitura.
13. [Hipóteses de trabalho](hipoteses-de-trabalho.md): as quatro inferências de que a especificação depende, separadas do que o manual declara.

As partes 1–2, 5–6 e 8–9 foram divididas por responsabilidade para respeitar o limite de tamanho de arquivo do projeto.
