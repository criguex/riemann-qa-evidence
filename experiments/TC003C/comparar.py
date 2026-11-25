"""TC003C · compara la salida de FLINT (calcular.py) con zeros6 de Odlyzko, en Decimal exacto, y corre los controles."""
import argparse
import gzip
import hashlib
import json
import random
import sys
from decimal import Decimal, getcontext

from flint import arb, ctx

getcontext().prec = 40
TOL = Decimal("4e-9")
COTA_RADIO = Decimal("1e-10")
SEMILLA = 20261125
BLOQUES = [(300001, 399000)] + [(10**5 * k + 1001, 10**5 * (k + 1) - 1000) for k in range(4, 10)]
T_PLAN = "600269.678"
T_PLAN_MAL = "600269.677"


def lee_tabla(ruta):
    with gzip.open(ruta, "rt", encoding="ascii") as f:
        return [Decimal(x) for x in f.read().split()]


def lee_flint(ruta):
    filas = []
    with open(ruta) as f:
        for linea in f:
            n, mid, rad, real_ok = linea.split("\t")
            filas.append((int(n), Decimal(mid), Decimal(rad), int(real_ok)))
    return filas


def compara(tabla, filas, tol, desplazar=0, alterar=None):
    """Devuelve (fallos, comparados, max|d|, lista de |d|). Con desplazar=1 el cero n se compara con la línea n+1."""
    fallos, difs = [], []
    for n, mid, rad, _ in filas:
        j = n - 1 + desplazar
        if j >= len(tabla):
            continue
        v = tabla[j] + (Decimal("1e-6") if alterar == n else 0)
        d = abs(v - mid)
        difs.append(d)
        if d > tol + rad:
            fallos.append({"n": n, "tabla": str(v), "flint": str(mid), "radio": str(rad), "dif": str(d)})
    return fallos, len(difs), max(difs), difs


def n_exacto(t):
    ctx.prec = 64
    c = arb(t).zeta_nzeros()
    return c


def punto_medio(a, b):
    return (a + b) / 2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tabla")
    ap.add_argument("flint")
    ap.add_argument("--salida", required=True)
    ap.add_argument("--difs", required=True, help="archivo con todas las diferencias (n, |d|)")
    ap.add_argument("--previo", required=True, help="salida de FLINT de TC003, para H5 (cobertura)")
    a = ap.parse_args()
    tabla = lee_tabla(a.tabla)
    filas = lee_flint(a.flint)
    res = {"tabla_lineas": len(tabla), "filas_flint": len(filas)}
    res["H5_lineas_2001052"] = len(tabla) == 2001052
    res["H5_crecientes"] = all(x < y for x, y in zip(tabla, tabla[1:]))
    indices = [f[0] for f in filas]
    res["indices_unicos_y_crecientes"] = all(x < y for x, y in zip(indices, indices[1:]))

    # H5 cobertura
    previos = {int(l.split("\t", 1)[0]) for l in open(a.previo)}
    nuevos = set(indices)
    unidos = {n for n in previos | nuevos if n <= 10**6}
    res["H5_cobertura"] = {"TC003_hasta_1e6": len([n for n in previos if n <= 10**6]), "TC003C": len(nuevos), "interseccion": len(previos & nuevos),
                           "union_hasta_1e6": len(unidos), "union_es_1_a_1e6": unidos == set(range(1, 10**6 + 1)), "TC003C_max": max(nuevos)}

    # H1
    fallos, comparados, peor, difs = compara(tabla, filas, TOL)
    res["H1"] = {"comparados": comparados, "fallos": len(fallos), "indices_que_fallan": [f["n"] for f in fallos][:200],
                 "primeros_fallos": fallos[:20], "max_dif": str(peor)}
    cajas = [0] * 5
    for d in difs:
        cajas[min(int(d / Decimal("1e-9")), 4)] += 1
    res["H1"]["histograma_cajas_1e-9"] = {"[0,1)": cajas[0], "[1,2)": cajas[1], "[2,3)": cajas[2], "[3,4)": cajas[3], ">=4": cajas[4]}
    media = sum(difs) / len(difs)
    res["H1"]["media_dif"] = str(media)
    with open(a.difs, "w") as f:
        for (n, *_), d in zip(filas, difs):
            f.write(f"{n}\t{d}\n")
    res["difs_sha256"] = hashlib.sha256(open(a.difs, "rb").read()).hexdigest()

    # H3, H4
    res["H3_parte_real_exacta"] = {"si": sum(f[3] for f in filas), "de": len(filas)}
    radios = [f[2] for f in filas]
    res["H4_radio"] = {"max": str(max(radios)), "sobre_cota": sum(1 for r in radios if r > COTA_RADIO), "cota": str(COTA_RADIO)}

    # H2
    por_n = {f[0]: f[1] for f in filas}
    conteos = []
    for ini, fin in BLOQUES:
        for n_esperado, g_a, g_b in ((fin, fin, fin + 1), (ini - 1, ini - 1, ini)):
            if n_esperado == 0:
                continue
            ga = tabla[g_a - 1]
            gb = tabla[g_b - 1]
            t = punto_medio(ga, gb)
            c = n_exacto(str(t))
            conteos.append({"T": str(t), "esperado": n_esperado, "N": c.str(), "exacto": bool(c.rad() == 0 and c.mid() == n_esperado)})
    res["H2_extremos"] = conteos
    c_plan = n_exacto(T_PLAN)
    res["H2_T_plan_corregido"] = {"T": T_PLAN, "N": c_plan.str(), "exacto_1e6": bool(c_plan.rad() == 0 and c_plan.mid() == 10**6)}
    res["H2_ok"] = all(c["exacto"] for c in conteos) and res["H2_T_plan_corregido"]["exacto_1e6"]
    # fila 10^6 de FLINT vs tabla
    res["cero_1e6"] = {"flint": str(por_n.get(10**6)), "tabla": str(tabla[10**6 - 1])}

    # Controles
    rng = random.Random(SEMILLA)
    i = rng.randrange(len(indices))
    n_alt = indices[i]
    f1, _, _, _ = compara(tabla, filas, TOL, alterar=n_alt)
    res["C1"] = {"indice_alterado": n_alt, "fallos": len(f1), "indices": [f["n"] for f in f1][:10]}
    f2, c2, p2, _ = compara(tabla, filas, TOL, desplazar=1)
    res["C2"] = {"comparados": c2, "fallos": len(f2), "fraccion": len(f2) / c2, "max_dif": str(p2)}
    f3, c3, _, _ = compara(tabla, filas, Decimal("1e-12"))
    res["C3"] = {"comparados": c3, "fallos": len(f3), "fraccion": len(f3) / c3}
    c4 = n_exacto(T_PLAN_MAL)
    res["C4"] = {"T": T_PLAN_MAL, "N": c4.str()}
    with open(a.salida, "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps({"H5": res["H5_cobertura"], "H1_fallos": res["H1"]["fallos"], "H1_max": res["H1"]["max_dif"], "H2_ok": res["H2_ok"],
                      "H3": res["H3_parte_real_exacta"], "H4": res["H4_radio"], "C1": res["C1"], "C2_frac": res["C2"]["fraccion"],
                      "C3_frac": res["C3"]["fraccion"], "C4": res["C4"]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
