"""TC001 · H6: cierre numérico de la negativa (b) con FLINT (fuera de Lean).

Registro previo: prereg/TC001-enunciado-lean.md (commit 936cac3, antes de escribir este script).
Uso:  python -I experiments/TC001/certificado_hardyz.py --tabla evidence/A/zeros1.gz \
          --json evidence/TC001/TC001-flint.json

Evalúa con bolas la misma expresión que `hardyZ` de Mathlib. En Lean está demostrado (H5,
`RH.hardyZ_eq_re_zeta_mul_Gammaℝ`) que
    hardyZ t = Re(ζ(s)·Γℝ(s)) / ‖Γℝ(s)‖,   s = 1/2 + i·t,
y en Mathlib Γℝ(s) = π^(−s/2)·Γ(s/2), con x^y = exp(log x · y) para x ≠ 0 (definición de cpow).
La premisa `hardyZ 14 * hardyZ 15 < 0` la decide FLINT, no el núcleo de Lean (frontera de confianza).

Código de salida: 0 si los controles K2–K6 responden como se registró; 2 si alguno no.
El veredicto de H6 va al JSON: que no se certifique no cambia el código de salida.
"""
import argparse
import gzip
import hashlib
import json
import platform
import sys
import time
from decimal import Decimal
from pathlib import Path

import flint
from flint import acb, arb, ctx

PREC = 128
PREC_REPETICION = 256
A, B = 14, 15          # puntos registrados (exactos en binario)
RADIO_MAX = "1e-20"    # predicción registrada sobre los radios


