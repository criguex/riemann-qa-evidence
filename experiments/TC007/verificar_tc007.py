"""TC-007: Robin hasta N. Registro previo: prereg/TC007-robin-hasta-1e9.md.

Uso (desde la raíz):
  python -I experiments/TC007/verificar_tc007.py --rust experiments/TC007/robin/target/release/robin \
      --N 1000000000 --json evidence/TC007/tc007.json [--mutante M1..M4] [--modo principal|C1]

modo principal: H1-H4 y el control C2 (N = 1e5 desde n = 2 contra los 27 de MathWorld).
modo C1: N = 1e8 con epsilon = 0.02 contra epsilon = 1e-9 (ruta de bolas ejercitada).
Código de salida: real: 0 si el control responde, 2 si no. Con --mutante: 3 si algún guardián falla, 0 si no.
"""
import argparse
import json
import random
import subprocess
import sys
import time

import flint
import sympy
from flint import arb, ctx

MATHWORLD = {2, 3, 4, 5, 6, 8, 9, 10, 12, 16, 18, 20, 24, 30, 36, 48, 60, 72, 84,
             120, 180, 240, 360, 720, 840, 2520, 5040}
EPS = "1e-9"
SEMILLA = 20261125


def rust(exe, N, desde, eps, consulta, salida, mu):
    cmd = [exe, str(N), str(desde), eps, consulta or "-", salida] + ([mu] if mu else [])
    t0 = time.time()
    subprocess.run(cmd, check=True)
    d = json.load(open(salida))
    tsv = {}
    if consulta:
        for linea in open(salida + ".consulta.tsv"):
            n, s = linea.split()
            tsv[int(n)] = int(s)
    return d, tsv, round(time.time() - t0, 2)


def eg_ball(mu):
    return arb("1.70") if mu == "M1" else arb.const_euler().exp()


def decidir_bola(n, sg, eg):
    """σ(n) − e^γ·n·ln ln n con bolas: 'viola' si es > 0 con certeza, 'cumple' si < 0, si no 'indeterminado'."""
    d = arb(sg) - eg * n * arb(n).log().log()
    if d > 0:
        return "viola"
    if d < 0:
        return "cumple"
    return "indeterminado"


def suma_exacta(N):
    s, k = 0, 1
    while k <= N:
        q = N // k
        k2 = N // q
        s += q * (k + k2) * (k2 - k + 1) // 2
        k = k2 + 1
    return s


