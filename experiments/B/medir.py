import argparse
import json
import sys


def rangos(xs):
    orden = sorted(range(len(xs)), key=xs.__getitem__)
    r = [0.0] * len(xs)
    i = 0
    while i < len(orden):
        j = i
        while j + 1 < len(orden) and xs[orden[j + 1]] == xs[orden[i]]:
            j += 1
        for k in range(i, j + 1):
            r[orden[k]] = (i + j) / 2
        i = j + 1
    return r


def spearman(xs, ys):
    rx, ry = rangos(xs), rangos(ys)
    n = len(xs)
    mx, my = sum(rx) / n, sum(ry) / n
    cov = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    vx = sum((a - mx) ** 2 for a in rx)
    vy = sum((b - my) ** 2 for b in ry)
    return cov / (vx * vy) ** 0.5


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("flint")
    ap.add_argument("--tabla")
    ap.add_argument("--perfecta", action="store_true", help="tabla sintética: FLINT redondeado a 9 decimales")
    ap.add_argument("--salida", required=True)
    a = ap.parse_args()
    filas = [l.split() for l in open(a.flint)]
    n = [int(f[0]) for f in filas]
    mid = [float(f[1]) for f in filas]
    rad = [float(f[2]) for f in filas]
    tabla = [round(m, 9) for m in mid] if a.perfecta else [float(x) for x in open(a.tabla).read().split()]
    d = [t - m for t, m in zip(tabla, mid)]
    absd = [abs(x) for x in d]
    fuera = sum(1 for x, r in zip(absd, rad) if x > 5e-10 + r)
    res = {
        "tabla": "perfecta" if a.perfecta else a.tabla, "ceros": len(d),
        "media": sum(d) / len(d), "max_abs": max(absd),
        "fraccion_mas_que_redondeo": fuera / len(d), "cuantos_mas_que_redondeo": fuera,
        "spearman_n_absd": spearman(n, absd),
        "media_abs_por_decil": [sum(absd[i * len(d) // 10:(i + 1) * len(d) // 10]) / (len(d) // 10) for i in range(10)],
    }
    res["H1_sin_sesgo"] = -1e-10 <= res["media"] <= 1e-10
    res["H2_mas_que_redondeo"] = 0 < res["fraccion_mas_que_redondeo"] < 0.5
    res["H3_crece_con_altura"] = res["spearman_n_absd"] > 0.1
    with open(a.salida, "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps({k: res[k] for k in ("media", "max_abs", "fraccion_mas_que_redondeo", "spearman_n_absd")}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
