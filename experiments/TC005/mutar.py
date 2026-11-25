"""TC005 · mutantes del certificado. El SHA-256 se recalcula salvo en M7."""
import copy
import hashlib
import json
import sys
from decimal import Decimal


def canonico(c):
    sin_hash = {k: v for k, v in c.items() if k != "sha256"}
    return json.dumps(sin_hash, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def renumera(es):
    for i, e in enumerate(es):
        e["n"] = i + 1


def mutar(c, m):
    c = copy.deepcopy(c)
    es = c["entradas"]
    if m == "M1":
        es[0].update({"sigma": "0.500001", "t_inf": "14.134725000000", "t_sup": "14.134725000000"})
    elif m == "M1b":
        es[0]["sigma"] = "0.500001"
    elif m == "M2":
        for k in ("t_inf", "t_sup"):
            es[499][k] = f"{Decimal(es[499][k]) + Decimal('1e-6'):f}"
    elif m == "M3":
        del es[499]
        renumera(es)
    elif m == "M3b":
        del es[-1]
    elif m == "M4":
        es.insert(500, copy.deepcopy(es[499]))
        renumera(es)
    elif m == "M5":
        es[499], es[500] = es[500], es[499]
        renumera(es)
    elif m == "M6":
        es[499]["t_sup"] = es[500]["t_inf"]
    elif m == "M7":
        es[499]["t_sup"] = f"{Decimal(es[499]['t_sup']) + Decimal('1e-12'):f}"
        return c  # sin recalcular el hash
    else:
        raise SystemExit(f"mutante desconocido {m}")
    c["sha256"] = hashlib.sha256(canonico(c).encode("ascii")).hexdigest()
    return c


def main():
    entrada, m, salida = sys.argv[1:4]
    c = json.load(open(entrada, encoding="ascii"))
    with open(salida, "w", encoding="ascii") as f:
        json.dump(mutar(c, m), f, indent=0, sort_keys=True)
        f.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
