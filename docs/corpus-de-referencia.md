---
type: Documento
title: "Corpus de referência do fabricante: escopo, formato e partição"
description: "O que entra no corpus de referência extraído dos fac-símiles de impressora do manual de 1978, como é lido e conferido, e a partição entre desenvolvimento e holdout, fixada antes das leituras."
timestamp: 2026-11-30T11:00:00-04:00
estado: provisorio
---

# Corpus de referência do fabricante

Produto do marco M2 do [roadmap](roadmap.md). Fonte única: o manual [F19](sources.md). Classe de evidência: **referência do fabricante**. Este corpus não é observação instrumental e não toca `data/fidelity/observations.json`.

## O que entra

Só **fac-símile de impressora**: a página reproduz a saída da impressora em matriz de pontos. Ficam fora os displays datilografados e os desenhos à mão, porque a [segunda leitura](especificacao/segunda-leitura.md) confirmou que divergem entre si no mesmo mapa.

A primeira versão cobre as impressões que trazem **posições**: planetas, cúspides e nodos, com a data, a hora e o lugar do cabeçalho.

| Grupo | Folhas | Conteúdo |
| --- | --- | --- |
| Mapas de Alan Leo | 240, 246, 248, 249, 250, 251, 252, 253 | Natal, trânsitos, progressão secundária, arco solar, terciária, retornos |
| Tabelas de posições e cúspides | 257, 258, 272 | TABLE de planetas, TABLE de cúspides, direções primárias |
| Listas | 276, 277, 279, 281, 282 | Sol dia a dia, Lua hora a hora, Ascendente a cada 4 minutos, efeméride de março de 1979 |
| Mapas de 1979 e 1980 | 296, 297, 298, 335 | Mapas listados do exemplo de abertura de negócio; Mercúrio em 1980 |
| Apêndice | 339, 342, 353, 355, 356, 357, 358 | Asteroides, harmônicos, cúspides Porphyry e casas iguais |

Ficam para uma segunda versão as matrizes de aspectos, de pontos médios e de partes, e as saídas de TRANSIT SEARCH do capítulo XX. As matrizes derivam das posições e interessam ao formato (M4); as saídas de busca trazem instantes, não posições.

## Como é lido

Dois leitores independentes recebem as mesmas folhas e o mesmo formato de saída. Cada um vê só as imagens. O resultado de cada leitor é um JSON com, por impressão: folha, ordem na página, linhas de cabeçalho literais e itens `rótulo = valor` literais, com as dúvidas declaradas.

Um script compara os dois campo a campo. Onde coincidem, o valor é aceito como **lido duas vezes**. Onde divergem, um terceiro olhar decide pela imagem em 300 dpi, que é a resolução nativa da digitalização; se a imagem não decide, o item fica **incerto** com as alternativas e não entra em comparação numérica. Nenhuma divergência se resolve por cálculo.

## Partição

Fixada em 30/11/2026, antes de as leituras estruturadas existirem e sem olhar valores, por folha:

| Conjunto | Folhas |
| --- | --- |
| **Holdout** | 251, 253, 282, 297, 298, 335, 356 |
| **Desenvolvimento** | todas as outras da tabela acima |

O holdout tem ao menos uma folha de cada grupo. Ele só é aberto no marco M3, depois de os modelos candidatos e o critério de refutação estarem escritos.

Limite conhecido da partição: a maior parte do corpus é um único mapa, o de Alan Leo, em 1860 e 1895. Folhas diferentes do mesmo mapa não são observações independentes do modelo astronômico; são independentes só quanto à leitura e ao formato. As datas de 1979 e 1980 são as que testam de fato a dependência do tempo, e por isso estão representadas no holdout.

## Hipóteses de trabalho que o corpus pode testar

Duas das [hipóteses de trabalho](especificacao/hipoteses-de-trabalho.md) dependem só dos fac-símiles: H2, que o glifo de nodo invertido fica sempre a 180° do nodo norte, e H3, que um único orbe vale para todos os aspectos. H2 se confere nesta primeira versão; H3 fica para a versão com as matrizes.

## Resultado da primeira versão (30/11/2026)

