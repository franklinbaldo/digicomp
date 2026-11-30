---
type: Documento
title: "M4: resultados do teste da figura de Carlson"
description: "Confronto da figura 1 de Carlson (1985) com a gramática da impressora e o modelo numérico do DR-70, segundo o pré-registro, e uma análise exploratória rotulada."
timestamp: 2026-11-30T15:00:00-04:00
estado: provisorio
---

# M4: resultados

Segue o [pré-registro](m4-pre-registro.md), commitado antes de o coordenador abrir a figura.

## Cópia usada

Shawn Carlson, "A double-blind test of astrology", *Nature* 318, 5 de dezembro de 1985, p. 419, figura 1, na cópia em PDF hospedada em `muller.lbl.gov/papers/Astrology-Carlson.pdf`: 7 páginas, 806.611 bytes, SHA-256 `8e0caec4419776dd0b6904bab890960b1da35bf064967fb4aac9452995fb38dd`. A página é imagem de 300 dpi em 1 bit. O PDF não entra no repositório.

É a única cópia examinada. Em 1 bit, um `8` e um `6` impressos em matriz de pontos nem sempre se distinguem.

## Leitura

Dois leitores independentes transcreveram a figura a partir de recortes, sem ver o manual, o pré-registro nem a leitura um do outro. O roteiro deles não trazia nenhum exemplo de cabeçalho. As leituras estão em [`data/carlson-1985/`](../data/carlson-1985/).

**Falha minha na preparação:** o recorte do mapa em caixas cortou a linha impressa acima dele. Os dois leitores registraram que não a viam. Essa linha e o topo do mapa foram lidos depois só pelo coordenador, e ficam marcados como leitura única.

A figura é uma **montagem de cinco impressões**:

| | Impressão | Cabeçalho lido pelos dois leitores |
| --- | --- | --- |
| 1 | Mapa em caixas, com uma linha de posição acima | nenhum |
| 2 | Matriz de aspectos | `C1 NATAL TROP P.LONG KOCH ZOD` / `<SUN> SCAN <MOO>` / `ORB 10°00' 10.01 11.11` |
| 3 | Tabela de cúspides | `C1 NATAL TROP P.LONG KOCH ZOD` / `H01` |
| 4 | Linha de data | `C1 SEC TROP P.LONG KOCH ZOD` / `DATE RECL = 4.01.1981` |
| 5 | Tabela de posições | `C1 SEC TROP P.LONG KOCH ZOD <SUN>` |

Das posições lidas, 37 coincidem entre os leitores e 8 divergem. As divergências são signos do mapa em caixas, onde os glifos são pequenos, e o segundo dígito dos minutos em `H07` e `H10`: `08` para um leitor, `06` para o outro.

## Análise exploratória: procedimento

Escrito antes de qualquer cálculo sobre a figura. **Está fora do pré-registro.** A figura não traz data, hora nem lugar: o mapa em caixas aparece sem as linhas `DATE` e `LAT` que o manual mostra no cabeçalho da função CHART. Pelo pré-registro, as previsões numéricas N1 a N3 ficam `NOT_RUN`.

O que segue é uma reconstrução, com parâmetros ajustados, e vale menos que um teste com entradas impressas.

1. **Ano e instante.** A linha acima do mapa traz o Sol com segundos. Procura-se, entre 1900 e 1981, o instante em que a longitude aparente do Sol é a impressa e em que os planetas lentos calculados ficam mais perto dos impressos. O Sol fixa o instante; é um parâmetro ajustado, mais a escolha do ano.
2. **Teste natal.** Com o instante fixado, cada posição do mapa em caixas lida igual pelos dois leitores deve coincidir com a de algum corpo calculado, dentro da tolerância desse corpo no M3. A Lua é o teste mais sensível, porque anda meio minuto de arco por minuto de tempo.
3. **Progressão.** O Sol da tabela 5, com segundos, fixa o instante progredido; é outro parâmetro ajustado. As outras dez posições da tabela são teste. Relata-se a razão entre o intervalo progredido, em dias, e o intervalo entre o nascimento e 1º de abril de 1981, em anos.
4. **Lugar e casas.** `H01` e `H10` fixam latitude e longitude; são dois parâmetros ajustados. As quatro cúspides intermediárias da tabela 3 testam o sistema de Koch, e as do mapa em caixas são comparadas com Placidus e com Koch.

