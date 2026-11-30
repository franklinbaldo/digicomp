"""Confronta as posições lidas por dois leitores, folha a folha, sem depender
de como cada um dividiu a página nem do rótulo que deu a cada valor.

Uso: python3 -I tools/confrontar_posicoes.py LEITURA_1.json LEITURA_2.json

Uma posição é graus + signo + minutos (+ segundos), como "27<LEO>36" ou
"14<LEO>52 45". Sufixos de movimento e rótulos ficam fora deste confronto:
são conferidos à parte. Nada é corrigido nem calculado.
"""
import collections
import json
import re
import sys

POSICAO = re.compile(r"(\d{2})<([A-Z]{3})>(\d{2})(?: (\d{2}))?")


def textos(impressao):
    yield from impressao.get("linhas_cabecalho", [])
    yield from impressao.get("linhas_livres", [])
    for item in impressao.get("itens", []):
        yield str(item.get("valor", ""))


def posicoes_por_folha(caminho):
    por_folha = collections.defaultdict(collections.Counter)
    for impressao in json.load(open(caminho, encoding="utf-8")):
        for texto in textos(impressao):
            for achado in POSICAO.finditer(texto):
                por_folha[impressao["folha"]][achado.groups()] += 1
    return por_folha


def formatar(posicao):
    graus, signo, minutos, segundos = posicao
    return f"{graus}<{signo}>{minutos}" + (f" {segundos}" if segundos else "")


def main(caminho_1, caminho_2):
    um, dois = posicoes_por_folha(caminho_1), posicoes_por_folha(caminho_2)
    for folha in sorted(set(um) | set(dois)):
        comuns = um[folha] & dois[folha]
        so_1, so_2 = um[folha] - comuns, dois[folha] - comuns
        print(f"folha {folha}: lidas por ambos {sum(comuns.values())}, "
              f"só leitura 1 {sum(so_1.values())}, só leitura 2 {sum(so_2.values())}")
        for nome, resto in (("só 1", so_1), ("só 2", so_2)):
            if resto:
                print(f"  {nome}: " + ", ".join(sorted(formatar(p) for p in resto.elements())))


if __name__ == "__main__":
    main(*sys.argv[1:3])
