---
type: Documento
title: "M3: resultados do confronto numérico"
description: "Respostas às perguntas do pré-registro do M3 no conjunto de desenvolvimento, escritas antes de abrir o holdout, e o desfecho do holdout."
timestamp: 2026-11-30T13:00:00-04:00
estado: provisorio
---

# M3: resultados

Segue o [pré-registro](m3-pre-registro.md), commitado antes de o comparador ser instalado. Os números saem de `tools/m3_residuos.py` sobre o [corpus de referência](corpus-de-referencia.md).

**Comparador usado:** JPL DE440s (SHA-256 `c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2`) pelo Skyfield 1.55. O arquivo não entra no repositório.

**Convenção:** `d` é o valor impresso menos o do comparador. Para uma posição impressa só em minutos, o valor da máquina está em algum ponto de um intervalo de um minuto, e o resíduo é o intervalo `[d, d+1)` se a máquina trunca.

## Um erro meu, corrigido antes das respostas

A primeira execução emparelhava posições e datas pela ordem crescente do valor. Isso inverteu os dois dias de março de 1979 para os corpos retrógrados e produziu resíduos falsos de 4' em Júpiter e Saturno. A causa era o corpus: `montar_corpus.py` ordenava as posições pelo texto e perdia a sequência das tabelas. Corrigi o corpus para guardar a ordem de leitura e o emparelhamento para usá-la. Nenhum valor lido mudou. Os números abaixo são da execução corrigida.

## Parte 1: desenvolvimento

Escrita e commitada antes de qualquer cálculo sobre o holdout.

### Pergunta 1, arredondamento: decidida, truncamento

Em cinco pares o Sol tem 30 segundos ou mais na linha com segundos e aparece no mapa em caixas com o mesmo minuto, não o seguinte:

| Folha | Linha com segundos | No mapa |
| --- | --- | --- |
| 240 | `14<LEO>52 45` | `14<LEO>52` |
| 248 | `14<LEO>52 45` | `14<LEO>52` |
| 249 | `18<VIR>40 44` | `18<VIR>40` |
| 252 | `15<GEM>00 41` | `15<GEM>00` |
| 296 | `01<ARI>25 56` | `01<ARI>25` |

A folha 248 é cópia reduzida da 240, então são quatro pares independentes. Nenhum par contradiz.

**Alcance:** o teste vale para o Sol nos mapas. Um achado não previsto, mais abaixo, sugere que não se estende aos planetas.

### Pergunta 3, referencial: decidida, variante A

Resíduo do Sol em segundos de arco, nos seis valores com segundos:

| Variante | Maior resíduo absoluto, hora como TT | Hora como UT |
| --- | --- | --- |
| A, equinócio verdadeiro com aberração | 1,41 | 3,49 |
| B, equinócio médio com aberração | 16,02 | 15,66 |
| C, equinócio verdadeiro sem aberração | 22,08 | 24,16 |
| D, equinócio médio sem aberração | 24,88 | 26,96 |

A variante A fica abaixo de 5" e as outras passam de quatro vezes o valor dela, nas duas escalas de tempo. O DR-70 imprime longitude **aparente**: equinócio verdadeiro da data, com nutação e aberração.

### Pergunta 2, escala de tempo: indecidida pela regra, por 0,02"

Resíduo médio do Sol em 1979, variante A: **−1,02"** com a hora lida como tempo de efemérides e **−3,11"** como tempo universal. A regra pedia menos de 1" numa escala e mais de 1,5" na outra. A segunda condição se cumpre; a primeira falha por dois centésimos de segundo de arco. Pela regra escrita, fica **indecidida**.

O que os dados mostram, sem mudar o veredito: nas datas de 1860 e 1895, em que as duas escalas diferem menos de 10 segundos, os resíduos são de +0,1" a +0,8" nas duas. Em 1979, em que diferem 50 segundos, ler a hora como tempo de efemérides reduz o resíduo de cerca de 3" para cerca de 1". É o padrão esperado de uma máquina que trata a hora digitada como tempo de efemérides.

### Pergunta 4, perfil por corpo

