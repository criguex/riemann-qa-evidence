"""TC010: verificación cruzada, controles, pseudoprimos fuertes y mutantes.
Registro previo: prereg/TC010-miller-rabin-y-cota-de-bach.md
Uso (desde la raíz del repo):
  python -I experiments/TC010/tc010.py cruzada  evidence/TC010
  python -I experiments/TC010/tc010.py mutantes evidence/TC010
"""
import json
import math
import random
import sys
import time
from pathlib import Path

import gmpy2
import numpy as np
import sympy
from flint import fmpz


def criba_impares(limite):
    """Devuelve un arreglo booleano es_primo para n < limite (índice = n)."""
    s = np.ones(limite, dtype=bool)
    s[:2] = False
    s[4::2] = False
    for p in range(3, int(limite ** 0.5) + 1, 2):
        if s[p]:
            s[p * p::2 * p] = False
    return s


def leer_rust(ruta_out):
    d = {"hist": {}}
    for linea in Path(ruta_out).read_text().splitlines():
        if linea.startswith("hist a="):
            a, n = linea[len("hist a="):].split(" n=")
            d["hist"][int(a)] = int(n)
        elif linea.startswith("primos_impares="):
            d["primos_impares"] = int(linea.split("=")[1])
        elif linea.startswith("compuestos_impares="):
            d["compuestos_impares"] = int(linea.split("=")[1])
        elif linea.startswith("max_menor_testigo="):
            m = dict(x.split("=") for x in linea.split())
            d["max_w"] = int(m["max_menor_testigo"])
            d["max_w_n"] = int(m["primer_n"])
        elif linea.startswith("max_cociente_a_sobre_2ln2n="):
            m = dict(x.split("=") for x in linea.split())
            d["max_ratio"] = float(m["max_cociente_a_sobre_2ln2n"])
            d["max_ratio_n"] = int(m["n"])
            d["max_ratio_a"] = int(m["a"])
        elif linea.startswith("violaciones_cota_de_bach="):
            m = dict(x.split("=") for x in linea.split())
            d["viol"] = int(m["violaciones_cota_de_bach"])
            d["primera_viol"] = int(m["primera"])
    return d


def leer_tsv(ruta):
    out = []
    for linea in Path(ruta).read_text().splitlines():
        n, w = linea.split("\t")
        out.append((int(n), int(w)))
    return out


def menor_testigo_py(n):
    a = 2
    while gmpy2.is_strong_prp(n, a):
        a += 1
    return a


def barrido_python(limite):
    es_p = criba_impares(limite)
    hist = {}
    ge3 = []
    primos = 0
    comp = 0
    viol_bach = 0
    # chequeo de la cota con el factor c (c = 2 para H1, 0,05 para el control C2)
    viol_tight = 0
    primera_tight = 0
    for n in range(3, limite, 2):
        if es_p[n]:
            primos += 1
            continue
        comp += 1
        w = menor_testigo_py(n)
        hist[w] = hist.get(w, 0) + 1
        if w >= 3:
            ge3.append((n, w))
        ln2 = math.log(n) ** 2
        if w > 2.0 * ln2:
            viol_bach += 1
        if w > 0.05 * ln2:
            viol_tight += 1
            if primera_tight == 0:
                primera_tight = n
    return {"primos_impares": primos, "compuestos_impares": comp, "hist": hist, "ge3": ge3,
            "viol_bach": viol_bach, "viol_tight_0_05": viol_tight, "primera_tight_0_05": primera_tight}


def comparar(lista_a, lista_b):
    da, db = dict(lista_a), dict(lista_b)
    difs = sorted(set(da) ^ set(db) | {n for n in set(da) & set(db) if da[n] != db[n]})
    return difs