O corpus está em [`data/manual-1978/corpus/posicoes.json`](../data/manual-1978/corpus/posicoes.json), montado por `tools/montar_corpus.py` a partir das dez leituras brutas `m2-leitor{1,2}-lote{1..5}.json` em [`data/manual-1978/leituras/`](../data/manual-1978/leituras/). Um leitor de cada lote foi um modelo, o outro leitor foi outro modelo; nenhum viu a leitura do outro.

| | Posições |
| --- | --- |
| Lidas de forma idêntica pelos dois leitores | 421 |
| Divergentes, resolvidas pela imagem | 2 |
| Lidas por um só leitor | 1 |
| **Total** | **424** |

Uma posição é graus, signo e minutos, com segundos quando impressos. São 253 no conjunto de desenvolvimento e 171 no holdout.

**As duas divergências** eram o signo de Vênus nas tabelas de 1º e 2 de março de 1979 (folha 281): Sagitário para um leitor, Capricórnio para o outro. No recorte em 300 dpi o glifo da linha de Vênus é diferente da flecha de Sagitário impressa na linha de Netuno da mesma tabela e igual ao glifo de Capricórnio das tabelas de cúspides. Ficou Capricórnio, decidido pela forma.

**A posição lida por um só leitor** é `17<VIR>07` na folha 240; o outro leitor a omitiu nessa folha e a leu na cópia reduzida da folha 248.

### O que os leitores não leram igual

Os números coincidem; o que diverge é a quem cada número pertence e a marca que o segue.

- **Rótulo:** os dois leitores concordam em 281 das 424 posições. A maior parte da diferença é de método: os mapas em caixas não imprimem o número das casas, e um leitor rotulou as cúspides pela posição na moldura enquanto o outro as deixou sem rótulo. O resto são glifos de planeta pequenos que se confundem: Urano com Netuno, Plutão, e os dois nodos.
- **Sufixo de movimento:** concordam em 411 das 424. As diferenças são entre `†` e `+` depois de `R` ou `D`.

Nas saídas de TABLE o corpo vem impresso ao lado do valor, em tamanho normal, e os rótulos coincidem. Para o marco M3, a referência com corpo identificado são essas tabelas: folhas 246, 257, 258, 276, 277, 279, 281, 342, 353, 355, 357 e 358. Os mapas em caixas trazem os mesmos valores lidos duas vezes, mas com a atribuição ao corpo incerta onde os rótulos divergem.

### Leituras de cabeçalho a notar

Os dois leitores leram `DROT` nos cabeçalhos de LIST das folhas 276 a 282, com `DRDT` como alternativa. O texto do manual escreve "DR DT". O corpus guarda o que foi lido.

### Correções ao escopo

Fixei o escopo pelo índice de triagem, antes de ver as folhas, e três entradas estavam erradas:

- **Folha 282:** não continua a efeméride; traz só um cabeçalho de outro exemplo. Está no holdout e não contribui com posições.
- **Folha 335:** é saída de busca de trânsitos, não tabela de posições. Fica para a segunda versão; a leitura bruta está guardada.
- **Folha 339:** não tem fac-símile de impressora, só desenhos do display.

A efeméride de março de 1979 são duas tabelas, de 1º e 2 de março, as duas na folha 281, no conjunto de desenvolvimento. A partição não foi alterada depois de fixada.

### Contato com o holdout

Ao conferir os nodos, o coordenador imprimiu as posições rotuladas como nodo de todas as folhas, incluindo cinco do holdout (251, 253, 297, 298 e 356). Foram vistos só os pares de nodos dessas folhas, não as demais posições. Fica registrado para o M3: os nodos do holdout não contam como teste cego.

### Hipótese H2

Nas cinco folhas de desenvolvimento com mapa em caixas (240, 248, 249, 252 e 296), o glifo de nodo e o glifo invertido estão sempre no mesmo grau e minuto de signos opostos, por exemplo `01<AQU>58` e `01<LEO>58`. Na tabela rotulada da folha 257, o nodo norte do mesmo mapa é `01<AQU>58`. A [hipótese H2](especificacao/hipoteses-de-trabalho.md) passa de inferida a **observada**: o glifo invertido marca o ponto oposto ao nodo norte. O nome "nodo sul" continua sendo do projeto; o manual não nomeia o glifo.