| Corpo | Previsão do fabricante | Desfecho |
| --- | --- | --- |
| Sol | até 2" | **Depende da pergunta 2.** Com a hora como TT o maior resíduo é 1,41" e a previsão se sustenta. Com a hora como UT os quatro valores de 1979 ficam entre 2,9" e 3,5" e a previsão é refutada |
| Lua | até 40" | Não refutada: nenhum dos quatro intervalos fica todo fora de ±40" |
| Mercúrio a Netuno | até 1' | Não refutada: nenhum dos 28 intervalos fica todo fora de ±1' |
| Plutão | sem previsão | Relatado: `d` entre −0,80' e −0,08' nas quatro posições |
| Asteroides | fora da faixa declarada | `NOT_RUN`: o DE440s não traz asteroides |

Nos 28 valores de Mercúrio a Netuno, `d` vai de −0,88' a +0,90', com média de +0,05'.

**Achado não previsto.** Uma máquina exata que truncasse os minutos daria `d` entre −1' e 0, com média de −0,5'. Uma que arredondasse daria `d` entre −0,5' e +0,5', com média zero. A média observada, +0,05', é a do arredondamento. Isto não estava entre as perguntas e não tem critério pré-registrado; fica como observação. A leitura que proponho, como **inferência**: os planetas saem arredondados ao minuto, com erro próprio de até cerca de meio minuto, e o truncamento da pergunta 1 é do Sol, cujo valor com segundos perde os segundos ao entrar no mapa.

### Pergunta 5, nodo: decidida, nodo verdadeiro

| Data | Impresso | Contra o nodo médio | Contra o nodo verdadeiro |
| --- | --- | --- | --- |
| 7 ago 1860 | `01<AQU>58` | +45,8' | +0,3' |
| 7 ago 1895 | `12<PIS>57` | −79,8' | +0,8' |
| 1º mar 1979 | `17<VIR>27` | −37,5' | −1,3' |
| 2 mar 1979 | `17<VIR>28` | −33,4' | −0,9' |

Os valores são o extremo inferior `d` do intervalo. O nodo verdadeiro fica a menos de 2' nas quatro; o médio passa de 30' em todas.

### Pergunta 6, casas

- **Porphyry, teste interno (folha 355):** as quatro cúspides intermediárias ficam a −0,33' e −0,67' da trissecção exata dos arcos entre as angulares impressas. Dentro da tolerância de 1'.
- **Casas iguais, teste interno (folha 357):** as doze cúspides estão no mesmo minuto do Ascendente da folha 258.
- **Placidus contra o comparador (folha 258):** `d` das seis cúspides entre −0,42' e +0,09'. Nenhuma passa de 2'. O Ascendente e o Meio do Céu batem, o que confirma a convenção de longitude oeste e a hora como GMT; as intermediárias batem com a divisão dos semiarcos.
- **Ascendente de 1979 (folha 279):** `d` de +0,70'. Dentro de 2'.

### Fixado para o holdout, antes de abri-lo

O pré-registro fala em "maior resíduo absoluto" sem dizer como tratar intervalos. Fica fixado aqui, antes de qualquer cálculo sobre o holdout:

- O resíduo de uma posição em minutos é `d`, o extremo inferior.
- A tolerância de cada corpo é o maior `|d|` do desenvolvimento mais 0,5':

| Escala | Lua | Mercúrio | Vênus | Marte | Júpiter | Saturno | Urano | Netuno | Plutão |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| UT | 1,19 | 1,01 | 1,17 | 1,40 | 1,26 | 1,38 | 0,89 | 1,08 | 1,30 |
| TT | 0,99 | 1,06 | 1,17 | 1,43 | 1,26 | 1,39 | 0,89 | 1,08 | 1,30 |

- **Sol:** no desenvolvimento o Sol foi medido com segundos; nos mapas do holdout ele aparece truncado ao minuto. Para ele o teste é outro: passa se o intervalo `[d, d+1)` contiver zero com folga de 0,06', que é o maior resíduo do Sol no desenvolvimento.
- Como a pergunta 2 ficou indecidida, o holdout é avaliado nas duas escalas.
- Referencial: variante A.

