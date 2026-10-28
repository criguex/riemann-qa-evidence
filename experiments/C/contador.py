import argparse
import json
import sys

from flint import acb, arb, ctx


def z_hardy(t, mutante):
    s = acb(arb(0.5), arb(t))
    logpi = (2 * arb.pi()).log() if mutante == "M4" else arb.pi().log()
    theta = acb(arb(0.25), arb(t) / 2).lgamma().imag - arb(t) / 2 * logpi
    z = (acb(0, theta).exp() * s.zeta()).real
    return -z if mutante == "M1" else z


def signo(z):
    if z.contains(0):
        return 0
    return 1 if z > 0 else -1


def intervalos(T):
    g, n = [], -1
    while True:
        x = float(arb.gram_point(n).mid())
        if x >= T:
            break
        g.append(x)
        n += 1
    g.append(float(T))
    return list(zip(g, g[1:]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--T", type=float, default=1000.0)
    ap.add_argument("--k", type=int, default=8)
    ap.add_argument("--prec", type=int, default=64)
    ap.add_argument("--mutante", default="ninguno", choices=["ninguno", "M1", "M2", "M3", "M4", "M5"])
    ap.add_argument("--tabla", required=True)
    ap.add_argument("--salida", required=True)
    a = ap.parse_args()
    ctx.prec = 6 if a.mutante == "M3" else a.prec
    k = 1 if a.mutante == "M5" else a.k
    tabla = [float(x) for x in open(a.tabla).read().split()]
    ceros_tabla = [g for g in tabla if g < a.T]
    ivs = intervalos(a.T)
    if a.mutante == "M2":
        g100 = tabla[99]
        ivs = [iv for iv in ivs if not (iv[0] <= g100 < iv[1])]
    cambios, indeterminados = [], 0
    for x0, x1 in ivs:
        pts = [x0 + (x1 - x0) * i / k for i in range(k + 1)]
        sg = [signo(z_hardy(t, a.mutante)) for t in pts]
        indeterminados += sum(1 for s in sg if s == 0)
        for (ta, sa), (tb, sb) in zip(zip(pts, sg), zip(pts[1:], sg[1:])):
            if sa and sb and sa != sb:
                cambios.append((ta, tb))
    ctx.prec = 64
    riguroso = arb.zeta_nzeros(arb(a.T))
    k1 = riguroso.contains(len(cambios)) and riguroso.rad() < 0.5
    k2 = len(cambios) == len(ceros_tabla)
    k3 = indeterminados == 0
    sin_ubicar = [g for g in ceros_tabla if not any(ta <= g <= tb for ta, tb in cambios)]
    k4 = not sin_ubicar
    res = {
        "mutante": a.mutante, "T": a.T, "k": k, "prec": 6 if a.mutante == "M3" else a.prec,
        "intervalos": len(ivs), "cambios_de_signo": len(cambios), "riguroso": riguroso.str(),
        "ceros_tabla": len(ceros_tabla), "indeterminados": indeterminados, "sin_ubicar": sin_ubicar[:10],
        "K1_conteo_riguroso": k1, "K2_tabla": k2, "K3_precision": k3, "K4_ubicacion": k4,
    }
    res["guardias_que_fallan"] = [g for g in ("K1_conteo_riguroso", "K2_tabla", "K3_precision", "K4_ubicacion") if not res[g]]
    with open(a.salida, "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps({k_: res[k_] for k_ in ("mutante", "cambios_de_signo", "riguroso", "ceros_tabla", "indeterminados", "guardias_que_fallan")}))
    return 0 if not res["guardias_que_fallan"] else 1


if __name__ == "__main__":
    sys.exit(main())