def cruzada(carpeta):
    carpeta = Path(carpeta)
    t0 = time.time()
    res = {}
    # --- H1, H2, H3 sobre el barrido hasta 2^32 (salida de TC010-a)
    ra = leer_rust(carpeta / "TC010-a.out")
    res["a_2e32"] = ra
    res["H1_viol_cero"] = ra["viol"] == 0
    res["H2_max_11_en_3215031751"] = (ra["max_w"], ra["max_w_n"]) == (11, 3215031751)
    res["H2_max_ratio_n9"] = (ra["max_ratio_n"], ra["max_ratio_a"], round(ra["max_ratio"], 6)) == (9, 2, 0.207134)
    res["H3_primos_2e32"] = (ra["primos_impares"], ra["primos_impares"] == 203280220)
    res["a_2e32_hist"] = ra["hist"]
    res["a_2e32_n_ge3"] = len(leer_tsv(carpeta / "sweep_2e32_ge3.tsv"))
    # --- H4: Python independiente contra Rust con límite 10^7
    L = 10 ** 7
    r7 = leer_rust(carpeta / "TC010-a7.out")
    lista_rust = leer_tsv(carpeta / "sweep_1e7_ge3.tsv")
    py = barrido_python(L)
    res["python_1e7"] = {k: v for k, v in py.items() if k != "ge3"}
    res["python_1e7"]["n_ge3"] = len(py["ge3"])
    res["rust_1e7"] = r7
    res["H3_primos_1e7"] = {"rust": r7["primos_impares"], "python": py["primos_impares"],
                           "sympy_primepi_menos_1": int(sympy.primepi(L - 1)) - 1}
    res["H4_difs_lista_ge3"] = comparar(py["ge3"], lista_rust)
    res["H4_hist_igual"] = {str(k): v for k, v in sorted(py["hist"].items())} == {str(k): v for k, v in sorted(r7["hist"].items())}
    res["H4_conteos_iguales"] = (py["primos_impares"] == r7["primos_impares"]) and (py["compuestos_impares"] == r7["compuestos_impares"])
    res["H1_python_viol_bach_1e7"] = py["viol_bach"]
    # --- C1: lista de Rust con un par alterado
    rng = random.Random(20261125)
    i = rng.randrange(len(lista_rust))
    n_alt, w_alt = lista_rust[i]
    alterada = list(lista_rust)
    alterada[i] = (n_alt, w_alt + 1)
    res["C1"] = {"indice": i, "n_alterado": n_alt, "difs": comparar(py["ge3"], alterada)}
    # --- C2: cota 0,05 ln^2 n debe dar violaciones; la primera en n = 9
    res["C2"] = {"viol_con_0_05": py["viol_tight_0_05"], "primera": py["primera_tight_0_05"]}
    # --- C3: oráculo (criba) contra fmpz.is_prime en n impares < 10^5
    es_p = criba_impares(10 ** 5)
    dif = [n for n in range(3, 10 ** 5, 2) if bool(es_p[n]) != bool(fmpz(n).is_prime())]
    res["C3_difs_criba_vs_flint_1e5"] = dif
    res["duracion_s"] = round(time.time() - t0, 1)
    (carpeta / "TC010-b.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
    print(json.dumps({k: res[k] for k in ("H1_viol_cero", "H2_max_11_en_3215031751", "H2_max_ratio_n9", "H3_primos_2e32",
                                           "H3_primos_1e7", "H4_difs_lista_ge3", "H4_hist_igual", "H4_conteos_iguales", "C1", "C2",
                                           "C3_difs_criba_vs_flint_1e5")}, ensure_ascii=False))


# ---------------------------------------------------------------- mutantes

def _fuerte(n, a):
    """True si n es pseudoprimo fuerte a la base a (a no es testigo). Sin gmpy2."""
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    x = pow(a, d, n)
    if x == 1 or x == n - 1:
        return True
    for _ in range(s - 1):
        x = x * x % n
        if x == n - 1:
            return True
    return False


def _base_ok(n, a):
    return a % n != 0


def clasificar_bases(n, bases):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    for a in bases(n):
        if _base_ok(n, a) and not _fuerte(n, a):
            return False
    return True


def clasificar_fermat2(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    return pow(2, n - 1, n) == 1


def clasificar_sin_bucle(n, bases):
    """MF: solo a^d = +-1, sin los cuadrados repetidos."""
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = n - 1
    while d % 2 == 0:
        d //= 2
    for a in bases(n):
        if _base_ok(n, a):
            x = pow(a, d, n)
            if x != 1 and x != n - 1:
                return False
    return True


PRIMOS = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]


def b_ref(n):
    return range(2, min(n - 1, int(2 * math.log(n) ** 2)) + 1)


def b_ln2(n):
    return range(2, min(n - 1, int(math.log(n) ** 2)) + 1)


def b_ln(n):
    return range(2, min(n - 1, int(math.log(n))) + 1)


def b_primos(k):
    return lambda n: PRIMOS[:k]


PSEUDOS = [2047, 3215031751, 3825123056546413051, 318665857834031151167461, 3317044064679887385961981]


def mutantes(carpeta):
    carpeta = Path(carpeta)
    t0 = time.time()
    res = {}
    # --- H5
    h5 = []
    for n in PSEUDOS:
        fac = fmpz(n).factor()
        factores = [(int(p), int(e)) for p, e in (fac[1] if isinstance(fac, tuple) else fac)]
        prod = 1
        for p, e in factores:
            prod *= p ** e
        k = 0
        while _fuerte(n, nth_primo(k)):
            k += 1
        a = 2
        while _fuerte(n, a):
            a += 1
        h5.append({"n": n, "es_primo_flint": bool(fmpz(n).is_prime()), "factores": factores, "producto_ok": prod == n,
                   "k_primeras_bases_primas_fuertes": k, "menor_testigo": a, "cota_2ln2": 2 * math.log(n) ** 2,
                   "cumple_bach": a <= 2 * math.log(n) ** 2})
    res["H5"] = h5
    # --- oráculo y conjunto de prueba
    es_p = criba_impares(10 ** 5)
    conjunto = [(n, bool(es_p[n])) for n in range(3, 10 ** 5, 2)]
    grandes = [(n, False) for n in PSEUDOS if n >= 10 ** 5]
    for n, p in grandes:
        assert not fmpz(n).is_prime()

    def evaluar(clasif):
        errores_chicos = [n for n, p in conjunto if clasif(n) != p]
        errores_grandes = [n for n, p in grandes if clasif(n) != p]
        return {"errores_n_menor_1e5": len(errores_chicos), "primer_error_chico": errores_chicos[0] if errores_chicos else None,
                "errores_pseudoprimos_grandes": errores_grandes}

    muts = {
        "REF": lambda n: clasificar_bases(n, b_ref),
        "MA_solo_base2": lambda n: clasificar_bases(n, lambda m: [2]),
        "MB_12_primeras": lambda n: clasificar_bases(n, b_primos(12)),
        "MC_13_primeras": lambda n: clasificar_bases(n, b_primos(13)),
        "MD_4_primeras": lambda n: clasificar_bases(n, b_primos(4)),
        "ME_fermat_base2": clasificar_fermat2,
        "MF_sin_bucle": lambda n: clasificar_sin_bucle(n, b_ref),
        "MG_ln2": lambda n: clasificar_bases(n, b_ln2),
        "MH_ln": lambda n: clasificar_bases(n, b_ln),
        "MI_14_primeras": lambda n: clasificar_bases(n, b_primos(14)),
    }
    res["mutantes"] = {}
    for nombre, f in muts.items():
        r = evaluar(f)
        r["veredicto"] = "PASS" if (r["errores_n_menor_1e5"] == 0 and not r["errores_pseudoprimos_grandes"]) else "KILLED"
        res["mutantes"][nombre] = r
    res["duracion_s"] = round(time.time() - t0, 1)
    (carpeta / "TC010-c.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
    print(json.dumps({"H5": [(x["n"], x["k_primeras_bases_primas_fuertes"], x["menor_testigo"], x["cumple_bach"]) for x in h5],
                      "mutantes": {k: (v["veredicto"], v["primer_error_chico"], v["errores_pseudoprimos_grandes"]) for k, v in res["mutantes"].items()}},
                     ensure_ascii=False))


def nth_primo(k):
    return int(sympy.prime(k + 1))


if __name__ == "__main__":
    {"cruzada": cruzada, "mutantes": mutantes}[sys.argv[1]](sys.argv[2])
