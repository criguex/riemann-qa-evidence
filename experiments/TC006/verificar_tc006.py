"""TC-006: π(x) contra li(x) y la cota de Schoenfeld (solo numérico).

Registro previo: prereg/TC006-pi-contra-li.md.
Uso (desde la raíz del repo):
  python -I experiments/TC006/verificar_tc006.py --rust experiments/TC006/pi/target/release/pi \
      --puntos experiments/TC006/puntos.txt --tope-criba 100000000000 --tope-lucy 1000000000000 \
      --json evidence/TC006/tc006.json [--mutante MS1|ML1|MB1|ML2]

Código de salida (corrida real): 0 si los 4 controles responden; 2 si alguno no (partes inválidas).
Con --mutante: 3 si algún guardián (H1-H6, C1-C4) falla (KILLED), 0 si ninguno (SURVIVED).
"""
import argparse
import hashlib
import json
import subprocess
import sys
import time

import flint
import mpmath
import numpy as np
from flint import arb, ctx

MEMORIA = [4, 25, 168, 1229, 9592, 78498, 664579, 5761455, 50847534, 455052511,
           4118054813, 37607912018]  # pi(10^k), k=1..12, de memoria del asistente: SIN CONFIRMAR
DENSO = 10**6
NUMPY_TOPE = 10**8


def correr_rust(rust, modo, puntos, tope, mutante):
    cmd = [rust, modo, puntos, str(tope)] + ([mutante] if mutante in ("MS1", "ML1") else [])
    t0 = time.time()
    r = subprocess.run(cmd, capture_output=True, text=True, check=True)
    out = {}
    for linea in r.stdout.splitlines():
        x, c = linea.split()
        out[int(x)] = int(c)
    return out, round(time.time() - t0, 2)


