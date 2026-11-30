---
type: Documento
title: "M3: pré-registro do confronto numérico"
description: "Perguntas, dados, comparador, variantes e critérios de refutação do marco M3, escritos e commitados antes de calcular qualquer resíduo contra uma efeméride moderna."
timestamp: 2026-11-30T12:00:00-04:00
estado: provisorio
---

# M3: pré-registro

Este documento fixa o que será testado no marco M3 do [roadmap](roadmap.md) e o que contará como refutação. Foi commitado antes de o comparador ser instalado e antes de qualquer resíduo ser calculado. Mudança posterior entra como seção datada no fim, nunca por edição do que está acima.

## Pergunta

Como o DR-70 chega às posições que imprime: que referencial usa, como arredonda, e com que perfil de erro por corpo. A pergunta não é quão preciso ele é. Pela regra 5 do roadmap, a diferença para uma efeméride moderna é comportamento a reproduzir.

## O que já foi visto

O coordenador já leu os valores impressos do conjunto de desenvolvimento ao montar o [corpus](corpus-de-referencia.md), e os pares de nodos de cinco folhas do holdout. Nenhum resíduo foi calculado. Uma observação feita nessa leitura fica declarada porque antecipa uma das perguntas: na folha 281 o nodo passa de `17<VIR>27` em 1º de março de 1979 para `17<VIR>28` em 2 de março.

## Dados

Entram as saídas de TABLE e LIST do conjunto de desenvolvimento, em que o corpo vem impresso ao lado do valor e os dois leitores concordam no rótulo. As entradas vêm do manual, pelas [leituras](../data/manual-1978/leituras/) do capítulo XIX e da seção VI.

| Caso | Folha | Instante digitado (GMT) | Lugar | Conteúdo | Posições |
| --- | --- | --- | --- | --- | --- |
| T1 | 257 | 7 ago 1860, 5:51:35 | não usado | Sol, Lua, planetas, nodo | 11 |
| T2 | 258 | 7 ago 1860, 5:51:35 | 51°29'30"N, 0°00'30"W | Cúspides Placidus | 12 |
| T3 | 246 | 7 ago 1895, 12:00 | não usado | Sol, Lua, planetas, nodo | 11 |
| T4 | 276 | 1º e 2 fev 1979, 12:00 | não usado | Sol, com segundos | 2 |
| T5 | 277 | 26 mar 1979, 12:00 | não usado | Lua | 1 |
| T6 | 279 | 26 mar 1979, 12:00 | 42°30'N, 76°30'W | Ascendente | 1 |
| T7 | 281 | 1º e 2 mar 1979, 12:00 | não usado | Sol, Lua, planetas, nodo | 22 |
| T8 | 355 | 7 ago 1860, 5:51:35 | 51°29'30"N, 0°00'30"W | Cúspides Porphyry | 12 |
| T9 | 342 | 7 ago 1860, 5:51:35 | não usado | Ceres, Pallas, Juno, Vesta | 4 |

São 76 posições. Ficam fora as folhas 353 (harmônico, derivado do Sol), 357 e 358 (casas iguais, derivadas de um valor), que não são posições de efeméride; entram só no teste interno das casas.

As datas são lidas no calendário gregoriano e a hora digitada como tempo universal, salvo o que a pergunta 2 testa.

## Comparador

Efemérides JPL DE440s pelo Skyfield. Se o arquivo não puder ser baixado neste ambiente, PyEphem, que não precisa de arquivo de dados; o relatório dirá qual foi usado. Para os asteroides, o que o comparador disponível oferecer; se nada oferecer, o caso T9 fica `NOT_RUN`.

O comparador mede. Nenhum valor do corpus é alterado por causa dele.

## Perguntas, na ordem

### 1. Arredondamento dos minutos

Teste interno, sem efeméride. O Sol sai com segundos nas tabelas e só com minutos nos mapas em caixas do mesmo mapa. Compara-se o minuto do Sol no mapa em caixas com o valor em segundos da tabela, nos pares de desenvolvimento em que os dois existem (por exemplo folhas 240 e 257).

- **Truncamento** prevê o mesmo minuto da tabela.
- **Arredondamento** prevê o minuto seguinte quando os segundos são 30 ou mais.

Decide-se pela regra que todos os pares com segundos de 30 ou mais confirmarem. Se não houver par com segundos de 30 ou mais, ou se os pares se contradisserem, a pergunta fica **indecidida** e as perguntas seguintes são avaliadas sob as duas regras.

### 2. Escala de tempo

A hora digitada é tempo universal ou tempo de efemérides? A diferença entre as duas é de cerca de 50 segundos em 1979 e menos de 10 em 1860 e 1895. Em 50 segundos o Sol anda cerca de 2" e a Lua menos de meio minuto de arco.

Só os seis valores do Sol com segundos (T1, T3, T4, T7) podem decidir. Decide-se por uma escala se, sob o referencial escolhido na pergunta 3, o resíduo médio do Sol em 1979 ficar a menos de 1" de zero numa escala e a mais de 1,5" na outra. Fora disso, **indecidida**. É o desfecho que espero.

