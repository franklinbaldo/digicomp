"""Confronta duas leituras independentes de fac-símiles do manual de 1978.

Uso: python3 -I tools/confrontar_leituras.py LEITURA_1.json LEITURA_2.json SAIDA.json

Cada leitura é uma lista de impressões {folha, ordem, linhas_cabecalho, itens}.
A saída traz, por impressão, cada campo com o estado "coincide" ou "diverge".
Nada é corrigido nem calculado: divergência se resolve olhando a imagem.
"""
import json
import re
import sys


def normalizar(texto):
    return re.sub(r"\s+", " ", str(texto)).strip()


def indexar(leitura):
    return {(p["folha"], p["ordem"]): p for p in leitura}


def confrontar_listas(a, b):
    campos = []
    for i in range(max(len(a), len(b))):
        x = normalizar(a[i]) if i < len(a) else None
        y = normalizar(b[i]) if i < len(b) else None
        campos.append({"leitura_1": x, "leitura_2": y,
                       "estado": "coincide" if x == y else "diverge"})
    return campos


def confrontar_itens(a, b):
    campos = []
    for i in range(max(len(a), len(b))):
        x = a[i] if i < len(a) else {}
        y = b[i] if i < len(b) else {}
        r1, v1 = normalizar(x.get("rotulo", "")), normalizar(x.get("valor", ""))
        r2, v2 = normalizar(y.get("rotulo", "")), normalizar(y.get("valor", ""))
        igual = (r1, v1) == (r2, v2) and bool(x) and bool(y)
        campos.append({"leitura_1": {"rotulo": r1, "valor": v1} if x else None,
                       "leitura_2": {"rotulo": r2, "valor": v2} if y else None,
                       "estado": "coincide" if igual else "diverge"})
    return campos


def main(caminho_1, caminho_2, caminho_saida):
    um = indexar(json.load(open(caminho_1, encoding="utf-8")))
    dois = indexar(json.load(open(caminho_2, encoding="utf-8")))
    saida, total, iguais = [], 0, 0
    for chave in sorted(set(um) | set(dois)):
        p1, p2 = um.get(chave, {}), dois.get(chave, {})
        cab = confrontar_listas(p1.get("linhas_cabecalho", []), p2.get("linhas_cabecalho", []))
        itens = confrontar_itens(p1.get("itens", []), p2.get("itens", []))
        for campo in cab + itens:
            total += 1
            iguais += campo["estado"] == "coincide"
        saida.append({"folha": chave[0], "ordem": chave[1],
                      "so_em": None if p1 and p2 else ("leitura_1" if p1 else "leitura_2"),
                      "linhas_cabecalho": cab, "itens": itens})
    json.dump(saida, open(caminho_saida, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"campos: {total}  coincidem: {iguais}  divergem: {total - iguais}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
