---
type: Documento
title: "Corpus de referência do fabricante: escopo, formato e partição"
description: "O que entra no corpus de referência extraído dos fac-símiles de impressora do manual de 1978, como é lido e conferido, e a partição entre desenvolvimento e holdout, fixada antes das leituras."
timestamp: 2026-11-30T09:00:00-04:00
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

O holdout tem ao menos uma folha de cada grupo e toda a segunda metade da efeméride de março de 1979. Ele só é aberto no marco M3, depois de os modelos candidatos e o critério de refutação estarem escritos.

Limite conhecido da partição: a maior parte do corpus é um único mapa, o de Alan Leo, em 1860 e 1895. Folhas diferentes do mesmo mapa não são observações independentes do modelo astronômico; são independentes só quanto à leitura e ao formato. As datas de 1979 e 1980 são as que testam de fato a dependência do tempo, e por isso estão representadas no holdout.

## Hipóteses de trabalho que o corpus pode testar

Duas das [hipóteses de trabalho](especificacao/hipoteses-de-trabalho.md) dependem só dos fac-símiles: H2, que o glifo de nodo invertido fica sempre a 180° do nodo norte, e H3, que um único orbe vale para todos os aspectos. H2 se confere nesta primeira versão; H3 fica para a versão com as matrizes.