## Parte 2: holdout

Aberto uma única vez, depois de a parte 1 estar commitada (commit `0c9d351`). Entraram as posições das folhas 297 e 298 em que os dois leitores concordam num rótulo de planeta: três mapas, de 28 de março, 3 de abril e 16 de abril de 1979, às 16h GMT.

| Escala | Posições testadas | Dentro da tolerância |
| --- | --- | --- |
| Hora como UT | 21 | 21 |
| Hora como TT | 21 | 21 |

**O modelo passa** para Sol, Lua, Mercúrio, Vênus, Marte, Júpiter e Saturno. O maior `|d|` foi de 0,99' (Vênus em 3 de abril, UT), contra uma tolerância de 1,17'.

**Não foram testados** Urano, Netuno e Plutão: nos mapas em caixas os leitores não concordaram nos rótulos desses três, e a regra do pré-registro os exclui. Para eles o modelo fica sustentado só pelo desenvolvimento.

### Fora do teste pré-registrado

Os três mapas do holdout trazem o Sol com segundos no cabeçalho. Não estavam no teste, porque essa linha não tem rótulo. Registro como exploratório:

| Data | Impresso | Resíduo, hora como UT | Hora como TT |
| --- | --- | --- | --- |
| 28 mar 1979 | `07<ARI>22 42` | −2,9" | −0,8" |
| 3 abr 1979 | `13<ARI>18 14` | −3,1" | −1,0" |
| 16 abr 1979 | `26<ARI>03 59` | −2,7" | −0,7" |

É o mesmo padrão dos quatro valores de 1979 do desenvolvimento. Não muda o veredito da pergunta 2, que foi decidido pela regra escrita antes; reforça a leitura de que a hora digitada é tratada como tempo de efemérides.

## Resumo

| Pergunta | Estado | Resposta |
| --- | --- | --- |
| 1. Arredondamento | Decidida para o Sol nos mapas | Trunca os segundos |
| 2. Escala de tempo | Indecidida pela regra | Os dados favorecem tempo de efemérides |
| 3. Referencial | Decidida | Longitude aparente: equinócio verdadeiro da data, com nutação e aberração |
| 4. Previsões do fabricante | Lua e planetas não refutadas; Sol depende da pergunta 2 | Plutão dentro de 1' nas quatro posições; asteroides `NOT_RUN` |
| 5. Nodo | Decidida | Nodo verdadeiro |
| 6. Casas | Não rejeitadas | Placidus por semiarcos, Porphyry por trissecção, casas iguais a partir do Ascendente |
| Holdout | Passa | 21 de 21, nas duas escalas |

## O que isto autoriza e o que não autoriza

**Autoriza**, para o marco M5: uma reimplementação que calcule longitudes aparentes geocêntricas com uma efeméride moderna, nodo verdadeiro e Placidus por semiarcos reproduz os valores do manual dentro de um minuto de arco, nas três épocas testadas.

**Não autoriza:**

- Dizer qual teoria o DR-70 usa por dentro. Concordar com uma efeméride moderna dentro de um minuto não distingue séries diferentes de boa qualidade. O manual diz que as posições foram conferidas contra fitas do U.S. Naval Observatory, e é isso que se vê.
- Reproduzir o último dígito. Os planetas têm `d` de até 0,9' em módulo; a reimplementação vai divergir do manual em um minuto numa parte das posições, e não há como saber de antemão em quais.
- Estender o resultado a um exemplar. A classe de evidência é referência do fabricante.

## Pendências

- **Regra de arredondamento dos planetas:** inferida, sem teste pré-registrado. Um teste limpo pede posições de planetas impressas com segundos, que o manual mostra nos displays datilografados mas não em fac-símile.
- **Escala de tempo:** sete valores do Sol em 1979 apontam para tempo de efemérides. Uma regra nova, escrita antes de qualquer dado novo, poderia decidir.
- **Urano, Netuno e Plutão no holdout:** dependem de resolver os rótulos dos mapas em caixas pela imagem.
- **Asteroides:** precisam de outro comparador.

