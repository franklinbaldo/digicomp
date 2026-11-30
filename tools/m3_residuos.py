"""Resíduos do corpus de referência contra uma efeméride moderna (marco M3).

Uso: python3 tools/m3_residuos.py CAMINHO/de440s.bsp [--holdout]

Segue docs/m3-pre-registro.md. Precisa do Skyfield. Só mede: nenhum valor
do corpus é alterado. Todas as longitudes em minutos de arco.
"""
import json
import math
import sys

from skyfield.api import load, load_file
from skyfield.framelib import ecliptic_frame

SIGNOS = ["ARI", "TAU", "GEM", "CAN", "LEO", "VIR", "LIB", "SCO", "SAG", "CAP", "AQU", "PIS"]
CORPOS = {"<SUN>": "sun", "<MOO>": "moon", "<MER>": "mercury", "<VEN>": "venus", "<MAR>": "mars barycenter",
          "<JUP>": "jupiter barycenter", "<SAT>": "saturn barycenter", "<URA>": "uranus barycenter",
          "<NEP>": "neptune barycenter", "<PLU>": "pluto barycenter"}
# Casos do pré-registro: folha -> lista de instantes (ano, mês, dia, hora, minuto, segundo), na ordem impressa.
CASOS = {257: [(1860, 8, 7, 5, 51, 35)], 246: [(1895, 8, 7, 12, 0, 0)],
         276: [(1979, 2, 1, 12, 0, 0), (1979, 2, 2, 12, 0, 0)], 277: [(1979, 3, 26, 12, 0, 0)],
         281: [(1979, 3, 1, 12, 0, 0), (1979, 3, 2, 12, 0, 0)]}
LUGARES = {258: (51 + 29 / 60 + 30 / 3600, -(30 / 3600)), 355: (51 + 29 / 60 + 30 / 3600, -(30 / 3600)),
           279: (42.5, -76.5)}


def minutos(posicao):
    """'14<LEO>52 45' -> (minutos de arco desde 0 Áries, tem_segundos)."""
    graus, resto = posicao.split("<")
    signo, resto = resto.split(">")
    partes = resto.split()
    valor = (SIGNOS.index(signo) * 30 + int(graus)) * 60 + int(partes[0])
    if len(partes) == 2:
        return valor + int(partes[1]) / 60, True
    return valor, False


def dif(a, b):
    """a - b em minutos de arco, reduzido a (-180°, 180°]."""
    return (a - b + 10800) % 21600 - 10800


class Ceu:
    def __init__(self, caminho):
        self.ts = load.timescale(builtin=True)
        self.eph = load_file(caminho)
        self.terra = self.eph["earth"]

    def instante(self, caso, escala="ut"):
        return (self.ts.ut1 if escala == "ut" else self.ts.tt)(*caso)

    def longitude(self, corpo, t, nutacao=True, aberracao=True):
        visto = self.terra.at(t).observe(self.eph[corpo])
        if aberracao:
            visto = visto.apparent()
        _, lon, _ = visto.frame_latlon(ecliptic_frame)
        valor = lon.degrees
        if not nutacao:
            valor -= math.degrees(t._nutation_angles_radians[0])
        return (valor % 360) * 60

    def nodo_medio(self, t):
        T = (t.tt - 2451545.0) / 36525
        omega = 125.0445479 - 1934.1362891 * T + 0.0020754 * T * T + T ** 3 / 467441 - T ** 4 / 60626200
        return (omega % 360) * 60

    def nodo_verdadeiro(self, t):
        r, v = self.terra.at(t).observe(self.eph["moon"]).frame_xyz_and_velocity(ecliptic_frame)
        r, v = r.au, v.au_per_d
        hx = r[1] * v[2] - r[2] * v[1]
        hy = r[2] * v[0] - r[0] * v[2]
        return (math.degrees(math.atan2(hx, -hy)) % 360) * 60

    def casas_placidus(self, t, lat, lon_leste):
        """Cúspides 10, 11, 12, 1, 2, 3 de Placidus pela divisão dos semiarcos."""
        eps = t._mean_obliquity_radians + t._nutation_angles_radians[1]
        ramc = math.radians((t.gast * 15 + lon_leste) % 360)
        phi = math.radians(lat)

        def eclip(ra):
            return (math.degrees(math.atan2(math.sin(ra), math.cos(ra) * math.cos(eps))) % 360) * 60

        def cuspide(fracao, diurno):
            ra = ramc + (fracao * math.pi / 2 if diurno else math.pi - fracao * math.pi / 2)
            for _ in range(50):
                decl = math.atan(math.sin(ra) * math.tan(eps))
                ad = math.asin(math.tan(phi) * math.tan(decl))
                if diurno:
                    ra = ramc + fracao * (math.pi / 2 + ad)
                else:
                    ra = ramc + math.pi - fracao * (math.pi / 2 - ad)
            return eclip(ra)

        asc = (math.degrees(math.atan2(math.cos(ramc), -(math.sin(ramc) * math.cos(eps)
                                                         + math.tan(phi) * math.sin(eps)))) % 360) * 60
        return {"H10": eclip(ramc), "H11": cuspide(1 / 3, True), "H12": cuspide(2 / 3, True),
                "H01": asc, "H02": cuspide(2 / 3, False), "H03": cuspide(1 / 3, False)}


