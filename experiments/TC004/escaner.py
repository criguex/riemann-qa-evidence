"""TC004 · escáner ingenuo de cambios de signo de Z(t) con bolas de FLINT, y sus guardianes G1..G4.

Sin --mutante ni --config: recorre todas las configuraciones (5 pasos x 20 desfases) de la ventana.
Con --h y --j: una sola configuración (usada por la línea base y los mutantes).
"""
import argparse
import json
import sys
from decimal import Decimal as D

import mpmath
from flint import acb, arb, ctx

PREC = 128
PASOS = ["0.01", "0.05", "0.1", "0.2", "0.5"]
DESFASES = 20
VENTANAS = {"principal": (7003, 7008), "control": (7016, 7021)}


def theta(t, mutante):
    logpi = (2 * arb.pi()).log() if mutante == "M3" else arb.pi().log()
    return acb(arb(0.25), t / 2).lgamma().imag - t / 2 * logpi


def z_hardy(t, mutante):
    th = theta(t, mutante)
    return (acb(0, th).exp() * acb(arb(0.5), t).zeta()).real


def signo(z):
    if z.lower() > 0:
        return 1
    if z.upper() < 0:
        return -1
    return 0


def puntos(a, b, h, j):
    h, o = D(h), D(h) * j / DESFASES
    p, out = D(a) + o, []
    while p <= D(b):
        out.append(p)
        p += h
    return out


def escanea(a, b, h, j, mutante):
    ctx.prec = PREC
    ps = puntos(a, b, h, j)
    if mutante == "M5":
        ps = [p for p in ps if p <= D(b) - D(h)]
    sg_real = [signo(z_hardy(arb(str(p)), mutante)) for p in ps]
    sg = [1 if (s == 0 and mutante == "M2") else s for s in sg_real]
    cambios = []
    for (pa, sa), (pb, sb) in zip(zip(ps, sg), zip(ps[1:], sg[1:])):
        if sa and sb and sa != sb:
            if mutante == "M4" and not (sa == 1 and sb == -1):
                continue
            cambios.append((pa, pb))
    return ps, sg_real, sg, cambios


def conteo_exacto(x):
    ctx.prec = 64
    c = arb(x).zeta_nzeros()
    return int(float(c.mid())) if c.rad() == 0 else None


def ceros_ventana(a, b):
    ctx.prec = PREC
    na, nb = conteo_exacto(a), conteo_exacto(b)
    zs = acb.zeta_zeros(na + 1, nb - na)
    return na, nb, [(na + 1 + k, z.imag) for k, z in enumerate(zs)]


def ubicado(g, cambios):
    return any(arb(str(pa)) < g < arb(str(pb)) for pa, pb in cambios)


def corre_config(a, b, h, j, mutante, ceros):
    ps, sg_real, sg, cambios = escanea(a, b, h, j, mutante)
    n_ref = conteo_exacto(7008.5 if mutante == "M6" else b) - conteo_exacto(a)
    indet = sum(1 for s in sg_real if s == 0)
    perdidos = [n for n, g in ceros if not ubicado(g, cambios)]
    res = {
        "h": h, "j": j, "puntos": len(ps), "cambios": len(cambios), "N_b_menos_N_a": n_ref,
        "diferencia": n_ref - len(cambios), "indeterminados": indet, "ceros_no_ubicados": perdidos,
        "G1": len(cambios) == n_ref, "G3": indet == 0, "G4": not perdidos,
    }
    res["PASA"] = res["G1"] and res["G3"] and res["G4"]
    return res


def g2_theta(a, mutante):
    ctx.prec = PREC
    mpmath.mp.dps = 40
    pts = [str(D(a) + D("0.25") * j) for j in range(21)] + ["14.134725"]
    malos = []
    for s in pts:
        t = arb(s)
        th = theta(t, mutante)
        ref = mpmath.siegeltheta(mpmath.mpf(s))
        dif = abs(mpmath.mpf(th.mid().str(40, radius=False)) - ref)
        cota = mpmath.mpf(th.rad().str(10, radius=False)) + mpmath.mpf("1e-20")
        if dif > cota:
            malos.append({"t": s, "dif": mpmath.nstr(dif, 5)})
    return {"puntos": len(pts), "fuera": len(malos), "G2": not malos, "detalle": malos[:5]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ventana", default="principal", choices=list(VENTANAS))
    ap.add_argument("--h")
    ap.add_argument("--j", type=int)
    ap.add_argument("--mutante", default="ninguno", choices=["ninguno", "M1", "M2", "M3", "M4", "M5", "M6"])
    ap.add_argument("--salida", required=True)
    a_ = ap.parse_args()
    a, b = VENTANAS[a_.ventana]
    mut = None if a_.mutante == "ninguno" else a_.mutante
    ctx.prec = PREC
    na, nb, ceros = ceros_ventana(a, b)
    res = {"ventana": a_.ventana, "a": a, "b": b, "N_a": na, "N_b": nb, "mutante": a_.mutante,
           "ceros": [(n, g.str(20, radius=False)) for n, g in ceros]}
    res["G2"] = g2_theta(a, mut)
    if a_.h is not None:
        res["configs"] = [corre_config(a, b, a_.h, a_.j, mut, ceros)]
        res["veredicto"] = "PASA" if res["configs"][0]["PASA"] and res["G2"]["G2"] else "FALLA"
        res["guardianes_que_fallan"] = [g for g in ("G1", "G3", "G4") if not res["configs"][0][g]] + ([] if res["G2"]["G2"] else ["G2"])
    else:
        res["configs"] = [corre_config(a, b, h, j, mut, ceros) for h in PASOS for j in range(DESFASES)]
        res["resumen_por_paso"] = {h: {"pierden_el_par": [c["j"] for c in res["configs"] if c["h"] == h and not c["G1"]],
                                       "n_pierden": sum(1 for c in res["configs"] if c["h"] == h and not c["G1"])} for h in PASOS}
        res["indeterminados_total"] = sum(c["indeterminados"] for c in res["configs"])
    with open(a_.salida, "w") as f:
        json.dump(res, f, indent=1)
    if a_.h is not None:
        c = res["configs"][0]
        print(json.dumps({"mutante": a_.mutante, "veredicto": res["veredicto"], "cambios": c["cambios"], "esperados": c["N_b_menos_N_a"],
                          "guardianes_que_fallan": res["guardianes_que_fallan"]}))
        return 0 if res["veredicto"] == "PASA" else 1
    print(json.dumps({"ventana": a_.ventana, "resumen_por_paso": res["resumen_por_paso"], "indeterminados": res["indeterminados_total"], "G2": res["G2"]["G2"]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
