"""TC005 · validador de certificados de ceros. No importa nada del generador."""
import argparse
import hashlib
import json
import re
import sys
from decimal import Decimal

from flint import acb, arb, ctx

PREC = 192
DEC = re.compile(r"^[0-9]+\.[0-9]{12}$")
DEC6 = re.compile(r"^[0-9]+\.[0-9]{6}$")


def canonico(c):
    sin_hash = {k: v for k, v in c.items() if k != "sha256"}
    return json.dumps(sin_hash, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def z_hardy(t):
    th = acb(arb(0.25), t / 2).lgamma().imag - t / 2 * arb.pi().log()
    return (acb(0, th).exp() * acb(arb(0.5), t).zeta()).real


def signo(z):
    if z.lower() > 0:
        return 1
    if z.upper() < 0:
        return -1
    return 0


def n_exacto(t_str):
    c = arb(t_str).zeta_nzeros()
    return int(float(c.mid())) if c.rad() == 0 else None


def valida(c, K):
    ctx.prec = PREC
    fallos = {k: [] for k in ("V1", "V2", "V3", "V4", "V5", "V6")}
    # V1
    if hashlib.sha256(canonico(c).encode("ascii")).hexdigest() != c.get("sha256"):
        fallos["V1"].append("sha256 distinto")
    es = c.get("entradas")
    # V2
    if not isinstance(es, list) or not all(isinstance(e, dict) and set(e) == {"n", "sigma", "t_inf", "t_sup"} for e in es):
        fallos["V2"].append("estructura")
        return fallos
    for i, e in enumerate(es):
        if e["n"] != i + 1:
            fallos["V2"].append(f"posición {i + 1}: n = {e['n']}")
        for k in ("t_inf", "t_sup"):
            if not (isinstance(e[k], str) and DEC.match(e[k])):
                fallos["V2"].append(f"n={e['n']} {k} mal formado: {e[k]!r}")
    if not (isinstance(c.get("T"), str) and DEC6.match(c["T"])) or not isinstance(c.get("K"), int):
        fallos["V2"].append("cabecera T o K mal formada")
    if fallos["V2"] and any("mal formad" in x or "estructura" in x for x in fallos["V2"]):
        return fallos
    # V3
    for e in es:
        if e["sigma"] != "1/2":
            fallos["V3"].append(f"n={e['n']} sigma = {e['sigma']!r}")
    # V4
    for e in es:
        s1 = signo(z_hardy(arb(e["t_inf"])))
        s2 = signo(z_hardy(arb(e["t_sup"])))
        if s1 == 0 or s2 == 0:
            fallos["V4"].append(f"n={e['n']} indeterminado (signos {s1}, {s2})")
        elif s1 == s2:
            fallos["V4"].append(f"n={e['n']} signos iguales ({s1})")
    # V5
    for i, e in enumerate(es):
        if not Decimal(e["t_inf"]) < Decimal(e["t_sup"]):
            fallos["V5"].append(f"n={e['n']} t_inf no menor que t_sup")
        if i + 1 < len(es) and not Decimal(e["t_sup"]) < Decimal(es[i + 1]["t_inf"]):
            fallos["V5"].append(f"posición {i + 1}->{i + 2}: t_sup no menor que el t_inf siguiente")
    # V6
    if len(es) != K:
        fallos["V6"].append(f"{len(es)} entradas, K = {K}")
    if es:
        n_ult = n_exacto(es[-1]["t_sup"])
        if n_ult != K:
            fallos["V6"].append(f"N(t_sup de la última) = {n_ult}, K = {K}")
    if c.get("K") != K:
        fallos["V6"].append(f"K de la cabecera = {c.get('K')}")
    n_T = n_exacto(c["T"])
    if n_T != K:
        fallos["V6"].append(f"N(T) = {n_T}, K = {K}")
    if es and not Decimal(c["T"]) > Decimal(es[-1]["t_sup"]):
        fallos["V6"].append("T no es mayor que el t_sup de la última")
    return fallos


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("certificado")
    ap.add_argument("--K", type=int, required=True)
    ap.add_argument("--salida")
    a = ap.parse_args()
    with open(a.certificado, encoding="ascii") as f:
        c = json.load(f)
    fallos = valida(c, a.K)
    rep = {"certificado_sha256": hashlib.sha256(open(a.certificado, "rb").read()).hexdigest(),
           "chequeos": {k: ("PASA" if not v else f"FALLA ({len(v)})") for k, v in fallos.items()},
           "fallan": [k for k, v in fallos.items() if v],
           "detalle": {k: v[:5] for k, v in fallos.items() if v}}
    if a.salida:
        with open(a.salida, "w") as f:
            json.dump(rep, f, indent=1)
    print(json.dumps(rep))
    return 0 if not rep["fallan"] else 1


if __name__ == "__main__":
    sys.exit(main())
