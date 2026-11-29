"""TC003B: valores de referencia de FLINT. Aquí FLINT es solo ORÁCULO; el motor no lo usa.

Registro previo: prereg/TC003B-motor-riemann-siegel.md.
Uso:  python -I experiments/TC003B/oraculo.py --json evidence/TC003B/oraculo.json

Calcula, en bolas de 128 bits:
- N(t) exacto en t = 100, 200, 1000 y 74 921;
- Z(t) = Re(e^{iθ} ζ(1/2 + it)), θ = Im ln Γ(1/4 + it/2) − (t/2) ln π, en los puntos de H0 y del piloto;
- los ceros del subconjunto S de H3.
Cada número se guarda como texto decimal (punto medio con 30 cifras) más el radio de la bola.
"""
import argparse
import json
import sys
import time

import flint
from flint import acb, arb, ctx

PREC = 128
H0_T = [1000 + 250 * j for j in range(296)]           # 1000 … 74 750
PILOTO_T = list(range(100, 1000, 10))                  # 100 … 990
S = sorted(set(range(650, 750)) | {1000 * k for k in range(1, 101)} | {6709, 6710} | set(range(99901, 100001)))
N_T = ["100", "200", "1000", "74921"]


def texto(x, cifras=30):
    return [x.mid().str(cifras, radius=False), x.rad().str(5, radius=False)]


def z_flint(t):
    t = arb(str(t))
    th = acb(arb("0.25"), t / 2).lgamma().imag - t / 2 * arb.pi().log()
    return (acb(0, th).exp() * acb(arb("0.5"), t).zeta()).real


def n_exacto(t):
    n = arb(t).zeta_nzeros()
    if not n.is_exact():
        raise SystemExit(f"N({t}) no salió exacto: {n}")
    return int(n.unique_fmpz())


def tramos(indices):
    """Agrupa índices consecutivos: [(inicio, largo), ...]."""
    out = []
    for n in indices:
        if out and out[-1][0] + out[-1][1] == n:
            out[-1][1] += 1
        else:
            out.append([n, 1])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", required=True)
    a = ap.parse_args()
    ctx.prec = PREC
    t_ini = time.time()
    res = {
        "python_flint": flint.__version__, "flint": flint.__FLINT_VERSION__, "prec_bits": PREC,
        "N": {t: n_exacto(t) for t in N_T},
        "Z_H0": {str(t): texto(z_flint(t)) for t in H0_T},
        "Z_piloto": {str(t): texto(z_flint(t)) for t in PILOTO_T},
        "ceros_S": {},
    }
    for ini, largo in tramos(S):
        for k, z in enumerate(acb.zeta_zeros(ini, largo)):
            if z.real.rad() != 0 or z.real.mid() != arb("0.5"):
                raise SystemExit(f"cero {ini + k} con parte real distinta de 1/2 exacto")
            res["ceros_S"][str(ini + k)] = texto(z.imag)
    res["segundos"] = round(time.time() - t_ini, 2)
    with open(a.json, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1)
    print(json.dumps({"N": res["N"], "ceros_S": len(res["ceros_S"]), "segundos": res["segundos"]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