**Privacidade.** A figura é de um sujeito não identificado. A reconstrução chega a data, hora e lugar de nascimento de uma pessoa real. O relatório traz a data e os resíduos; a hora e o lugar ficam fora do repositório, arredondados ao que o teste precisa mostrar.

## Resultado pelo pré-registro

### Formato

| | Previsão | Desfecho |
| --- | --- | --- |
| F1 | Seis campos na ordem do manual | **Confirmada** nos três cabeçalhos, pelos dois leitores |
| F2 | Token final `10B` ou `ZOD`; zero com corte, `O` sem | **Confirmada**: `ZOD` nos três. Os dois leitores descrevem o `O` como oval sem o corte diagonal que os zeros das tabelas têm. Um registrou `Z0D` como alternativa menos provável |
| F3 | `P.LONG` com ponto | **Confirmada** pelos dois |
| F4 | Lista `H01`–`H12` com segunda linha `H01` e linhas `H01 = 09<SAG>08` | **Confirmada** |
| F5 | Tabelas com token são TABLE; mapa em caixas é CHART, com cabeçalho próprio | **Parcial.** As tabelas têm a forma de TABLE. O mapa aparece sem cabeçalho: a figura não traz as linhas `DATE` e `LAT`. A linha acima do mapa, `28<VIR>34 40`, tem a forma da quarta linha do cabeçalho de CHART, o Sol com segundos; é leitura única do coordenador |
| F6 | `KOCH` | **Confirmada** |

### Testes internos

| | Previsão | Desfecho |
| --- | --- | --- |
| I1 | Cúspides opostas a 180° exatos | **Confirmada em quatro pares** (`H02`/`H08`, `H03`/`H09`, `H05`/`H11`, `H06`/`H12`), pelos dois leitores. **Incerta em dois** (`H01`/`H07`, `H04`/`H10`): um leitor leu `08` nos quatro valores e o outro leu `06` em `H07` e `H10`. A imagem em 1 bit não decide |
| I2 | Signos na ordem do zodíaco | **Confirmada** |

### Previsões numéricas

N1, N2 e N3: **`NOT_RUN`**. A figura não traz data, hora nem lugar.

### Veredito

**Compatível.** Nenhuma previsão que a imagem permite ler sem dúvida falhou.

**Específico: não avaliável pelo critério escrito.** A figura mostra os três traços listados no pré-registro: `ZOD` na sexta posição, zero com corte ao lado de `O` sem corte, e a lista `H01 = …`. Mas o critério pedia controles com fac-símile de saída de outro programa, e o repositório não tem nenhum examinado como imagem. O controle Hewitt/Matrix é uma saída publicada lida só pela camada de texto; os tokens registrados dele são outros, e isso não basta para o critério.

## Fora do pré-registro

Tudo abaixo é exploratório.

### O cabeçalho da matriz

A terceira linha do cabeçalho da matriz, lida igual pelos dois leitores, é `ORB 10°00' 10.01 11.11`. No manual, a matriz SCAN do mapa de exemplo traz a mesma linha (folha 242, leitura única), e os três números são valores ao ligar: orbe de 10° (folhas 127 e 260) e séries estrela 10 e 11 em `10.01` e `11.11` (folha 341). Não estava entre as previsões.

### Reconstrução numérica

Pelo procedimento escrito acima, com `tools/m4_carlson.py`, o comparador do M3 e o pyswisseph 2.10.03 para as casas.

**Parâmetros ajustados: quatro.** O instante natal, pelo Sol; o instante progredido, pelo Sol da tabela 5; latitude e longitude, por `H01` e `H10`. Mais a escolha do ano.

**Ano.** Entre 1900 e 1981, só 1961 serve: a soma dos desvios de Júpiter, Saturno e Urano é de 1,5' em 1961 e passa de 2.800' em qualquer outro ano. A data é 21 de setembro de 1961.

**Mapa natal.** Posições lidas igual pelos dois leitores, contra o corpo calculado mais próximo:

| Corpo | Impresso | `d` |
| --- | --- | --- |
| Lua | `21<AQU>27` | +0,06' |
| Mercúrio | `23<LIB>41` | +0,84' |
| Vênus | `27<LEO>48` | +1,00' |
| Marte | `23<LIB>18` | +1,15' |
| Urano | `28<LEO>11` | +1,04' |
| Plutão | `08<VIR>35` | +0,42' |
| Nodo | `26<LEO>56` | −0,20' |
| Ponto oposto ao nodo | `26<AQU>56` | −0,20' |

