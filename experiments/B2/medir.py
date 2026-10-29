import argparse
import json
import sys
from decimal import ROUND_HALF_EVEN, Decimal, getcontext

sys.path.insert(0, "experiments/B")
from medir import spearman

getcontext().prec = 40
NUEVE = Decimal("1e-9")
UMBRAL = Decimal("5e-10")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("flint")
    ap.add_argument("--tabla")
    ap.add_argument("--perfecta", action="store_true")
    ap.add_argument("--salida", required=True)
    a = ap.parse_args()
    filas = [l.split() for l in open(a.flint)]
    n = [int(f[0]) for f in filas]
    mid = [Decimal(f[1]) for f in filas]
    rad = [Decimal(f[2]) for f in filas]
    tabla = [m.quantize(NUEVE, rounding=ROUND_HALF_EVEN) for m in mid] if a.perfecta else [Decimal(x) for x in open(a.tabla).read().split()]
    d = [t - m for t, m in zip(tabla, mid)]
    absd = [abs(x) for x in d]
    fuera = sum(1 for x, r in zip(absd, rad) if x > UMBRAL + r)
    media = sum(d) / len(d)
    res = {
        "tabla": "perfecta" if a.perfecta else a.tabla, "ceros": len(d),
        "media": str(media), "max_abs": str(max(absd)), "max_radio": str(max(rad)),
        "cuantos_mas_que_redondeo": fuera, "fraccion_mas_que_redondeo": fuera / len(d),
        "spearman_n_absd": spearman(n, absd),
        "media_abs_por_decil": [str(sum(absd[i * len(d) // 10:(i + 1) * len(d) // 10]) / (len(d) // 10)) for i in range(10)],
    }
    res["H1_sin_sesgo"] = Decimal("-1e-10") <= media <= Decimal("1e-10")
    res["H2_mas_que_redondeo"] = 0 < res["fraccion_mas_que_redondeo"] < 0.5
    res["H3_crece_con_altura"] = res["spearman_n_absd"] > 0.1
    with open(a.salida, "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps({k: res[k] for k in ("media", "max_abs", "cuantos_mas_que_redondeo", "spearman_n_absd")}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