def resolver(d, eg):
    """Re-decide con bolas las violaciones de f64 (hasta 2000 guardadas) y todos los dudosos."""
    viol_bolas = [n for n, s in d["violaciones"] if decidir_bola(n, s, eg) != "viola"]
    res = {"viola": [], "cumple": [], "indeterminado": []}
    for n, s in d["dudosos"]:
        res[decidir_bola(n, s, eg)].append(n)
    return viol_bolas, res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rust", required=True)
    ap.add_argument("--N", type=int, required=True)
    ap.add_argument("--json", required=True)
    ap.add_argument("--mutante", default="")
    ap.add_argument("--modo", default="principal")
    a = ap.parse_args()
    mu = a.mutante
    ctx.prec = 256
    eg = eg_ball(mu)
    t0 = time.time()
    base = a.json

    if a.modo == "C1":
        dA, _, tA = rust(a.rust, a.N, 5041, "0.02", None, base + ".eps002.json", mu)
        dB, _, tB = rust(a.rust, a.N, 5041, EPS, None, base + ".eps1e-9.json", mu)
        vb, res = resolver(dA, eg)
        ok = (len(dA["dudosos"]) >= 1 and not res["viola"] and not res["indeterminado"]
              and dA["n_violaciones"] == 0 and dB["n_violaciones"] == 0
              and dA["max_n"] == dB["max_n"] and dA["max_ratio"] == dB["max_ratio"])
        sal = {"id": "TC007-C1", "N": a.N, "dudosos_con_eps_0.02": len(dA["dudosos"]),
               "primeros_dudosos": [n for n, _ in dA["dudosos"][:10]], "redecididos": {k: len(v) for k, v in res.items()},
               "violaciones_eps_0.02": dA["n_violaciones"], "violaciones_eps_1e-9": dB["n_violaciones"],
               "dudosos_eps_1e-9": len(dB["dudosos"]),
               "max_n": [dA["max_n"], dB["max_n"]], "max_ratio": [dA["max_ratio"], dB["max_ratio"]],
               "C1_responde": ok, "segundos": [tA, tB]}
        json.dump(sal, open(a.json, "w"), indent=1)
        print(json.dumps(sal))
        return 0 if ok else 2

    # --- consulta: n <= 1e5 y muestra con semilla
    N = a.N
    rng = random.Random(SEMILLA)
    lim_bajo = min(10**5, N)
    muestra = rng.sample(range(5041, N + 1), 10000) if N > 15041 else []
    consulta = sorted(set(range(1, lim_bajo + 1)) | set(muestra))
    cpath = base + ".consulta_in.txt"
    open(cpath, "w").write("\n".join(map(str, consulta)) + "\n")
    d, tsv, t_rust = rust(a.rust, N, 5041, EPS, cpath, base + ".rust.json", mu)

    # H1
    vb, res = resolver(d, eg)
    nviol = d["n_violaciones"] + len(res["viola"])
    H1 = {"n_violaciones_f64": d["n_violaciones"], "primeras_violaciones": d["violaciones"][:10],
          "violaciones_no_confirmadas_por_bolas": vb, "dudosos": len(d["dudosos"]),
          "dudosos_redecididos": {k: len(v) for k, v in res.items()},
          "veredicto": "PASS" if nviol == 0 and not res["indeterminado"] else "FAIL"}
    # H2
    n_max = d["max_n"]
    H2 = {"max_n": n_max, "max_ratio_f64": d["max_ratio"],
          "veredicto": "PASS" if n_max == 10080 and 1.7550 <= d["max_ratio"] <= 1.7570 else "FAIL"}
    # H3
    t1 = time.time()
    mal = []
    for n in consulta:
        if int(sympy.divisor_sigma(n)) != tsv.get(n):
            mal.append((n, tsv.get(n), int(sympy.divisor_sigma(n))))
    H3 = {"n_comparados": len(consulta), "de_los_cuales_en_muestra": len(muestra), "discrepancias": mal[:20],
          "n_discrepancias": len(mal), "veredicto": "PASS" if not mal else "FAIL",
          "segundos": round(time.time() - t1, 2)}
    # H4
    exacta = suma_exacta(N)
    H4 = {"suma_rust": d["suma_sigma"], "suma_exacta": str(exacta),
          "veredicto": "PASS" if str(exacta) == d["suma_sigma"] else "FAIL"}
    # C2
    dC, _, _ = rust(a.rust, 10**5, 2, EPS, None, base + ".c2.json", mu)
    vC, resC = resolver(dC, eg)
    fallos = {n for n, _ in dC["violaciones"]} | set(resC["viola"])
    C2 = {"violaciones_encontradas": len(fallos), "faltan_de_mathworld": sorted(MATHWORLD - fallos),
          "de_mas": sorted(fallos - MATHWORLD), "dudosos": len(dC["dudosos"]), "responde": fallos == MATHWORLD}

    hip = {"H1": H1["veredicto"], "H2": H2["veredicto"], "H3": H3["veredicto"], "H4": H4["veredicto"]}
    fallan = [k for k, v in hip.items() if v != "PASS"] + ([] if C2["responde"] else ["C2"])
    sal = {"id": "TC007", "mutante": mu or None, "N": N, "epsilon": float(EPS),
           "versiones": {"python": sys.version.split()[0], "python-flint": flint.__version__, "sympy": sympy.__version__},
           "e_gamma_bola": eg.str(30), "segundos": {"rust": t_rust, "total": round(time.time() - t0, 2)},
           "H1": H1, "H2": H2, "H3": H3, "H4": H4, "C2": C2, "guardianes_que_fallan": fallan}
    json.dump(sal, open(a.json, "w"), ensure_ascii=False, indent=1)
    print(json.dumps({"mutante": mu or None, "hipotesis": hip, "C2": C2["responde"], "guardianes_que_fallan": fallan}))
    if mu:
        return 3 if fallan else 0
    return 0 if C2["responde"] else 2


if __name__ == "__main__":
    sys.exit(main())
