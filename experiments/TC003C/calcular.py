"""TC003C · calcula con FLINT (bolas) los ceros del alcance registrado y los guarda como texto.

Cada fila: n, punto medio de la parte imaginaria (25 cifras significativas), radio, parte real exacta (1/0).
"""
import argparse
import sys
import time
from multiprocessing import Pool

import flint
from flint import acb, arb, ctx

PREC = 64
LOTE = 2000
ALCANCE = [(300001, 399000)] + [(10**5 * k + 1001, 10**5 * (k + 1) - 1000) for k in range(4, 10)]


def trabajo(arg):
    ctx.prec = PREC
    ini, cuantos = arg
    filas = []
    for k, z in enumerate(acb.zeta_zeros(ini, cuantos)):
        g = z.imag
        real_ok = 1 if (z.real == arb(0.5) and z.real.rad() == 0) else 0
        filas.append(f"{ini + k}\t{g.mid().str(25, radius=False)}\t{g.rad().str(5, radius=False)}\t{real_ok}\n")
    return filas


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--salida", required=True)
    ap.add_argument("--procesos", type=int, default=2)
    a = ap.parse_args()
    trabajos = []
    for d, h in ALCANCE:
        for ini in range(d, h + 1, LOTE):
            trabajos.append((ini, min(LOTE, h + 1 - ini)))
    t0 = time.time()
    total = 0
    with Pool(a.procesos) as p, open(a.salida, "w") as f:
        for filas in p.imap(trabajo, trabajos):
            f.writelines(filas)
            total += len(filas)
    print(f"python-flint {flint.__version__}; prec {PREC}; filas {total}; segundos {time.time() - t0:.1f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