def decidir(diff, cota):
    """'cumple' si |diff| < cota con certeza; 'viola' si |diff| > cota con certeza; si no 'indeterminado'."""
    d = abs(diff)
    if d < cota:
        return "cumple"
    if d > cota:
        return "viola"
    return "indeterminado"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rust", required=True)
    ap.add_argument("--puntos", required=True)
    ap.add_argument("--tope-criba", type=int, required=True)
    ap.add_argument("--tope-lucy", type=int, required=True)
    ap.add_argument("--json", required=True)
    ap.add_argument("--mutante", default="")
    a = ap.parse_args()
    mu = a.mutante
    ctx.prec = 128
    t_ini = time.time()
    pts = sorted(int(s) for s in open(a.puntos).read().split())

    # --- π con dos algoritmos
    criba, t_criba = correr_rust(a.rust, "criba", a.puntos, a.tope_criba, mu)
    lucy, t_lucy = correr_rust(a.rust, "lucy", a.puntos, a.tope_lucy, mu)
    pts = [x for x in pts if x in lucy]

    # H1
    solape = sorted(set(criba) & set(lucy))
    disc = [(x, criba[x], lucy[x]) for x in solape if criba[x] != lucy[x]]
    H1 = {"puntos_solapados": len(solape), "solo_lucy": len(lucy) - len(solape),
          "discrepancias": disc, "veredicto": "PASS" if not disc else "FAIL"}

    # H2
    h2 = []
    for k in range(1, 13):
        x = 10**k
        if x in lucy:
            h2.append({"k": k, "lucy": lucy[x], "criba": criba.get(x), "memoria": MEMORIA[k - 1],
                       "coincide": lucy[x] == MEMORIA[k - 1] and criba.get(x, MEMORIA[k - 1]) == MEMORIA[k - 1]})
    H2 = {"detalle": h2, "veredicto": "PASS" if h2 and all(r["coincide"] for r in h2) else "FAIL",
          "fuente_memoria": "memoria del asistente, sin confirmar (OEIS A006880 no accesible)"}

    # --- li con bolas (y mutante ML2)
    li2 = arb(2).li()

    def li(x):
        v = arb(x).li()
        return v - li2 if mu == "ML2" else v

    const_s = arb(1) / (8 * arb.pi())
    if mu == "MB1":
        const_s = arb(1) / (80 * arb.pi())

    def cota_schoenfeld(x):
        xs = arb(x)
        return xs.sqrt() * xs.log() * const_s

    def cota_plan(x):
        xs = arb(x)
        return xs.sqrt() * xs.log()

    # C3: li de FLINT contra mpmath (sin mutar)
    mpmath.mp.dps = 60
    c3_mal = []
    for x in pts:
        f = li(x)
        m = mpmath.li(x)
        dif = abs(arb(mpmath.nstr(m, 55)) - f)
        lim = arb("1e-30") * f + arb(f.rad())
        if not (dif <= lim):
            c3_mal.append(x)
    C3 = {"puntos_malos": c3_mal, "responde": not c3_mal}

    # C4: numpy (tercera implementación) hasta 10^8
    t0 = time.time()
    s = np.ones(NUMPY_TOPE + 1, dtype=bool)
    s[:2] = False
    s[4::2] = False
    for i in range(3, int(NUMPY_TOPE**0.5) + 1, 2):
        if s[i]:
            s[i * i::2 * i] = False
    c4_mal = []
    for x in pts:
        if x <= NUMPY_TOPE:
            n_np = int(np.count_nonzero(s[:x + 1]))
            if n_np != lucy[x] or (x in criba and n_np != criba[x]):
                c4_mal.append((x, n_np, lucy[x], criba.get(x)))
    C4 = {"puntos_comparados": sum(1 for x in pts if x <= NUMPY_TOPE), "discrepancias": c4_mal,
          "responde": not c4_mal, "segundos": round(time.time() - t0, 2)}

    # --- H3 / H6 / C1 sobre P
    filas = []
    viol3, ind3, viol6, ind6, viol_c1 = [], [], [], [], []
    for x in pts:
        p = lucy[x]
        d = arb(p) - li(x)
        r3 = decidir(d, cota_schoenfeld(x)) if x >= 2657 else None
        r6 = decidir(d, cota_plan(x)) if x >= 3 else None
        rc1 = decidir(d, arb(x) ** arb("0.3"))
        if r3 == "viola":
            viol3.append(x)
        if r3 == "indeterminado":
            ind3.append(x)
        if r6 == "viola":
            viol6.append(x)
        if r6 == "indeterminado":
            ind6.append(x)
        if rc1 == "viola":
            viol_c1.append(x)
        filas.append({"x": x, "pi": p, "li": li(x).str(40, radius=False), "li_radio": float(li(x).rad()),
                      "diff": d.str(30, radius=False), "schoenfeld": r3, "plan": r6, "envolvente_x0.3": rc1,
                      "razon_diff_sobre_cota": float((abs(d) / cota_schoenfeld(x)).mid())})
    H3 = {"puntos": sum(1 for x in pts if x >= 2657), "violaciones": viol3, "indeterminados": ind3,
          "veredicto": "PASS" if not viol3 and not ind3 else "FAIL"}

    # --- H4 / H5 / H6 denso con numpy hasta 10^6
    t0 = time.time()
    pi_np = np.cumsum(s[:DENSO + 1]).astype(np.int64)
    viol4, ind4, viol6d, ind6d = [], [], [], []
    bajo2657 = []
    for x in range(2, DENSO + 1):
        d = arb(int(pi_np[x])) - li(x)
        r3 = decidir(d, cota_schoenfeld(x))
        if x >= 2657:
            if r3 == "viola":
                viol4.append(x)
            elif r3 == "indeterminado":
                ind4.append(x)
        elif r3 != "cumple":
            bajo2657.append((x, r3))
        if x >= 3:
            r6 = decidir(d, cota_plan(x))
            if r6 == "viola":
                viol6d.append(x)
            elif r6 == "indeterminado":
                ind6d.append(x)
    H4 = {"enteros": DENSO - 2657 + 1, "violaciones": viol4[:50], "n_violaciones": len(viol4),
          "indeterminados": ind4[:50], "n_indeterminados": len(ind4),
          "veredicto": "PASS" if not viol4 and not ind4 else "FAIL", "segundos": round(time.time() - t0, 2)}
    mayor_bajo = max((x for x, r in bajo2657 if r == "viola"), default=None)
    H5 = {"mayor_x_menor_que_2657_que_viola": mayor_bajo, "cuantos_no_cumplen_bajo_2657": len(bajo2657),
          "primeros_y_ultimos": bajo2657[:5] + bajo2657[-5:],
          "veredicto": "PASS" if mayor_bajo == 2656 else "FAIL"}
    H6 = {"violaciones_P": viol6, "indeterminados_P": ind6, "n_violaciones_denso": len(viol6d),
          "n_indeterminados_denso": len(ind6d), "violaciones_denso_primeras": viol6d[:20],
          "veredicto": "PASS" if not viol6 and not ind6 and not viol6d and not ind6d else "FAIL"}

    # --- controles C1, C2
    C1 = {"violaciones_con_x0.3": len(viol_c1), "primera": viol_c1[0] if viol_c1 else None,
          "responde": len(viol_c1) >= 1}
    cs = arb(1000)
    sint = {
        "1.0001": decidir(cs * arb("1.0001"), cs),
        "0.9999": decidir(cs * arb("0.9999"), cs),
        "bola_que_contiene_la_cota": decidir(arb(1000, 1), cs),
    }
    C2 = {"sinteticos": sint, "responde": sint["1.0001"] == "viola" and sint["0.9999"] == "cumple"
          and sint["bola_que_contiene_la_cota"] == "indeterminado"}

    controles = {"C1": C1["responde"], "C2": C2["responde"], "C3": C3["responde"], "C4": C4["responde"]}
    hip = {"H1": H1["veredicto"], "H2": H2["veredicto"], "H3": H3["veredicto"], "H4": H4["veredicto"],
           "H5": H5["veredicto"], "H6": H6["veredicto"]}
    fallan = [k for k, v in hip.items() if v != "PASS"] + [k for k, v in controles.items() if not v]
    sal = {
        "id": "TC006", "mutante": mu or None, "tope_criba": a.tope_criba, "tope_lucy": a.tope_lucy,
        "versiones": {"python": sys.version.split()[0], "python-flint": flint.__version__, "mpmath": mpmath.__version__,
                      "numpy": np.__version__},
        "segundos": {"criba": t_criba, "lucy": t_lucy, "total": round(time.time() - t_ini, 2)},
        "H1": H1, "H2": H2, "H3": H3, "H4": H4, "H5": H5, "H6": H6,
        "C1": C1, "C2": C2, "C3": C3, "C4": C4,
        "guardianes_que_fallan": fallan, "filas": filas,
        "sha256_puntos": hashlib.sha256(open(a.puntos, "rb").read()).hexdigest(),
    }
    json.dump(sal, open(a.json, "w"), ensure_ascii=False, indent=1)
    print(json.dumps({"mutante": mu or None, "hipotesis": hip, "controles": controles,
                      "guardianes_que_fallan": fallan}, ensure_ascii=False))
    if mu:
        return 3 if fallan else 0
    return 0 if all(controles.values()) else 2


if __name__ == "__main__":
    sys.exit(main())
