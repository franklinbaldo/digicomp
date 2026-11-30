---
type: Documento
title: "Roadmap: do manual de 1978 à reconstrução comportamental"
description: "Caminho crítico em seis marcos seriais, com produto e critério de parada, mais uma trilha humana paralela que depende de decisão do mantenedor."
timestamp: 2026-11-29T23:30:00-04:00
estado: provisorio
---

# Roadmap

Este documento define a ordem de trabalho. Onde ele divergir do [plano de pesquisa](research-plan.md) ou do [backlog](backlog.md) quanto a prioridade, ele prevalece. Os limites de procedência, direitos e contato daqueles documentos e do [contrato de agentes](../AGENTS.md) continuam valendo.

## Por que mudar

Até 23/11/2026 o projeto acumulou cerca de 160 PRs, 400 KB de dossiês e 3.500 linhas de verificadores, com o [corpus de fidelidade](fidelity-corpus.md) vazio. Três causas:

1. **A meta dependia do que estava proibido.** "Recuperar o software original" exige ROM, e ROM exige contato ou exemplar. Com ambos vedados, só restava documentar.
2. **Sete frentes paralelas sem caminho crítico.** Todo critério de conclusão era "catalogar", então nenhuma frente bloqueava outra e nenhuma terminava.
3. **Verificadores antes dos dados.** A blindagem do corpus cresceu enquanto o corpus tinha zero entradas.

O [manual de 1978](sources.md) muda a situação: traz sequências de teclas, entradas e reproduções de saída da impressora. Isso abre a rota B das [portas de decisão](reconstruction-gates.md), reconstrução comportamental, sem ROM.

## Meta revista

Duas metas, com dependências diferentes:

- **Meta 1, alcançável só com documentos:** uma especificação operacional do DR-70 e uma reimplementação rotulada `RECONSTRUÍDO`, validada contra os exemplos do manual.
- **Meta 2, depende de pessoas:** ROM, fotos de placa e saídas instrumentais de um exemplar identificado. É a única rota para emulação por instrução.

A Meta 1 não espera a Meta 2.

## Classe de evidência nova

O contrato do corpus conhece observação instrumental, transcrição, hipótese e teste sintético. O manual não é nenhuma delas. Fica criada a classe **referência do fabricante**:

| Classe | O que é | Pode validar |
| --- | --- | --- |
| Instrumental | Saída de exemplar identificado, com teclas e registro | Fidelidade ao aparelho |
| Referência do fabricante | Exemplo publicado pela Digicomp em manual, com teclas e saída | Fidelidade ao comportamento documentado |
| Documental de terceiros | Figura ou tabela publicada por outro autor (Carlson, Rudhyar) | Nada; é objeto de teste, não oráculo |

Dentro da referência do fabricante, distinguir **fac-símile de impressão** (a página reproduz a saída da impressora) de **texto recomposto** (datilografado ou tipografado). Só o fac-símile informa o formato.

A referência do fabricante não entra em `observations.json`; tem arquivo próprio.

## Caminho crítico

Os marcos são seriais. Um marco só começa quando o anterior atingiu o critério de parada.

| Marco | Produto | Critério de parada |
| --- | --- | --- |
| **M0 Ingestão** | Entrada no catálogo de fontes com SHA-256, índice de todas as páginas, nota de direitos | Toda página classificada; o PDF fica fora do Git |
| **M1 Especificação operacional** | Teclas, chaves e diais, formatos de entrada, programas, sistemas de casas, gramática da impressora, precisão e faixa de datas declaradas | Todo item com página; nenhum item inferido |
| **M2 Corpus de referência** | Cada exemplo resolvido como tupla entrada → teclas → saída | Duas transcrições independentes com diff resolvido contra a imagem; holdout separado antes de qualquer comparação numérica |
| **M3 Modelo numérico** | Resíduos contra comparador moderno e hipóteses concorrentes sobre série, tempo, obliquidade e arredondamento | Critério de refutação escrito antes da comparação; um modelo passa no holdout ou o empate é declarado |
| **M4 Modelo de formato e teste de Carlson** | Renderizador da impressora conferido contra os fac-símiles; confronto da figura de Carlson em layout e em perfil de resíduos | Veredito graduado: compatível, específico ou incompatível, com o controle negativo usado |
| **M5 Reimplementação** | CLI em Rust que reproduz o holdout | O CI executa o replay do corpus de referência no head da PR |

## Trilha humana (M6)

Corre em paralelo e não bloqueia M0–M5. Depende de autorização expressa do mantenedor para cada contato.

- Quem digitalizou e hospeda o manual, que provavelmente tem ou teve um exemplar.
- O Calcuseum, pelo exemplar L606.
- O acervo Erlewine em Illinois.

O pedido é pequeno e específico: fotos legíveis da placa, uma impressão com as teclas anotadas e a possibilidade de leitura não destrutiva das ROMs. Os agentes redigem; o mantenedor decide e envia.

## Regras de execução

1. **Um caminho crítico.** Três ou quatro agentes ativos nele. Dossiê lateral só entra se alimentar um marco aberto.
2. **Moratória de verificadores.** Nenhum verificador novo antes de o corpus de referência ter dados. Depois, só o que um defeito observado justificar.
3. **Transcrição dupla.** Todo número que entra no corpus foi lido duas vezes por leitores independentes. Divergência se resolve olhando a imagem, nunca por cálculo.
4. **Holdout antes dos números.** A partição se define por página, antes de comparar qualquer valor.
5. **O comparador moderno mede, não corrige.** A diferença para uma efeméride atual é parte do comportamento a reproduzir.
6. **Carlson é teste, não dado.** A figura só é confrontada depois que formato e modelo numérico estiverem fixados sem ela.

## Estado

| Marco | Estado em 29/11/2026 |
| --- | --- |
| M0 | Concluído: [F19](sources.md) e [índice de páginas](manual-1978-indice.md) |
| M1 | Primeira e segunda leitura feitas: [especificação operacional](especificacao/README.md) e [resultado da segunda leitura](especificacao/segunda-leitura.md). Dos 83 itens, sete com dois vereditos: 46 resolvidos, 15 inconsistências do manual confirmadas, 25 não respondidos pelo manual, 4 ainda incertos. Não concluído: a especificação ainda depende de 4 itens inferidos (C02, C04, C10, N01), e as [pendências](especificacao/pendencias.md) têm 20 entradas abertas |
| M2–M5 | Não iniciados |
| M6 | Aguarda decisão do mantenedor |
