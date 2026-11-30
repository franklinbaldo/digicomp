---
type: Documento
title: "Especificação operacional do DR-70 (marco M1)"
description: "Apresentação da especificação operacional do DR-70 extraída do manual de 1978: grau de evidência, convenção de páginas, legenda de glifos e lista das partes."
timestamp: 2026-11-29T22:00:00-04:00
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

Nada foi acrescentado por conhecimento astronômico ou geral, e o manual não foi consultado diretamente.

**Todo o conteúdo desta pasta vem de leitura de passagem única por leitores automáticos. Nenhum item foi conferido por segunda leitura independente.** O critério de parada do M1 ("nenhum item inferido") ainda não foi atingido: os itens inferidos e incertos estão marcados e reunidos em [pendências](pendencias.md), que é a lista de trabalho da segunda leitura.

## Graus usados

| Marca | Significado |
| --- | --- |
| **declarado** | O manual afirma. Definições e regras vêm entre aspas, no inglês original, como a leitura as transcreveu. |
| **inferido** | O leitor deduziu de exemplos ou da disposição da página; o motivo é dado. |
| **incerto** | A leitura da imagem admite mais de uma forma; as alternativas são dadas. |

Um item sem marca explícita numa tabela herda o grau indicado no cabeçalho da tabela ou da seção. Nenhum grau foi promovido. Quando duas leituras divergem, ou o manual se contradiz, as duas formas ficam registradas e o caso vai para as pendências sem resolução.

## Como ler as referências de página

- "folha N" é a página do PDF, como no [índice de páginas](../manual-1978-indice.md).
- Entre parênteses vem a página impressa quando a leitura a dá: `(p. VII-06)`, `(p. AI-09)`.
- No capítulo XIX, a leitura registra que as folhas 234–298 correspondem às páginas impressas XIX-01 a XIX-65, consecutivas e sem lacuna; a folha é então 233 + n. No apêndice I, folha 338 é AI-01, e a folha é 337 + n, pela tabela de páginas da leitura.
- Referências cruzadas do próprio manual ("see section XV, pages 01-02") são citadas como impressas.

## Legenda de glifos

Os glifos seguem a notação entre ângulos das leituras.

| Notação | Significado |
| --- | --- |
| `<ARI>` `<TAU>` `<GEM>` `<CAN>` `<LEO>` `<VIR>` `<LIB>` `<SCO>` `<SAG>` `<CAP>` `<AQU>` `<PIS>` | Signos de Áries a Peixes, na ordem da fileira de luzes do display (folha 64) |
| `<SUN>` `<MOO>` `<MER>` `<VEN>` `<MAR>` `<JUP>` `<SAT>` `<URA>` `<NEP>` `<PLU>` | Sol, Lua, Mercúrio, Vênus, Marte, Júpiter, Saturno, Urano, Netuno, Plutão |
| `<NNODE>` | Nodo norte lunar ("Dragon's Head", "North lunar node key") |
| `<SNODE>` | Glifo invertido do nodo nas cartas impressas; o nome é inferência da leitura do capítulo XIX |
| `<POF>` | Glifo de círculo com X nas cartas impressas (a seção 3.4 da leitura o chama `<PFORT>`); ver [impressora](impressora.md) |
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
8. [Impressora](impressora.md): gramática do cabeçalho, rótulos, leiaute numérico, formato de data, CHART, TABLE, PRINT, LIST.
9. [Precisão e limites](precisao-e-limites.md): exatidão e faixas declaradas, limites de latitude das casas, tempos declarados.
10. [Pendências](pendencias.md): discrepâncias, itens inferidos e incertos, perguntas abertas.

As partes 1–2 e 5–6 foram divididas por responsabilidade para respeitar o limite de tamanho de arquivo do projeto.
