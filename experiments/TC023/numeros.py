"""TC023: los números. FLINT (bolas de 128 bits) contra los valores cerrados que Lean demuestra,
contra la serie truncada, contra la tabla zeros1 de Odlyzko y en las L de Dirichlet.

Registro previo: prereg/TC023-alpoge-es-la-zeta.md.
Uso:  python -I experiments/TC023/numeros.py --tabla evidence/A/zeros1.gz --sha evidence/A/zeros1.gz.sha256 --json <salida.json>

Veredictos: F1–F4 PASS/FAIL; MZ3–MZ5 KILLED (el comparador da DISTINTO) o SURVIVED (da IGUAL).
Sale con 0 si todo salió como se predijo en el registro, y con 1 si algo no.
"""
import argparse
import gzip
import hashlib
import json
import math
import sys
import time
from decimal import Decimal

import flint
from flint import acb, arb, ctx, dirichlet_char, fmpz

PREC = 128
TOL_CEROS = Decimal("1e-9")


def sha256(ruta):
    return hashlib.sha256(open(ruta, "rb").read()).hexdigest()


def texto(x, cifras=30):
    return [x.mid().str(cifras, radius=False), x.rad().str(5, radius=False)]


def ctexto(z, cifras=30):
    return {"re": texto(z.real, cifras), "im": texto(z.imag, cifras)}


# ---------- comparadores (los que se mutan en MZ3–MZ5) ----------

def comparar_bolas(flint_val, cerrado):
    """IGUAL si las bolas se solapan; DISTINTO si no."""
    return "IGUAL" if acb(flint_val).overlaps(acb(cerrado)) else "DISTINTO"


def comparar_ceros(tabla, flint_ceros, tol=TOL_CEROS):
    """IGUAL si |tabla − FLINT| < tol en todos; devuelve también la diferencia máxima."""
    difs = [abs(Decimal(t) - Decimal(f.imag.mid().str(40, radius=False))) for t, f in zip(tabla, flint_ceros)]
    m = max(difs)
    return ("IGUAL" if m < tol else "DISTINTO"), m


# ---------- F1: valores cerrados ----------

def f1(cerrado_z2=None):
    pi = arb.pi()
    cerrados = {
        "2": acb(pi ** 2 / 6) if cerrado_z2 is None else cerrado_z2,
        "4": acb(pi ** 4 / 90),
        "0": acb(-0.5),
        "-1": acb(arb(-1) / 12),
        "-2": acb(0),
    }
    filas = {}
    for s, c in cerrados.items():
        v = acb(int(s)).zeta()
        filas[s] = {"flint": ctexto(v), "cerrado": ctexto(c), "veredicto": comparar_bolas(v, c)}
    return filas


# ---------- F2: serie truncada ----------

def f2(M=10_000):
    puntos = {"2": acb(2), "3": acb(3), "1.5+10i": acb(1.5, 10), "3+4i": acb(3, 4)}
    filas = {}
    for nombre, s in puntos.items():
        suma = acb(0)
        for n in range(1, M + 1):
            suma += acb(n) ** (-s)
        z = s.zeta()
        dif = abs(z - suma)
        sigma = s.real
        cota = arb(M) ** (1 - sigma) / (sigma - 1)
        filas[nombre] = {"zeta": ctexto(z), "suma_M": ctexto(suma), "dif_sup": dif.upper().str(8, radius=False),
                         "cota_cola": cota.str(8, radius=False), "veredicto": "PASS" if bool(dif < cota) else "FAIL"}
    return {"M": M, "puntos": filas}


# ---------- F3: Odlyzko ----------

def leer_tabla(ruta, k):
    out = []
    with gzip.open(ruta, "rt") as f:
        for linea in f:
            if linea.strip():
                out.append(linea.strip())
            if len(out) == k:
                break
    return out


# ---------- F4: L de Dirichlet ----------

def primos(n):
    return sorted({int(p) for p, _ in fmpz(n).factor()}) if n > 1 else []


