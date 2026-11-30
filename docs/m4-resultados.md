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