def carregar():
    corpus = json.load(open("data/manual-1978/corpus/posicoes.json", encoding="utf-8"))
    return {f["folha"]: f for f in corpus["folhas"]}


def pares_por_caso(folha, numero):
    """Emparelha as posições rotuladas com os instantes do caso pela ordem de leitura:
    a i-ésima ocorrência de um rótulo na página pertence ao i-ésimo instante."""
    instantes = CASOS[numero]
    por_rotulo = {}
    for p in folha["posicoes"]:
        if isinstance(p["rotulo"], str) and p["rotulo"]:
            por_rotulo.setdefault(p["rotulo"], []).append(p["posicao"])
    for rotulo, valores in por_rotulo.items():
        if len(valores) == len(instantes):
            for instante, valor in zip(instantes, valores):
                yield rotulo, instante, valor


def main(caminho):
    ceu, folhas = Ceu(caminho), carregar()

    print("== Pergunta 1: arredondamento (teste interno) ==")
    for numero, folha in sorted(folhas.items()):
        if folha["conjunto"] != "desenvolvimento":
            continue
        com_seg = [p["posicao"] for p in folha["posicoes"] if len(p["posicao"].split()) == 2 and p["rotulo"] == ""]
        sois = [p["posicao"] for p in folha["posicoes"] if p["rotulo"] == "<SUN>" and len(p["posicao"].split()) == 1]
        for sol in sois:
            for cs in com_seg:
                if cs.startswith(sol[:7]) or abs(dif(minutos(cs)[0], minutos(sol)[0])) < 1.01:
                    seg = int(cs.split()[1])
                    print(f"folha {numero}: cabeçalho {cs}  mapa {sol}  -> "
                          + ("não discrimina" if seg < 30 else ("truncamento" if cs.split()[0] == sol else "arredondamento")))

    print("\n== Perguntas 2 e 3: Sol com segundos, resíduo em segundos de arco (impresso - comparador) ==")
    variantes = {"A": (True, True), "B": (False, True), "C": (True, False), "D": (False, False)}
    tabela = {}
    for numero in (257, 246, 276, 281):
        for rotulo, instante, valor in pares_por_caso(folhas[numero], numero):
            if rotulo != "<SUN>":
                continue
            impresso, tem_seg = minutos(valor)
            assert tem_seg
            for escala in ("ut", "tt"):
                t = ceu.instante(instante, escala)
                for nome, (nut, abe) in variantes.items():
                    r = dif(impresso, ceu.longitude("sun", t, nut, abe)) * 60
                    tabela.setdefault((escala, nome), []).append((instante[:3], r))
    print("instantes:", [i for i, _ in tabela[("ut", "A")]])
    for (escala, nome), linhas in sorted(tabela.items()):
        rs = [r for _, r in linhas]
        print(f"{escala} {nome}: " + " ".join(f"{r:+6.1f}" for r in rs)
              + f"  | máx|r| {max(abs(r) for r in rs):5.2f}  média 1979 {sum(rs[2:])/4:+5.2f}")

    print("\n== Pergunta 4: perfil por corpo (variante A), minutos de arco, hora lida como UT e como TT ==")
    print("truncamento: valor da máquina em [impresso, impresso+1'); intervalo do resíduo = [d, d+1)")
    for numero in (257, 246, 277, 281):
        for rotulo, instante, valor in sorted(pares_por_caso(folhas[numero], numero), key=lambda x: (x[1], x[0])):
            if rotulo not in CORPOS:
                continue
            impresso, tem_seg = minutos(valor)
            faixas = []
            for escala in ("ut", "tt"):
                d = dif(impresso, ceu.longitude(CORPOS[rotulo], ceu.instante(instante, escala)))
                faixas.append(f"{d:+7.2f}         " if tem_seg else f"[{d:+6.2f},{d+1:+6.2f})")
            print(f"folha {numero} {instante[0]}-{instante[1]:02d}-{instante[2]:02d} {rotulo:6s} {valor:14s} UT {faixas[0]}  TT {faixas[1]}")

    print("\nTolerância por corpo para o holdout: maior |d| no desenvolvimento + 0,5 (d = impresso - comparador)")
    for escala in ("ut", "tt"):
        maximos = {}
        for numero in (257, 246, 277, 281):
            for rotulo, instante, valor in pares_por_caso(folhas[numero], numero):
                if rotulo in CORPOS:
                    d = dif(minutos(valor)[0], ceu.longitude(CORPOS[rotulo], ceu.instante(instante, escala)))
                    maximos.setdefault(rotulo, []).append(d)
        print(f"  {escala}: " + "  ".join(f"{r} {max(abs(x) for x in v) + 0.5:.2f}" for r, v in sorted(maximos.items())))
        planetas = [x for r, v in maximos.items() if r not in ("<SUN>", "<MOO>", "<PLU>") for x in v]
        print(f"  {escala}: d médio de Mercúrio a Netuno {sum(planetas)/len(planetas):+.2f} em {len(planetas)} posições; "
              f"mín {min(planetas):+.2f} máx {max(planetas):+.2f}")

    print("\n== Pergunta 5: nodo, minutos de arco (intervalo sob truncamento) ==")
    for numero in (257, 246, 281):
        for rotulo, instante, valor in pares_por_caso(folhas[numero], numero):
            if rotulo != "<NNODE>":
                continue
            impresso, _ = minutos(valor)
            t = ceu.instante(instante)
            dm, dv = dif(impresso, ceu.nodo_medio(t)), dif(impresso, ceu.nodo_verdadeiro(t))
            print(f"folha {numero} {instante[:3]} {valor}: médio [{dm:+8.2f}, {dm+1:+8.2f})  verdadeiro [{dv:+8.2f}, {dv+1:+8.2f})")

    print("\n== Pergunta 6: casas ==")
    def rotulados(numero):
        return {p["rotulo"]: minutos(p["posicao"])[0] for p in folhas[numero]["posicoes"] if isinstance(p["rotulo"], str)}

    print("Placidus contra o comparador, minutos de arco (intervalo sob truncamento):")
    for numero, instante in ((258, CASOS[257][0]), (279, (1979, 3, 26, 12, 0, 0))):
        lat, lon = LUGARES[numero]
        calculado = ceu.casas_placidus(ceu.instante(instante), lat, lon)
        for rot, impresso in sorted(rotulados(numero).items()):
            if rot in calculado:
                d = dif(impresso, calculado[rot])
                print(f"  folha {numero} {rot}: [{d:+7.2f}, {d+1:+7.2f})")

    print("Porphyry, teste interno (folha 355): desvio de cada cúspide intermediária da trissecção, em minutos")
    h = rotulados(355)
    for a_, b_, meio in (("H10", "H01", ("H11", "H12")), ("H01", "H04", ("H02", "H03"))):
        arco = dif(h[b_], h[a_]) % 21600
        for k, rot in enumerate(meio, 1):
            esperado = (h[a_] + k * arco / 3) % 21600
            print(f"  {rot}: impresso - trissecção = {dif(h[rot], esperado):+6.2f}")

    print("Casas iguais, teste interno (folha 357 contra o Ascendente da folha 258):")
    asc = rotulados(258)["H01"] % 1800
    print("  todas no minuto do Ascendente:", all(v % 1800 == asc for v in rotulados(357).values()))


