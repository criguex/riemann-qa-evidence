"""TC005 · generador de certificados de los primeros K ceros de zeta (bolas de FLINT, intervalos hacia afuera)."""
import argparse
import hashlib
import json
import sys
from decimal import ROUND_CEILING, ROUND_FLOOR, ROUND_HALF_EVEN, Decimal, getcontext

import flint
from flint import acb, ctx

getcontext().prec = 80
DECIMALES = 12
PREC = 128
Q = Decimal(1).scaleb(-DECIMALES)


def a_decimal(x):
    return Decimal(x.str(60, radius=False))


def canonico(c):
    sin_hash = {k: v for k, v in c.items() if k != "sha256"}
    return json.dumps(sin_hash, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--K", type=int, default=1000)
    ap.add_argument("--salida", required=True)
    a = ap.parse_args()
    ctx.prec = PREC
    zs = acb.zeta_zeros(1, a.K + 1)
    entradas = []
    for n in range(1, a.K + 1):
        g = zs[n - 1].imag
        t_inf = a_decimal(g.lower()).quantize(Q, rounding=ROUND_FLOOR)
        t_sup = a_decimal(g.upper()).quantize(Q, rounding=ROUND_CEILING)
        if zs[n - 1].real != flint.arb(0.5) or zs[n - 1].real.rad() != 0:
            raise SystemExit(f"la parte real del cero {n} no es 1/2 exacta")
        entradas.append({"n": n, "sigma": "1/2", "t_inf": f"{t_inf:f}", "t_sup": f"{t_sup:f}"})
    medio = (a_decimal(zs[a.K - 1].imag.mid()) + a_decimal(zs[a.K].imag.mid())) / 2
    T = medio.quantize(Decimal("1e-6"), rounding=ROUND_HALF_EVEN)
    cert = {
        "formato": "riemann-qa/cert-ceros/1",
        "python_flint": flint.__version__, "flint": flint.__FLINT_VERSION__,
        "K": a.K, "T": f"{T:f}", "decimales": DECIMALES, "entradas": entradas,
    }
    cert["sha256"] = hashlib.sha256(canonico(cert).encode("ascii")).hexdigest()
    with open(a.salida, "w", encoding="ascii") as f:
        json.dump(cert, f, indent=0, sort_keys=True)
        f.write("\n")
    anchos = [Decimal(e["t_sup"]) - Decimal(e["t_inf"]) for e in entradas]
    print(json.dumps({"K": a.K, "T": cert["T"], "sha256": cert["sha256"], "ancho_max": str(max(anchos)), "ancho_min": str(min(anchos))}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