def sha256(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def texto(x, cifras=40):
    return x.str(cifras, radius=True)


def gamma_r(s):
    """Γℝ(s) = exp(log π · (−s/2)) · Γ(s/2), como en Mathlib."""
    return (acb(arb.pi()).log() * (-s / 2)).exp() * (s / 2).gamma()


def z_mathlib(t):
    """hardyZ t = Re(ζ(s)·Γℝ(s)) / |Γℝ(s)|, s = 1/2 + i t (expresión de H5)."""
    s = acb(arb(1) / 2, t)
    g = gamma_r(s)
    return (s.zeta() * g).real / abs(g)


def z_riemann_siegel(t):
    """K4: fórmula independiente, Re(e^{iθ(t)} ζ(1/2 + it)), θ(t) = Im log Γ(1/4 + it/2) − (t/2) log π."""
    s = acb(arb(1) / 2, t)
    theta = acb(arb(1) / 4, t / 2).lgamma().imag - t / 2 * arb.pi().log()
    return (acb(0, theta).exp() * s.zeta()).real


def zeta_modulo(t):
    return abs(acb(arb(1) / 2, t).zeta())


def certificar(ta, tb):
    """'certificado' si la bola de Z(a)·Z(b) está entera bajo 0; 'sin cambio de signo' si está
    entera sobre 0; si contiene el 0, 'INDETERMINADO'. Comparaciones de bolas, sin float."""
    za, zb = z_mathlib(ta), z_mathlib(tb)
    prod = za * zb
    if prod < 0:
        v = "certificado"
    elif prod > 0:
        v = "sin cambio de signo"
    else:
        v = "INDETERMINADO"
    return v, za, zb, prod


def h6():
    t0 = time.time()
    intentos = []
    for prec in (PREC, PREC_REPETICION):
        ctx.prec = prec
        v, za, zb, prod = certificar(arb(A), arb(B))
        intentos.append({
            "precision_bits": prec, "veredicto": v,
            "Z_a": texto(za), "Z_b": texto(zb), "producto": texto(prod),
            "signo_Z_a_negativo": bool(za < 0), "signo_Z_b_positivo": bool(zb > 0),
            "radio_Z_a": texto(za.rad(), 5), "radio_Z_b": texto(zb.rad(), 5),
            "radios_menores_que_1e-20": bool(za.rad() < arb(RADIO_MAX) and zb.rad() < arb(RADIO_MAX)),
            "cota_superior_producto": texto(prod.upper(), 20),
        })
        if v != "INDETERMINADO":
            break
    ctx.prec = PREC
    final = intentos[-1]
    return {
        "a": A, "b": B, "intentos": intentos, "veredicto": final["veredicto"],
        "prediccion_se_cumple": (final["veredicto"] == "certificado" and final["signo_Z_a_negativo"]
                                 and final["signo_Z_b_positivo"] and final["radios_menores_que_1e-20"]
                                 and final["precision_bits"] == PREC),
        "segundos": round(time.time() - t0, 3),
    }


def leer_tabla(ruta, hasta):
    """Ceros de zeros1 menores o iguales que `hasta`, como Decimal (exactos, sin float)."""
    ceros = []
    with gzip.open(ruta, "rt", encoding="ascii") as f:
        for linea in f:
            g = Decimal(linea.strip())
            if g > hasta:
                break
            ceros.append(g)
    return ceros


def controles(tabla):
    ctx.prec = PREC
    g1 = acb.zeta_zeros(1, 1)[0].imag
    # K2: en el primer cero el certificador no puede certificar nada.
    v2, z_g1, _, prod2 = certificar(g1, arb(B))
    k2 = {"gamma_1_flint": texto(g1), "Z_en_gamma_1": texto(z_g1), "producto": texto(prod2),
          "veredicto": v2, "responde": v2 == "INDETERMINADO"}
    # K3: entre 15 y 16 no hay cero: sin cambio de signo.
    v3, z15, z16, prod3 = certificar(arb(15), arb(16))
    k3 = {"Z_15": texto(z15), "Z_16": texto(z16), "producto": texto(prod3), "veredicto": v3,
          "responde": v3 == "sin cambio de signo"}
    # K4 y K5: la transcripción coincide con otra fórmula y con |ζ(1/2 + it)|.
    k4, k5 = {}, {}
    for t in (A, B):
        zm, zr = z_mathlib(arb(t)), z_riemann_siegel(arb(t))
        k4[str(t)] = {"Z_mathlib": texto(zm), "Z_riemann_siegel": texto(zr), "se_solapan": bool(zm.overlaps(zr))}
        am, az = abs(zm), zeta_modulo(arb(t))
        k5[str(t)] = {"abs_Z": texto(am), "abs_zeta": texto(az), "se_solapan": bool(am.overlaps(az))}
    k4["responde"] = all(v["se_solapan"] for v in k4.values())
    k5["responde"] = all(v["se_solapan"] for v in k5.values())
    # K6: ubicación de los ceros cerca de a y b.
    ceros = leer_tabla(tabla, Decimal(16))
    en_14_16 = [str(g) for g in ceros if Decimal(14) <= g <= Decimal(16)]
    en_a_b = [str(g) for g in ceros if Decimal(A) < g < Decimal(B)]
    k6 = {"gamma_1_flint_en_(14,15)": bool(g1 > A and g1 < B),
          "ceros_zeros1_en_[14,16]": en_14_16, "ceros_zeros1_en_(14,15)": en_a_b,
          "responde": bool(g1 > A and g1 < B) and len(en_14_16) == 1 and len(en_a_b) == 1}
    return {"K2": k2, "K3": k3, "K4": k4, "K5": k5, "K6": k6}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tabla", required=True)
    ap.add_argument("--json", required=True)
    a = ap.parse_args()
    ctx.prec = PREC
    r = {
        "prueba": "TC001-H6", "prereg": "prereg/TC001-enunciado-lean.md",
        "entorno": {"python": sys.version.split()[0], "plataforma": platform.platform(),
                    "python_flint": flint.__version__, "flint": flint.__FLINT_VERSION__,
                    "precision_bits": PREC},
        "script_sha256": sha256(__file__), "entradas": {a.tabla: sha256(a.tabla)},
        "expresion": "Re(zeta(s)*GammaR(s))/|GammaR(s)|, s = 1/2 + i t, GammaR(s) = exp(log(pi)*(-s/2))*Gamma(s/2)",
    }
    r["H6"] = h6()
    r["controles"] = controles(a.tabla)
    respuestas = {k: v["responde"] for k, v in r["controles"].items()}
    r["controles_responden"] = respuestas
    Path(a.json).parent.mkdir(parents=True, exist_ok=True)
    Path(a.json).write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({"H6": r["H6"]["veredicto"], "prediccion_se_cumple": r["H6"]["prediccion_se_cumple"],
                      "Z_14": r["H6"]["intentos"][-1]["Z_a"], "Z_15": r["H6"]["intentos"][-1]["Z_b"],
                      "controles": respuestas}, ensure_ascii=False, indent=1))
    return 0 if all(respuestas.values()) else 2


if __name__ == "__main__":
    sys.exit(main())
