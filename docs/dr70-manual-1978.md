---
type: Documento
title: "Manual do fabricante do DR-70 (1978): entradas, saídas e testes"
description: "Proveniência do fac-símile, comparação documental executável e roteiro de engenharia reversa pelas saídas."
timestamp: 2026-11-29T18:20:00-04:00
estado: provisorio
---

# Manual do DR-70: evidência e reprodução

**DR70-CASE-MANUAL-1978 · D1–D3 / O0–O5 · documental.** [User’s Manual de 1978](https://www.dvq.com/docs/manuals/dr70.pdf), Digicomp Research Corporation. O espelho fornece 363 páginas de imagem, 58.421.248 bytes, SHA-256 `ee03b5e0803e120d9e6c7fcc387180524ec684207a0259210ccf7b16b4ff3a90`. Não identificamos exemplar, firmware, impressora, quem fez o escaneamento ou unificação do material. O hash fixa a cópia consultada, não autentica esses elementos. O PDF não foi incorporado ao Git: citamos a fonte e transcrevemos os campos usados. Os links a seguir usam o número físico do PDF, não a numeração impressa.

## Exemplos ancorados na página

| Caso | Evidência visível | Uso nesta rodada |
| --- | --- | --- |
| Jimmy Carter | [Pág. 9](https://www.dvq.com/docs/manuals/dr70.pdf#page=9): 13:00 GMT; [pág. 11](https://www.dvq.com/docs/manuals/dr70.pdf#page=11): 32°01′ N, 84°24′ W. Data 01/10/1924; [págs. 13–14](https://www.dvq.com/docs/manuals/dr70.pdf#page=13): seletor Placidus e visor H01, H02, H10; [pág. 16](https://www.dvq.com/docs/manuals/dr70.pdf#page=16): Sol, Lua e Urano retrógrado. | Seis ângulos e sentido de Urano. Para H10 usamos o visor `4 28.28`, não o rótulo manuscrito do círculo. Este é outro artefato, não os resíduos editoriais de Raël/Rudhyar. |
| Alan Leo, natal | [XIX-07 / pág. 240](https://www.dvq.com/docs/manuals/dr70.pdf#page=240): 07/08/1860 às 05:51:35 GMT, 51°29′30″ N, 0°00′30″ W, tropical/Placidus; [XIX-15 / pág. 248](https://www.dvq.com/docs/manuals/dr70.pdf#page=248) e [XIX-24 / pág. 257](https://www.dvq.com/docs/manuals/dr70.pdf#page=257): H01, H02 e TABLE de posições. | Quatro ângulos. Preservamos 1″ no Sol e 1′ nos demais. |
| Alan Leo, SEC | [Carta de 21/11/1978, pág. 144, impressa 2](https://www.dvq.com/docs/manuals/dr70.pdf#page=144): duas datas, hora sideral, Ascendente, Sol e Lua; [pág. 148](https://www.dvq.com/docs/manuals/dr70.pdf#page=148): data derivada para a primeira, 27/08/1860. | Duas linhas transcritas, sem comparação numérica SEC. Idem família do manual; não é holdout independente. |
| LIST do Sol | [XIX-41–43 / págs. 274–276](https://www.dvq.com/docs/manuals/dr70.pdf#page=274): 12h GMT, 01 e 02/02/1979, intervalo de um dia, longitude tropical; Aquário 12°01′52″ e 13°02′46″. | Duas posições de precisão de 1″. Só as duas linhas visíveis; não inventamos o resto do mês. |

## Impressora e Carlson (#30)

- **CHART:** [XIX-07 / pág. 240](https://www.dvq.com/docs/manuals/dr70.pdf#page=240), cabeçalho com chart, tipo, zodíaco, coordenada e casas; mapa em caixas pontilhadas. O exemplo do manual é PLAC; o [glossário de códigos da pág. 256](https://www.dvq.com/docs/manuals/dr70.pdf#page=256) identifica KOCH.
- **TABLE de casas:** [XIX-25 / pág. 258](https://www.dvq.com/docs/manuals/dr70.pdf#page=258), `TABLE HSE 1 ENTER`: H01 aparece como seletor e depois como primeira linha de H01–H12.
- **TABLE de aspectos:** [XIX-26–27 / págs. 259–260](https://www.dvq.com/docs/manuals/dr70.pdf#page=259): SCAN, ORB, limites de seleção 10.01/11.11 e grade de símbolos e valores.
- **PRINT:** [XIX-37 / pág. 270](https://www.dvq.com/docs/manuals/dr70.pdf#page=270), impressão das operações à medida que são executadas; uma segunda pressão em PRINT encerra o modo.
- **LIST:** [XIX-41–43 / págs. 274–276](https://www.dvq.com/docs/manuals/dr70.pdf#page=274), série de 1–100 itens; INTVL, unidade hora/dia e contagem configuráveis. Também combina com CHART ou TABLE.

Na [figura 1 de Carlson](https://muller.lbl.gov/papers/Astrology-Carlson.pdf#page=1), o contorno em caixas, cabeçalho, linhas H01–H12 e grade SCAN/ORB são visualmente compatíveis. O teste automatizado cruza **as doze etiquetas ordenadas** com a transcrição Carlson já versionada; o restante é controle documental e confronto visual, não reconhecimento automático do impresso. **H1:** recortes de saídas do DR-70; **H2:** composição/reformatação editorial a partir de valores do aparelho ou de outra fonte. Semelhantes convenções gráficas não distinguem essas hipóteses. Prova discriminante: folha ou fac-símile não editado com exemplar, operação e sequência do papel documentados. A [segunda leitura](manual-1978-token-de-formato.md) resolve `10B` no manual; sua associação ao formato ativo é inferência. Isso não resolve o sufixo da figura de Carlson nem fornece evidência de versão.

## Executar e interpretar

Esta comparação exploratória é local e optativa, sem novo verificador obrigatório. Não substitui a [especificação operacional](especificacao/README.md), a dupla transcrição do M2 nem o processo do [roadmap](roadmap.md).

```bash
python3 -B scripts/check_dr70_manual.py
python3 -B -m unittest discover -s experiments/dr70-manual-1978 -p 'test_dr70_manual.py' -v
# Opcional: verificar uma cópia local do original, sem incluir o PDF no Git.
python3 -B scripts/check_dr70_manual.py --pdf /caminho/dr70.pdf
# Comparador moderno, execução local; GCC/G++ se a plataforma não tiver wheel.
CC=gcc CXX=g++ uv run --no-project --with pyswisseph==2.10.3.2 \
  python -B scripts/check_dr70_manual.py --modern
CC=gcc CXX=g++ uv run --no-project --with pyswisseph==2.10.3.2 \
  python -B -m unittest discover -s experiments/dr70-manual-1978 -p test_dr70_manual.py -v
```

[Dados estruturados](../data/documentary-observations/dr70-manual-1978.json). O comando básico valida a classificação, família, páginas, precisão, IDs de casas e separação do corpus instrumental. A opção moderna usa Swiss Ephemeris 2.10.03 com Moshier para planetas e Placidus para casas, interpreta o GMT digitado como UT e separa **moderno menos manual** da resolução de exibição. Meia unidade de exibição (30″ ou 0,5″) é um diagnóstico de concordância sob arredondamento ao mais próximo, **não** um limite de erro da máquina nem uma regra histórica demonstrada. A suíte testa a integridade do diagnóstico, não exige que o aparelho “bata” com a efeméride. Os exemplos não constituem amostra cega; não calibrar e depois chamar de holdout. `data/fidelity/observations.json` continua separado.

### Primeira execução moderna

| Caso | Moderno menos manual (segundos de arco) |
| --- | --- |
| Carter | H01 −9,36″; H02 −15,92″; H10 −7,50″; Sol +2,42″; Lua −12,73″; Urano +24,77″, com movimento retrógrado também no cálculo moderno. |
| Leo natal | H01 −5,56″; H02 +5,49″; Sol −0,17″; Lua +34,51″. |
| LIST | Sol em 01/02 +3,01″; Sol em 02/02 +3,05″. |

Oito dos doze campos ficam até meia unidade do visor. A Lua de Leo é a exceção entre os campos de 1′; o Sol de Carter e as duas linhas de LIST ultrapassam meia unidade entre os campos de 1″. São discrepâncias para investigar, não um diagnóstico de erro de firmware ou uma identificação do algoritmo.

## Experimentos candidatos, subordinados ao roadmap

1. **Teclado e estados.** Cruzar a sequência do exercício Carter e os estados do visor com a especificação M1. No M2, consolidar entradas, teclas e saídas em duas leituras; separar o que a imagem demonstra de inferências sobre persistência, erros e cancelamento.
2. **Serialização.** Implementar um renderizador de CHART, TABLE e SCAN usando trechos transcritos com dupla leitura; comparar posição de colunas, glyphs, sinais de movimento e largura sem usar Carlson como gabarito de valores. Depois estender a PRINT e LIST; testar contagem, transição de dia, intervalos fracionários e parada.
3. **Progressões.** Usar as duas datas de Alan Leo e a data derivada para distinguir SEC automático de aproximação de grau por ano e arco solar. Exigir previsões separadas para ST, Ascendente e posições de Sol e Lua; manter o segundo caso como verificação de interpolação, não como família independente.
4. **Arredondamento e variações.** Expandir por uma variável de cada vez (casas, hemisfério, segundos, mudança de data e limites). O seletor da [pág. 13](https://www.dvq.com/docs/manuals/dr70.pdf#page=13) documenta sete posições, inclusive DALTON; a [lista editorial contemporânea](tim-smith-matrix-1978.md) traz seis. Não inferir troca de hardware da omissão. Escolher outra família independente para validar qualquer hipótese calibrada.
5. **Instrumento.** Procurar exemplar e impressão com custódia verificável, revisão identificável e comandos/entrada gravados. Só então admitir casos instrumentais e avançar para uma hipótese de firmware/CPU; o manual não supre essa falta.

## Continuidade histórica (#1)

O número da [capa, pág. 1](https://www.dvq.com/docs/manuals/dr70.pdf#page=1) é 273-8779, associado a Digicomp Inc, Om P. Gupta e Terrace Hill nos [diretórios Manning de 1977, p. 261](https://www.tcpl.org/sites/default/files/content/archive/ICD_1977A-F.pdf#page=97) e [1978, p. 237](https://www.tcpl.org/sites/default/files/content/archive/ICD_1978A-F.pdf#page=83). A [carta de 1978, pág. 142](https://www.dvq.com/docs/manuals/dr70.pdf#page=142) usa Research Corporation, Terrace Hill e 273-5900, também publicado no [anúncio de 1980, BYTE p. 58](https://www.worldradiohistory.com/Archive-Byte/80s/Byte-1980-10.pdf). Isso vincula a operação comercial, não demonstra alteração de razão social, autoria técnica ou compartilhamento de hardware.
