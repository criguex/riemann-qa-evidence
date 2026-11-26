"""TC024 · H4: números de prueba para el candado de la página y su verdad según FLINT (independiente del JavaScript).

Uso:  python3 oraculo_h4.py <salida.json>
Genera con semilla fija dos primos de 1024 bits, un semiprimo de 256 bits y uno de 2048 bits, y anota
para cada número de la lista si es primo (fmpz.is_prime de FLINT: prueba) y su factorización cuando es chica.
"""
import json
import sys

import flint

from tc024 import Flujo, primo_de, semiprimo

f = Flujo("TC024/h4/grandes/v1")
P1 = primo_de(f, 1024)[0]
P2 = primo_de(f, 1024)[0]
_, _, N256 = semiprimo(256, "TC024/h4/n256/v1")
_, _, N2048 = semiprimo(2048, "TC024/h4/n2048/v1")

NUMEROS = {
    # De TC010 (evidence/TC010/TC010-c.json): pseudoprimos fuertes para las primeras bases primas.
    "psi4_3215031751": 3215031751,
    "psi11_3825123056546413051": 3825123056546413051,
    "psi12_318665857834031151167461": 318665857834031151167461,
    "psi13_3317044064679887385961981": 3317044064679887385961981,
    "carmichael_561": 561,
    "primo_101": 101,
    "M127": 2**127 - 1,
    "M521": 2**521 - 1,
    "P1_1024": P1,
    "P2_1024": P2,
    "N256": N256,
    "N2048": N2048,
}

out = {}
for nombre, n in NUMEROS.items():
    x = flint.fmpz(n)
    d = {"n": str(n), "bits": n.bit_length(), "primo_flint": bool(x.is_prime())}
    if n.bit_length() <= 100:
        d["factores_flint"] = [[str(p), int(e)] for p, e in x.factor()]
    out[nombre] = d
    print(nombre, d["bits"], "primo" if d["primo_flint"] else "compuesto", flush=True)
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