A Lua anda meio minuto de arco por minuto de tempo; ficar a 0,06' com o instante fixado só pelo Sol é o teste mais forte da tabela. Urano passa 0,15' da tolerância do M3 (0,89'); os demais ficam dentro.

Netuno, Saturno e Júpiter não entram: os leitores divergiram no signo deles. O calculado coincide em grau e minuto com a leitura de um dos dois (`09<SCO>34`, `23<CAP>16`, `27<CAP>19`), o que registro sem usar para escolher a leitura.

**Progressão.** As onze posições da tabela 5, contra o instante progredido:

| Corpo | Impresso | `d` |
| --- | --- | --- |
| Sol | `17<LIB>47 05` | ajustado |
| Lua | `05<SCO>52` | −0,16' |
| Mercúrio | `08<SCO>01` | +0,03' |
| Vênus | `21<VIR>39` | +0,47' |
| Marte | `06<SCO>29` | +0,32' |
| Júpiter | `27<CAP>50` | +0,54' |
| Saturno | `23<CAP>24` | +0,73' |
| Urano | `29<LEO>11` | +0,80' |
| Netuno | `10<SCO>12` | +0,51' |
| Plutão | `09<VIR>11` | +0,49' |
| Nodo | `25<LEO>56` | −0,49' |

As dez posições testadas ficam dentro da tolerância de cada corpo. O intervalo progredido é de 19,5262 dias para 19,5245 anos trópicos entre o nascimento e 1º de abril de 1981: um dia por ano, com razão de 1,00009. A tabela é a progressão secundária direta do mesmo mapa para a data impressa em `DATE RECL`.

**Casas.**

| Cúspides | Contra Koch | Contra Placidus |
| --- | --- | --- |
| Tabela 3, `H11`, `H12`, `H02`, `H03` | −0,14' a −0,74' | −249' a −567' |
| Mapa em caixas, casas 11 e 12 (`24<LIB>51`, `18<SCO>38`) | +292' e +248' | −0,08' e −0,25' |

A tabela de cúspides é Koch, como diz o cabeçalho dela. **O mapa em caixas é Placidus.** Os dois têm os mesmos ângulos, `09<SAG>08` e `25<VIR>08`, e cúspides intermediárias diferentes. Campanus, Regiomontanus, Porphyry e Meridian erram o mapa por mais de um grau. As duas cúspides do mapa são leitura do coordenador; os leitores leram os mesmos graus e minutos com signos divergentes.

A latitude da solução arredonda para 38°N. A hora e o lugar não são publicados.

## O que os resultados dizem

1. **A figura é compatível com saída da impressora do DR-70**, pelo teste pré-registrado.
2. **Os números da figura são os que o modelo do M3 prevê** para um nascimento em 21 de setembro de 1961: 18 posições de planetas e nodos dentro de cerca de um minuto de arco, com quatro parâmetros ajustados. Exploratório, mas com muito mais testes que parâmetros.
3. **A figura junta impressões feitas com o dial de casas em duas posições:** o mapa em Placidus e as tabelas em Koch. O cabeçalho `KOCH` que aparece na figura não é o do mapa mostrado.
4. **A figura omite o cabeçalho do mapa**, que no manual traz data, hora e lugar. É o que se esperaria de quem quisesse não identificar o sujeito.

## O que não dizem

- Que a figura seja impressão direta. Ela é visivelmente uma montagem de cinco impressões, e os pontos 3 e 4 mostram que foi composta. Compatibilidade de formato e de números não exclui redesenho fiel de cada parte, embora a fonte de matriz de pontos e o corte dos zeros sejam os do manual.
- Que outro programa não produzisse o mesmo. Falta controle com fac-símile.
- Que a [hipótese H1](especificacao/hipoteses-de-trabalho.md) esteja provada. `ZOD` na figura é coerente com ela.
- Nada sobre um exemplar. O oráculo é o manual.

## Pendências

- **Controle negativo:** examinar como imagem ao menos uma saída de outro programa da época, para avaliar "específico".
- **Segunda cópia da figura**, em tons de cinza, para decidir `08` contra `06` em `H07` e `H10` e os signos do mapa em caixas.
- **Segunda leitura** da linha acima do mapa e das cúspides do mapa, que hoje são leitura única.

