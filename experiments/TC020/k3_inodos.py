"""TC020-b: K3 sin depender del log de Lake. Registro previo: prereg/TC020-b-war-vigilante-y-herramientas.md

La copia se arma con `cp -al`: cada `.olean` de la copia es el mismo inodo que el del original. Lake, al recompilar
un módulo, **reemplaza** su `.olean` (archivo nuevo, medido en la Mac mini; ver el registro de TC020). Así, los módulos
recompilados en la copia son exactamente los que tienen un `.olean` con otro inodo (o que no existe en el original).
Compara ese conjunto con R (el cierre inverso de sembrar.py) y escribe un JSON.
Uso:  python3 -I experiments/TC020/k3_inodos.py --original <árbol> --copia <árbol> --r <T.R.txt> --json SALIDA.json
Código: 0 si los recompilados están todos en R; 1 si alguno no.
"""
import argparse
import json
import os
import sys
from pathlib import Path

LIB = Path(".lake/build/lib/lean")


def oleans(raiz):
    base = raiz / LIB
    out = {}
    for d, _, fs in os.walk(base):
        for f in fs:
            if f.endswith(".olean"):
                p = Path(d) / f
                out[".".join(p.relative_to(base).with_suffix("").parts)] = os.stat(p).st_ino
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--original", required=True)
    ap.add_argument("--copia", required=True)
    ap.add_argument("--r", required=True)
    ap.add_argument("--json", required=True)
    a = ap.parse_args()
    R = set(open(a.r, encoding="utf-8").read().split())
    o, c = oleans(Path(a.original)), oleans(Path(a.copia))
    rehechos = sorted(m for m, i in c.items() if o.get(m) != i)
    fuera = [m for m in rehechos if m not in R]
    r = {"oleans_original": len(o), "oleans_copia": len(c), "rehechos": len(rehechos), "R": len(R),
         "rehechos_fuera_de_R": fuera, "de_R_no_rehechos": sorted(R - set(rehechos)), "rehechos_lista": rehechos,
         "solo_en_original": sorted(set(o) - set(c))[:50]}
    r["k3_solo_R"] = not fuera
    Path(a.json).write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in r.items() if k != "rehechos_lista"}, ensure_ascii=False))
    return 0 if r["k3_solo_R"] else 1


if __name__ == "__main__":
    sys.exit(main())