def f4():
    out = {}
    uno = dirichlet_char(1, 1)
    for nombre, s in {"2": acb(2), "0.5+14i": acb(0.5, 14)}.items():
        l, z = acb.dirichlet_l(s, uno), s.zeta()
        out[f"modulo1_s={nombre}"] = {"L": ctexto(l), "zeta": ctexto(z), "veredicto": comparar_bolas(l, z)}
    z2 = acb(2).zeta()
    for N in (6, 10):
        l = acb.dirichlet_l(acb(2), dirichlet_char(N, 1))
        esperado = z2
        for p in primos(N):
            esperado *= 1 - acb(p) ** -2
        out[f"trivial_N={N}_s=2"] = {"L": ctexto(l), "zeta_por_euler": ctexto(esperado), "veredicto": comparar_bolas(l, esperado)}
    l4 = acb.dirichlet_l(acb(1), dirichlet_char(4, 3))
    out["chi4_s=1"] = {"L": ctexto(l4), "pi_cuartos": ctexto(acb(arb.pi() / 4)), "veredicto": comparar_bolas(l4, acb(arb.pi() / 4))}
    contados, con_cero, minimo = 0, [], None
    for q in range(1, 31):
        for l in range(1, q + 1):
            if math.gcd(l, q) != 1 or (q > 1 and l == q):
                continue
            chi = dirichlet_char(q, l)
            if chi.is_principal():
                continue
            v = acb.dirichlet_l(acb(1), chi)
            contados += 1
            if v.contains(0):
                con_cero.append([q, l])
            a = abs(v).lower()
            minimo = a if minimo is None or a < minimo else minimo
    out["L1_no_nula_modulo_hasta_30"] = {"caracteres_no_principales": contados, "con_0_en_la_bola": con_cero,
                                          "min_abs_inferior": minimo.str(8, radius=False),
                                          "veredicto": "IGUAL" if not con_cero else "DISTINTO"}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tabla", required=True)
    ap.add_argument("--sha", required=True)
    ap.add_argument("--json", required=True)
    a = ap.parse_args()
    ctx.prec = PREC
    t0 = time.time()
    sha_esperado = open(a.sha).read().split()[0]
    sha_tabla = sha256(a.tabla)
    if sha_tabla != sha_esperado:
        raise SystemExit(f"zeros1.gz no coincide con su SHA-256 registrado: {sha_tabla} != {sha_esperado}")

    res = {"python": sys.version.split()[0], "python_flint": flint.__version__, "flint": flint.__FLINT_VERSION__,
           "prec_bits": PREC, "script_sha256": sha256(__file__), "tabla": {a.tabla: sha_tabla}}
    res["F1"] = f1()
    res["F1_veredicto"] = "PASS" if all(v["veredicto"] == "IGUAL" for v in res["F1"].values()) else "FAIL"
    res["F2"] = f2()
    res["F2_veredicto"] = "PASS" if all(v["veredicto"] == "PASS" for v in res["F2"]["puntos"].values()) else "FAIL"
    tabla = leer_tabla(a.tabla, 100)
    ceros = acb.zeta_zeros(1, 100)
    reales_medio = all(z.real.rad() == 0 and z.real.mid() == arb("0.5") for z in ceros)
    v3, m3 = comparar_ceros(tabla, ceros)
    res["F3"] = {"k": 100, "primero_tabla": tabla[0], "ultimo_tabla": tabla[-1],
                 "primero_flint": texto(ceros[0].imag), "ultimo_flint": texto(ceros[-1].imag),
                 "flint_parte_real_medio_exacto": reales_medio, "dif_max": str(m3), "tolerancia": str(TOL_CEROS),
                 "veredicto": v3}
    res["F3_veredicto"] = "PASS" if v3 == "IGUAL" and reales_medio else "FAIL"
    res["F4"] = f4()
    res["F4_veredicto"] = "PASS" if all(v["veredicto"] == "IGUAL" for v in res["F4"].values()) else "FAIL"

    # Mutantes del comparador
    mz3 = f1(cerrado_z2=acb(arb.pi() ** 2 / 8))["2"]["veredicto"]
    t4 = list(tabla); t4[49] = str(Decimal(t4[49]) + Decimal("1e-6"))
    t5 = list(tabla); t5[49] = str(Decimal(t5[49]) + Decimal("1e-10"))
    mz4, d4 = comparar_ceros(t4, ceros)
    mz5, d5 = comparar_ceros(t5, ceros)
    res["mutantes"] = {
        "MZ3": {"que": "ζ(2) cerrado cambiado a π²/8", "comparador": mz3, "veredicto": "KILLED" if mz3 == "DISTINTO" else "SURVIVED", "prediccion": "KILLED"},
        "MZ4": {"que": "cero 50 + 1e-6", "valor_mutado": t4[49], "dif_max": str(d4), "comparador": mz4, "veredicto": "KILLED" if mz4 == "DISTINTO" else "SURVIVED", "prediccion": "KILLED"},
        "MZ5": {"que": "cero 50 + 1e-10", "valor_mutado": t5[49], "dif_max": str(d5), "comparador": mz5, "veredicto": "KILLED" if mz5 == "DISTINTO" else "SURVIVED", "prediccion": "SURVIVED"},
    }
    # Agregado sin predicción registrada: el valor basura ζ(1) = (γ − log 4π)/2 de Mathlib (L6) contra el
    # límite lim_{s→1} [ζ(s) − 1/((s−1)·Γℝ(s))] que caracteriza ese valor en la fuente de Mathlib.
    ctx.prec = 640
    s = acb(1) + acb(arb(10) ** -40)
    gR = (acb(arb.pi()) ** (-s / 2)) * (s / 2).gamma()
    lim = s.zeta() - 1 / ((s - 1) * gR)
    basura = (arb.const_euler() - (4 * arb.pi()).log()) / 2
    res["agregado_basura_zeta1"] = {"aviso": "Agregado después del registro, sin predicción. No cambia veredictos.",
                                   "limite_s_1_mas_1e-40": ctexto(lim, 30), "gamma_menos_log4pi_medios": texto(basura, 30),
                                   "dif_sup": abs(lim - acb(basura)).upper().str(5, radius=False)}
    ctx.prec = PREC
    res["segundos"] = round(time.time() - t0, 2)
    pred = {"F1_veredicto": "PASS", "F2_veredicto": "PASS", "F3_veredicto": "PASS", "F4_veredicto": "PASS"}
    ok = all(res[k] == v for k, v in pred.items()) and all(m["veredicto"] == m["prediccion"] for m in res["mutantes"].values())
    res["todo_como_se_predijo"] = ok
    with open(a.json, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1, ensure_ascii=False)
    print(json.dumps({k: res[k] for k in ("F1_veredicto", "F2_veredicto", "F3_veredicto", "F4_veredicto", "todo_como_se_predijo")}, ensure_ascii=False))
    print("F3 dif_max:", res["F3"]["dif_max"], "· F4 L(χ,1) no principales:", res["F4"]["L1_no_nula_modulo_hasta_30"]["caracteres_no_principales"])
    for k, m in res["mutantes"].items():
        print(k, m["que"], "→", m["veredicto"], "(predicho", m["prediccion"] + ")")
    print("agregado ζ(1): |límite − (γ − log 4π)/2| ≤", res["agregado_basura_zeta1"]["dif_sup"])
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
