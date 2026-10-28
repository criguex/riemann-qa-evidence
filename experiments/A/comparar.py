import argparse
import json
import sys
import time

import flint
from flint import acb, arb, ctx


def lee(ruta):
    with open(ruta, encoding="ascii") as f:
        return [float(x) for x in (l.strip() for l in f) if x]


def compara(valores, tol, lote):
    fallos, peor = [], 0.0
    for ini in range(0, len(valores), lote):
        ceros = acb.zeta_zeros(ini + 1, min(lote, len(valores) - ini))
        for k, z in enumerate(ceros):
            n = ini + k + 1
            g = z.imag
            mid, rad = float(g.mid()), float(g.rad())
            d = abs(valores[n - 1] - mid)
            peor = max(peor, d)
            if d > tol + rad:
                fallos.append({"n": n, "tabla": valores[n - 1], "flint": mid, "radio": rad, "dif": d})
    return fallos, peor


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tabla")
    ap.add_argument("--tol", type=float, default=3e-9)
    ap.add_argument("--lote", type=int, default=2000)
    ap.add_argument("--t-conteo", type=float, default=74921.0)
    ap.add_argument("--salida", required=True)
    a = ap.parse_args()
    ctx.prec = 64
    t0 = time.time()
    valores = lee(a.tabla)
    crecientes = all(x < y for x, y in zip(valores, valores[1:]))
    fallos, peor = compara(valores, a.tol, a.lote)
    conteo = arb.zeta_nzeros(arb(a.t_conteo))
    res = {
        "tabla": a.tabla, "lineas": len(valores), "crecientes": crecientes, "tol": a.tol,
        "python_flint": flint.__version__, "prec_bits": ctx.prec,
        "fallos": len(fallos), "primeros_fallos": fallos[:20], "peor_dif": peor,
        "conteo_t": a.t_conteo, "conteo": conteo.str(), "segundos": round(time.time() - t0, 1),
    }
    with open(a.salida, "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps({k: res[k] for k in ("lineas", "crecientes", "fallos", "peor_dif", "conteo", "segundos")}))
    return 0 if (not fallos and crecientes) else 1


if __name__ == "__main__":
    sys.exit(main())
