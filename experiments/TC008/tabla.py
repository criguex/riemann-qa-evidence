"""TC-008: tabla |π(x) − li(x)| / x^0,49 a partir de TC-006 (solo datos; no refuta ni confirma nada).

Registro previo: prereg/TC008-tabla-x049.md.
Uso (desde la raíz): python -I experiments/TC008/tabla.py --tc006 evidence/TC006/tc006.json \
    --json evidence/TC008/tc008.json --md evidence/TC008/tabla.md [--mutante M1]
Código de salida: 0 si el control C1 responde; 2 si no; 2 si TC-006 no es válido (no se corre).
Con --mutante: 3 si C1 lo detecta (KILLED), 0 si no.
"""
import argparse
import hashlib
import json
import sys

import flint
import mpmath
from flint import arb, ctx

EXPONENTE = "0.49"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tc006", required=True)
    ap.add_argument("--json", required=True)
    ap.add_argument("--md", required=True)
    ap.add_argument("--mutante", default="")
    a = ap.parse_args()
    ctx.prec = 128
    t6 = json.load(open(a.tc006))
    if t6.get("mutante") or t6.get("guardianes_que_fallan"):
        print("TC-006 no es válido: TC-008 no se corre", file=sys.stderr)
        return 2
    e = arb("0.5") if a.mutante == "M1" else arb(EXPONENTE)
    filas = []
    for f in t6["filas"]:
        x, p = f["x"], f["pi"]
        if x < 10:
            continue
        d = arb(p) - arb(x).li()
        den = (e * arb(x).log()).exp()
        q = abs(d) / den
        filas.append({"x": x, "pi": p, "li": arb(x).li().str(25, radius=False), "diff": d.str(15, radius=False),
                      "signo": "-" if d < 0 else "+", "cociente_x049": q.str(4, radius=False),
                      "cociente_x049_completo": q.str(25, radius=False),
                      "sobre_raiz_x": (abs(d) / arb(x).sqrt()).str(4, radius=False)})
    # C1: recálculo con mpmath (50 dígitos) en 10^6 y 10^9
    mpmath.mp.dps = 50
    c1 = []
    for x in (10**6, 10**9):
        fila = next(r for r in filas if r["x"] == x)
        m = abs(mpmath.mpf(fila["pi"]) - mpmath.li(x)) / mpmath.mpf(x) ** mpmath.mpf(EXPONENTE)
        f = mpmath.mpf(fila["cociente_x049_completo"])
        rel = abs(f - m) / m
        c1.append({"x": x, "flint": fila["cociente_x049_completo"], "mpmath": mpmath.nstr(m, 25),
                   "relativo": mpmath.nstr(rel, 5), "coincide": bool(rel < mpmath.mpf("1e-20"))})
    ok = all(r["coincide"] for r in c1)
    salida = {"id": "TC008", "mutante": a.mutante or None, "exponente": EXPONENTE,
              "sha256_tc006": hashlib.sha256(open(a.tc006, "rb").read()).hexdigest(),
              "python-flint": flint.__version__, "mpmath": mpmath.__version__, "C1": c1, "C1_responde": ok, "filas": filas}
    json.dump(salida, open(a.json, "w"), ensure_ascii=False, indent=1)
    with open(a.md, "w") as f:
        f.write("| x | π(x) | π(x) − li(x) | signo | \\|π − li\\| / x^0,49 | \\|π − li\\| / √x |\n|---|---|---|---|---|---|\n")
        for r in filas:
            f.write(f"| {r['x']} | {r['pi']} | {r['diff']} | {r['signo']} | {r['cociente_x049']} | {r['sobre_raiz_x']} |\n")
    print(json.dumps({"mutante": a.mutante or None, "C1": c1, "C1_responde": ok}))
    if a.mutante:
        return 0 if ok else 3
    return 0 if ok else 2


if __name__ == "__main__":
    sys.exit(main())
