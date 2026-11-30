"""Monta o corpus de referência a partir das duas leituras independentes.

Uso: python3 -I tools/montar_corpus.py

Lê data/manual-1978/leituras/m2-leitor{1,2}-lote*.json e escreve
data/manual-1978/corpus/posicoes.json. Uma posição só entra como
"lido-duas-vezes" se os dois leitores a leram igual na mesma folha.
Rótulo e sufixo são registrados à parte: quando os leitores discordam,
ficam as duas formas. As posições saem na ordem em que o leitor 2 leu a
página, para não perder a sequência das tabelas. Nada é corrigido nem calculado.
"""
import collections
import glob
import json
import re

POSICAO = re.compile(r"(\d{2}<[A-Z]{3}>\d{2}(?: \d{2})?)(\S*)")
HOLDOUT = {251, 253, 282, 297, 298, 335, 356}
FORA_DO_ESCOPO = {335: "saída de busca de trânsitos, não tabela de posições",
                  339: "sem fac-símile de impressora, só desenhos do display"}
# Divergências decididas olhando a imagem em 300 dpi (ver docs/corpus-de-referencia.md).
RESOLVIDAS = {(281, "27<SAG>25"): "27<CAP>25", (281, "28<SAG>35"): "28<CAP>35"}


def entradas(impressao):
    for item in impressao.get("itens", []):
        for pos, resto in POSICAO.findall(str(item.get("valor", ""))):
            yield pos, str(item.get("rotulo", "")), resto
    for linha in impressao.get("linhas_cabecalho", []) + impressao.get("linhas_livres", []):
        for pos, resto in POSICAO.findall(str(linha)):
            yield pos, "", resto


def ler(leitor):
    por_folha = collections.defaultdict(lambda: {"cabecalhos": [], "posicoes": collections.defaultdict(list)})
    for caminho in sorted(glob.glob(f"data/manual-1978/leituras/m2-leitor{leitor}-lote*.json")):
        impressoes = sorted(json.load(open(caminho, encoding="utf-8")), key=lambda p: (p["folha"], p["ordem"]))
        for impressao in impressoes:
            folha = por_folha[impressao["folha"]]
            folha["cabecalhos"] += [re.sub(r"\s+", " ", c).strip() for c in impressao.get("linhas_cabecalho", [])]
            for pos, rotulo, sufixo in entradas(impressao):
                pos = RESOLVIDAS.get((impressao["folha"], pos), pos)
                folha["contador"] = folha.get("contador", 0) + 1
                folha["posicoes"][pos].append((rotulo, sufixo, folha["contador"]))
    return por_folha


def par(a, b):
    return a if a == b else {"leitor_1": a, "leitor_2": b}


def main():
    um, dois = ler(1), ler(2)
    resolvidas_para = set(RESOLVIDAS.values())
    saida = []
    for numero in sorted(set(um) | set(dois)):
        if numero in FORA_DO_ESCOPO:
            continue
        f1, f2 = um[numero], dois[numero]
        posicoes = []
        for pos in sorted(set(f1["posicoes"]) | set(f2["posicoes"])):
            l1, l2 = f1["posicoes"].get(pos, []), f2["posicoes"].get(pos, [])
            for i in range(max(len(l1), len(l2))):
                a = l1[i] if i < len(l1) else None
                b = l2[i] if i < len(l2) else None
                if a and b:
                    estado = "resolvido-pela-imagem" if (numero, pos) in {(n, v) for (n, _), v in RESOLVIDAS.items()} else "lido-duas-vezes"
                    posicoes.append({"posicao": pos, "rotulo": par(a[0], b[0]), "sufixo": par(a[1], b[1]),
                                     "estado": estado, "ordem_de_leitura": b[2]})
                else:
                    so = a or b
                    posicoes.append({"posicao": pos, "rotulo": so[0], "sufixo": so[1],
                                     "estado": "so-leitor-1" if a else "so-leitor-2", "ordem_de_leitura": so[2]})
        # Ordem em que o leitor 2 leu a página: preserva a sequência das tabelas e das linhas.
        posicoes.sort(key=lambda p: p["ordem_de_leitura"])
        saida.append({"folha": numero,
                      "conjunto": "holdout" if numero in HOLDOUT else "desenvolvimento",
                      "cabecalhos": {"leitor_1": f1["cabecalhos"], "leitor_2": f2["cabecalhos"]}
                      if f1["cabecalhos"] != f2["cabecalhos"] else f1["cabecalhos"],
                      "posicoes": posicoes})
    corpus = {"fonte": "F19, manual do DR-70 de 1978", "classe": "referência do fabricante",
              "fora_do_escopo": {str(k): v for k, v in FORA_DO_ESCOPO.items()}, "folhas": saida}
    json.dump(corpus, open("data/manual-1978/corpus/posicoes.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    estados = collections.Counter(p["estado"] for f in saida for p in f["posicoes"])
    rotulo_ok = sum(isinstance(p["rotulo"], str) for f in saida for p in f["posicoes"])
    sufixo_ok = sum(isinstance(p["sufixo"], str) for f in saida for p in f["posicoes"])
    total = sum(estados.values())
    print(dict(estados), "| total", total, "| rótulo concorde", rotulo_ok, "| sufixo concorde", sufixo_ok)
    for conjunto in ("desenvolvimento", "holdout"):
        print(conjunto, sum(len(f["posicoes"]) for f in saida if f["conjunto"] == conjunto),
              [f["folha"] for f in saida if f["conjunto"] == conjunto])


if __name__ == "__main__":
    main()
