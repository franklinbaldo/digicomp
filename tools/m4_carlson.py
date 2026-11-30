"""Análise exploratória da figura 1 de Carlson (marco M4). Fora do pré-registro.

Uso: python3 tools/m4_carlson.py CAMINHO/de440s.bsp

Segue o procedimento de docs/m4-resultados.md. Precisa do Skyfield e do
pyswisseph (só para as casas). Reconstrói instante e lugar a partir do Sol e
dos ângulos impressos; esses são parâmetros ajustados, não entradas lidas.
Não imprime a hora nem o lugar reconstruídos.
"""
import json
import math
import re
import sys

import swisseph
from skyfield.framelib import ecliptic_frame

from m3_residuos import CORPOS, Ceu, dif, minutos

POS = re.compile(r"\d{2}<[A-Z]{3}>\d{2}(?: \d{2})?")
NOMES = dict(CORPOS, **{"<NNODE>": None})


def comuns(ordem):
    """Posições da impressão lidas de forma idêntica pelos dois leitores."""
    conjuntos = []
    for leitor in (1, 2):
        dados = json.load(open(f"data/carlson-1985/figura-1-leitor{leitor}.json", encoding="utf-8"))
        obj = next(o for o in dados if o["ordem"] == ordem)
        textos = [i["valor"] for i in obj["itens"]] + obj["linhas_livres"]
        conjuntos.append({p for t in textos for p in POS.findall(str(t))})
    return sorted(conjuntos[0] & conjuntos[1])


def raiz(f, a, b):
    fa = f(a)
    for _ in range(60):
        m = (a + b) / 2
        fm = f(m)
        if (fa <= 0) == (fm <= 0):
            a, fa = m, fm
        else:
            b = m
    return (a + b) / 2


def instante_do_sol(ceu, alvo, ano, mes_aprox):
    """Instante TT, em dia juliano, em que a longitude aparente do Sol é o alvo (minutos de arco)."""
    t0 = ceu.ts.tt(ano, mes_aprox, 1).tt
    f = lambda jd: dif(ceu.longitude("sun", ceu.ts.tt_jd(jd)), alvo)
    return raiz(f, t0, t0 + 45)


def calculados(ceu, t):
    saida = {r: ceu.longitude(n, t) for r, n in CORPOS.items()}
    saida["<NNODE>"] = ceu.nodo_verdadeiro(t)
    saida["<SNODE>"] = (saida["<NNODE>"] + 10800) % 21600
    return saida


def confrontar(titulo, impressas, calc):
    print(titulo)
    usadas = set()
    for rotulo, valor in sorted(calc.items(), key=lambda x: x[1]):
        melhor = min(impressas, key=lambda p: abs(dif(minutos(p)[0], valor)))
        d = dif(minutos(melhor)[0], valor)
        marca = "" if abs(d) < 3 else "   <- sem posição impressa próxima"
        if abs(d) < 3:
            usadas.add(melhor)
        print(f"  {rotulo:8s} calculado {int(valor // 60 // 30):2d}s {valor / 60 % 30:6.3f}°  impresso {melhor:13s} d {d:+7.2f}'{marca}")
    print("  impressas sem corpo calculado:", [p for p in impressas if p not in usadas])


def main(caminho):
    ceu = Ceu(caminho)
    natal = comuns(1)
    sol_natal = minutos("28<VIR>34 40")[0] + 0.5 / 60  # leitura única do coordenador; meio do intervalo de 1"
    lentos = {"<JUP>": "27<CAP>19", "<SAT>": "23<CAP>16", "<URA>": "28<LEO>11"}

    print("== 1. Ano ==")
    notas = []
    for ano in range(1900, 1982):
        jd = instante_do_sol(ceu, sol_natal, ano, 9)
        t = ceu.ts.tt_jd(jd)
        erro = sum(abs(dif(minutos(v)[0], ceu.longitude(CORPOS[r], t))) for r, v in lentos.items())
        notas.append((erro, ano, jd))
    notas.sort()
    print("  três melhores anos (soma dos desvios de Júpiter, Saturno e Urano, em minutos):",
          [(a, round(e, 1)) for e, a, _ in notas[:3]])
    _, ano, jd0 = notas[0]
    t0 = ceu.ts.tt_jd(jd0)
    print(f"  ano escolhido: {ano}; data civil {t0.utc_strftime('%Y-%m-%d')}")

    print("\n== 2. Teste natal ==")
    confrontar("  posições do mapa em caixas lidas igual pelos dois leitores, contra os corpos calculados:", natal, calculados(ceu, t0))

    print("\n== 3. Progressão ==")
    sec = comuns(5)
    sol_sec = minutos("17<LIB>47 05")[0] + 0.5 / 60
    jd1 = raiz(lambda jd: dif(ceu.longitude("sun", ceu.ts.tt_jd(jd)), sol_sec), jd0, jd0 + 60)
    t1 = ceu.ts.tt_jd(jd1)
    confrontar("  tabela 5 contra os corpos calculados no instante progredido:", sec, calculados(ceu, t1))
    alvo = ceu.ts.tt(1981, 4, 1).tt
    dias, anos = jd1 - jd0, (alvo - jd0) / 365.2422
    print(f"  intervalo progredido {dias:.4f} dias; de nascimento a 1981-04-01 0h: {anos:.4f} anos trópicos; razão {dias / anos:.5f} dia/ano")
    print(f"  data em que a progressão de um dia por ano trópico cai: 1981-04-01 {((dias - anos) * 365.2422 * 24):+.1f} h")

    print("\n== 4. Lugar e casas ==")
    eps = math.degrees(t0._mean_obliquity_radians + t0._nutation_angles_radians[1])
    mc_alvo, asc_alvo = minutos("25<VIR>08")[0] + 0.5, minutos("09<SAG>08")[0] + 0.5

    def casas(armc, lat, sistema):
        cuspides, angulos = swisseph.houses_armc(armc, lat, eps, sistema)
        return [c * 60 for c in cuspides], angulos[0] * 60, angulos[1] * 60

    armc = raiz(lambda a: dif(casas(a, 40.0, b"K")[2], mc_alvo), 150, 200)
    lat = raiz(lambda la: dif(casas(armc, la, b"K")[1], asc_alvo), 10, 60)
    print(f"  solução encontrada; latitude arredondada {round(lat)}°N")
    tabela = {"H11": "19<LIB>58", "H12": "14<SCO>29", "H02": "05<CAP>59", "H03": "09<AQU>38"}
    for nome, sistema in (("Koch", b"K"), ("Placidus", b"P")):
        cusp, asc, mc = casas(armc, lat, sistema)
        print(f"  {nome}: " + "  ".join(f"{h} d {dif(minutos(v)[0], cusp[int(h[1:]) - 1]):+6.2f}'" for h, v in tabela.items()))
    caixas = {"H11": "24<LIB>51", "H12": "18<SCO>38"}
    for nome, sistema in (("Koch", b"K"), ("Placidus", b"P"), ("Campanus", b"C"), ("Regiomontanus", b"R"), ("Porphyry", b"O"), ("Meridian", b"X")):
        cusp, _, _ = casas(armc, lat, sistema)
        print(f"  mapa em caixas contra {nome}: " + "  ".join(f"{h} d {dif(minutos(v)[0], cusp[int(h[1:]) - 1]):+8.2f}'" for h, v in caixas.items()))


if __name__ == "__main__":
    sys.path.insert(0, "tools")
    main(sys.argv[1])