### 3. Referencial

Quatro variantes da longitude eclíptica geocêntrica do Sol:

| Variante | Equinócio | Aberração |
| --- | --- | --- |
| A | verdadeiro da data (com nutação) | sim |
| B | médio da data (sem nutação) | sim |
| C | verdadeiro da data | não |
| D | médio da data | não |

Para cada variante calcula-se o maior resíduo absoluto nos seis valores do Sol com segundos. Vence a variante de menor máximo, se esse máximo for de 5" ou menos e o da segunda colocada for pelo menos o dobro. Senão, **empate** entre as que ficarem a menos do dobro da melhor, e as perguntas seguintes usam a variante A, que é a convenção das efemérides impressas da época.

### 4. Perfil por corpo

Sob a regra da pergunta 1 e o referencial da pergunta 3, calcula-se o resíduo de cada posição dos casos T1, T3, T5 e T7. Com saída em minutos, o resíduo de uma posição é um intervalo de um minuto de largura, não um número.

A precisão que o fabricante declara na folha 39 entra como **previsão**, e cada uma é refutada por corpo:

| Corpo | Previsão do fabricante | Refutada se |
| --- | --- | --- |
| Sol | até 2" | algum valor com segundos diferir mais de 2" |
| Lua | até 40" | o intervalo de alguma posição ficar todo fora de ±40" |
| Mercúrio a Netuno | até 1' | o intervalo de alguma posição ficar todo fora de ±1' |
| Plutão | o fabricante diz não ter certeza | não há previsão a refutar; o resíduo é só relatado |
| Asteroides | até 30' entre 1928 e 1998 | fora da faixa de datas declarada; só relatado |

A refutação é **por corpo**. Um corpo fora da previsão não invalida os outros. Plutão e os asteroides são relatados à parte e não entram em nenhum veredito.

Se o resíduo da Lua passar de 5', verifica-se, como conferência secundária e rotulada, se uma posição topocêntrica o explica.

### 5. Nodo

Duas candidatas: nodo médio e nodo verdadeiro. Vence a que ficar a 2' ou menos nas quatro posições de nodo (T1, T3 e as duas de T7), se a outra passar de 5' em pelo menos uma. Senão, **empate**.

### 6. Casas

- **Teste interno, Porphyry (T8):** as cúspides intermediárias devem dividir em três partes iguais o arco entre as cúspides angulares impressas. Tolerância de 1' por cúspide, pelo arredondamento.
- **Teste interno, casas iguais (folha 357):** todas as cúspides no mesmo grau e minuto do Ascendente de T2.
- **Contra o comparador, Placidus (T2) e Ascendente (T6):** tempo sideral local e obliquidade da data, Placidus pela definição de semiarco. Relata-se o resíduo de cada cúspide. As angulares (1 e 10) testam o tempo sideral e a convenção de longitude; as intermediárias testam o método. Uma variante é rejeitada se alguma cúspide diferir mais de 2'.

## Holdout

O holdout só é aberto depois de as perguntas 1 a 5 terem resposta escrita.

Das folhas do holdout, só 297 e 298 trazem posições de efeméride em datas novas (mapas de 1979, com data e hora no cabeçalho). As demais são derivadas do mapa natal já usado (251, 253, 356) ou não têm posições (282), e não contam como teste independente.

- **Entram:** as posições das folhas 297 e 298 em que os dois leitores concordam num rótulo de planeta. Cúspides e nodos ficam fora; os nodos já foram vistos.
- **Previsão:** cada posição coincide com o comparador, sob a regra e o referencial escolhidos, dentro da tolerância do corpo. A tolerância de cada corpo é o maior resíduo absoluto que ele teve no desenvolvimento, mais meio minuto.
- **Desfecho:** o modelo **passa** se todas as posições testadas ficarem dentro da tolerância. Se alguma ficar fora, relata-se qual corpo, e o modelo **não passa** para esse corpo.

## O que conta como resultado

Cada pergunta termina em um de três estados: decidida, empate ou indecidida. "Nenhuma variante serve" é resultado válido e é relatado como tal. O produto do M3 é a tabela desses estados, os resíduos por corpo e o desfecho do holdout, não um veredito único.

## Limites

- Quase todo o corpus é um mapa de 1860 e seus derivados. A dependência do tempo é testada por três datas: 1860, 1895 e 1979.
- São 76 posições, 54 delas de Sol, Lua, planetas e nodo. É pouco para distinguir teorias planetárias próximas; basta para referencial, arredondamento e ordem de grandeza do erro.
- As [hipóteses de trabalho](especificacao/hipoteses-de-trabalho.md) H1, H3 e H4 não entram em nenhum cálculo deste marco.
- Classe de evidência: referência do fabricante. O que o M3 concluir vale para o comportamento documentado no manual de 1978, não para um exemplar.