def holdout(caminho):
    """Parte 2: só depois de as respostas do desenvolvimento estarem commitadas."""
    import re
    ceu, folhas = Ceu(caminho), carregar()
    tolerancias = {}
    for escala in ("ut", "tt"):
        for numero in (257, 246, 277, 281):
            for rotulo, instante, valor in pares_por_caso(folhas[numero], numero):
                if rotulo in CORPOS and rotulo != "<SUN>":
                    d = dif(minutos(valor)[0], ceu.longitude(CORPOS[rotulo], ceu.instante(instante, escala)))
                    tolerancias[(escala, rotulo)] = max(tolerancias.get((escala, rotulo), 0), abs(d) + 0.5)
    leitura = json.load(open("data/manual-1978/leituras/m2-leitor2-lote4.json", encoding="utf-8"))
    print("== Holdout: folhas 297 e 298, rótulo de planeta concorde entre os leitores ==")
    contagem = {"ut": [0, 0], "tt": [0, 0]}
    for impressao in sorted(leitura, key=lambda p: (p["folha"], p["ordem"])):
        numero = impressao["folha"]
        if numero not in (297, 298):
            continue
        mes, dia, ano, hora = map(int, re.search(r"DRDT (\d\d)\.(\d\d)\.(\d{4}) (\d\d)\.00", impressao["linhas_cabecalho"][0]).groups())
        instante = (ano, mes, dia, hora, 0, 0)
        concordes = {p["posicao"]: p["rotulo"] for p in folhas[numero]["posicoes"] if isinstance(p["rotulo"], str)}
        print(f"folha {numero}, {ano}-{mes:02d}-{dia:02d} {hora}h GMT")
        for item in impressao["itens"]:
            rotulo = item["rotulo"]
            achado = re.match(r"\d{2}<[A-Z]{3}>\d{2}", item["valor"])
            if rotulo not in CORPOS or not achado or concordes.get(achado.group()) != rotulo:
                continue
            linha = f"  {rotulo:6s} {achado.group():10s}"
            for escala in ("ut", "tt"):
                d = dif(minutos(achado.group())[0], ceu.longitude(CORPOS[rotulo], ceu.instante(instante, escala)))
                if rotulo == "<SUN>":
                    passa = d - 0.06 <= 0 < d + 1 + 0.06
                    linha += f"  {escala.upper()} [{d:+5.2f},{d+1:+5.2f}) {'passa' if passa else 'FORA'}"
                else:
                    tol = tolerancias[(escala, rotulo)]
                    passa = abs(d) <= tol
                    linha += f"  {escala.upper()} d {d:+5.2f} tol {tol:4.2f} {'passa' if passa else 'FORA'}"
                contagem[escala][0] += passa
                contagem[escala][1] += 1
            print(linha)
        sol = [l for l in impressao["linhas_cabecalho"] if re.fullmatch(r"\d{2}<[A-Z]{3}>\d{2} \d{2}", l)]
        for valor in sol:
            rs = [dif(minutos(valor)[0], ceu.longitude("sun", ceu.instante(instante, e))) * 60 for e in ("ut", "tt")]
            print(f"  (fora do teste pré-registrado) Sol com segundos {valor}: UT {rs[0]:+.1f}\"  TT {rs[1]:+.1f}\"")
    for escala, (passam, total) in contagem.items():
        print(f"{escala.upper()}: {passam} de {total} posições dentro da tolerância")


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[2] == "--holdout":
        holdout(sys.argv[1])
    else:
        main(sys.argv[1])
