"""Prueba R0: comprueba las cifras del plan externo v1.0.

Registro previo: prereg/R0-revision-plan-externo.md (commit 1873f7f, antes de escribir este script).
Uso:  python -I experiments/R0/verificar_afirmaciones.py --tabla evidence/A/zeros1.gz \
          --salida-plan plan-externo/v1.0/generar_plan.salida.txt \
          --plan plan-externo/v1.0/riemann_hypothesis_test_suite.md --json evidence/R0/R0.json

Código de salida: 0 si los cuatro controles responden como se registró (la prueba es válida),
2 si alguno no responde (la parte que controla queda inválida). Los veredictos de H1–H4 van al JSON:
que una hipótesis falle no cambia el código de salida.
"""
import argparse
import gzip
import hashlib
import json
import platform
import re
import sys
import time
from pathlib import Path

import flint
from flint import acb, arb, ctx

PREC = 128
PLAN_GAP = 0.00018          # TC-004: "spacing Δt ≈ 0.00018"
PLAN_T6709 = "7005.0628"    # TC-004: "t ≈ 7005.0628"
PLAN_T_MAX = "600269.677"   # TC-003: "0 < t ≤ 600,269.677"
MATHWORLD_ROBIN = {2, 3, 4, 5, 6, 8, 9, 10, 12, 16, 18, 20, 24, 30, 36, 48, 60, 72, 84,
                   120, 180, 240, 360, 720, 840, 2520, 5040}


def sha256(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def cotas(x):
    """Cotas inferior y superior de una bola, como float (solo se usan para signos y rangos)."""
    return float(x.lower()), float(x.upper())


def texto(x, cifras=25):
    return x.str(cifras, radius=True)


# ---------- H1 / C1: par de Lehmer ----------

def veredicto_separacion(g_lo, g_hi, plan=PLAN_GAP):
    """El dato del plan es correcto si la separación medida cae entera en [plan/2, 2·plan]."""
    lo, hi = plan / 2, plan * 2
    if g_lo >= lo and g_hi <= hi:
        return "plan correcto"
    if g_hi < lo or g_lo > hi:
        return "defecto del plan"
    return "indeterminado"


def linea_tabla(ruta, indices):
    quiero = set(indices)
    fuera = {}
    with gzip.open(ruta, "rt", encoding="ascii") as f:
        for n, linea in enumerate(f, start=1):
            if n in quiero:
                fuera[n] = linea.strip()
            if n >= max(quiero):
                break
    return fuera


def h1(tabla):
    t0 = time.time()
    z1, z2 = acb.zeta_zeros(6709, 2)
    g = z2.imag - z1.imag
    g_lo, g_hi = cotas(g)
    dist = abs(z1.imag - arb(PLAN_T6709))
    tab = linea_tabla(tabla, [6709, 6710])
    c4 = {}
    for n, z in ((6709, z1), (6710, z2)):
        d = abs(arb(tab[n]) - z.imag)
        limite = 3e-9 + float(z.imag.rad())
        c4[n] = {"odlyzko": tab[n], "flint": texto(z.imag), "diferencia_max": float(d.upper()),
                 "limite": limite, "dentro": float(d.upper()) <= limite}
    return {
        "gamma_6709": texto(z1.imag), "gamma_6710": texto(z2.imag),
        "separacion": texto(g), "separacion_cotas": [g_lo, g_hi],
        "prediccion_separacion_0.03_a_0.05": 0.03 <= g_lo and g_hi <= 0.05,
        "distancia_a_7005.0628_max": float(dist.upper()),
        "prediccion_altura_a_menos_de_0.0005": float(dist.upper()) <= 0.0005,
        "veredicto_dato_del_plan": veredicto_separacion(g_lo, g_hi),
        "factor_plan_vs_medido": g_lo / PLAN_GAP,
        "C4_odlyzko": c4,
        "segundos": round(time.time() - t0, 2),
    }


def c1():
    a = veredicto_separacion(PLAN_GAP, PLAN_GAP)
    b = veredicto_separacion(0.0379, 0.0379)
    return {"sintetico_0.00018": a, "sintetico_0.0379": b,
            "responde": a == "plan correcto" and b == "defecto del plan"}


# ---------- H2: cero número un millón ----------

def h2():
    t0 = time.time()
    z = acb.zeta_zeros(10**6, 1)[0]
    g_lo, g_hi = cotas(z.imag)
    n = arb.zeta_nzeros(arb(PLAN_T_MAX))
    n_exacto = n.is_exact()
    n_valor = int(float(n.mid())) if n_exacto else None
    resta = z.imag - arb(PLAN_T_MAX)
    return {
        "gamma_1000000": texto(z.imag),
        "prediccion_rango_600269.676_a_600269.678": 600269.676 <= g_lo and g_hi <= 600269.678,
        "N_en_600269.677": texto(n, 10), "N_exacto": n_exacto, "N_valor": n_valor,
        "prediccion_N_999999": n_valor == 999999,
        "gamma_menos_limite_del_plan": texto(resta, 10),
        "cero_un_millon_dentro_del_intervalo_del_plan": float(resta.upper()) <= 0,
        "segundos": round(time.time() - t0, 2),
    }


# ---------- H3 / C3: desigualdad de Robin ----------

def tabla_sigma(limite):
    s = [0] * (limite + 1)
    for d in range(1, limite + 1):
        for m in range(d, limite + 1, d):
            s[m] += d
    return s


def sigma(n):
    total, p, resto = 1, 2, n
    while p * p <= resto:
        if resto % p == 0:
            pot, suma = 1, 1
            while resto % p == 0:
                resto //= p
                pot *= p
                suma += pot
            total *= suma
        p += 1
    if resto > 1:
        total *= resto + 1
    return total


def robin(n, sig, constante):
    """'cumple', 'falla' o 'indeterminado' para σ(n) < c·n·ln ln n, con bolas."""
    lado = constante * n * arb(n).log().log()
    dif = arb(sig) - lado
    lo, hi = cotas(dif)
    if hi < 0:
        return "cumple", dif
    if lo > 0:
        return "falla", dif
    return "indeterminado", dif


def h3():
    t0 = time.time()
    eg = arb.const_euler().exp()
    s = tabla_sigma(100000)
    puntos = {}
    for n in (5039, 5040, 5041, 10**8):
        sg = s[n] if n <= 100000 else sigma(n)
        v, dif = robin(n, sg, eg)
        puntos[str(n)] = {"sigma": sg, "veredicto": v, "sigma_menos_lado_derecho": texto(dif, 12)}
    margen_5040 = float(robin(5040, s[5040], eg)[1].lower())
    fallos = set()
    indet = []
    for n in range(2, 5041):
        v, _ = robin(n, s[n], eg)
        if v == "falla":
            fallos.add(n)
        elif v == "indeterminado":
            indet.append(n)
    # Observación no registrada: el mismo comparador entre 5041 y 100 000 con la constante real.
    obs = [n for n in range(5041, 100001) if robin(n, s[n], eg)[0] != "cumple"]
    # C3: mutantes de la constante.
    mut_170 = [n for n in range(5041, 100001) if robin(n, s[n], arb("1.70"))[0] == "falla"]
    mut_200 = robin(5040, s[5040], arb(2))[0]
    return {
        "e_gamma": texto(eg, 30), "puntos": puntos,
        "prediccion_5040_falla_por_mas_de_50": puntos["5040"]["veredicto"] == "falla" and margen_5040 > 50,
        "margen_5040_cota_inferior": margen_5040,
        "prediccion_5039_5041_1e8_cumplen": all(puntos[k]["veredicto"] == "cumple" for k in ("5039", "5041", str(10**8))),
        "fallos_2_a_5040": sorted(fallos), "cantidad_fallos": len(fallos), "indeterminados": indet,
        "igual_a_mathworld": fallos == MATHWORLD_ROBIN,
        "solo_en_mathworld": sorted(MATHWORLD_ROBIN - fallos), "solo_medidos": sorted(fallos - MATHWORLD_ROBIN),
        "observacion_no_registrada_5041_a_100000_no_cumple": obs,
        "C3": {"constante_1.70_fallos_5041_a_100000": len(mut_170), "primeros": mut_170[:10],
               "constante_2.0_en_5040": mut_200,
               "responde": len(mut_170) >= 1 and mut_200 == "cumple"},
        "segundos": round(time.time() - t0, 2),
    }


# ---------- H4 / C2: parte real de las bolas ----------

def real_exacta(z):
    return z.real.is_exact() and (z.real - arb(1) / 2).is_zero()


def h4():
    t0 = time.time()
    zs = acb.zeta_zeros(1, 1000)
    exactas = sum(1 for z in zs if real_exacta(z))
    radio_im_max = max(float(z.imag.rad()) for z in zs)
    return {"ceros": len(zs), "parte_real_exacta_1_2": exactas,
            "prediccion_todas_exactas": exactas == len(zs),
            "radio_maximo_parte_imaginaria": radio_im_max,
            "primero": zs[0].str(20), "ultimo": zs[-1].str(20),
            "segundos": round(time.time() - t0, 2)}


def c2():
    no_exacta = acb(arb(0.5, 2.0**-128), arb("14.134725"))
    exacta = acb(arb(1) / 2, arb("14.134725"))
    a, b = real_exacta(no_exacta), real_exacta(exacta)
    return {"sintetica_0.5_mas_menos_2^-128": "exacta" if a else "no exacta",
            "sintetica_0.5_exacta": "exacta" if b else "no exacta",
            "responde": (not a) and b}


# ---------- Observación: el número que imprime el script del plan ----------

def obs_script(salida, plan):
    txt = Path(salida).read_text(encoding="utf-8")
    m = re.search(r"\((\d+) bytes\)", txt)
    impreso = int(m.group(1)) if m else None
    real = Path(plan).stat().st_size
    return {"impreso": impreso, "bytes_reales": real, "coinciden": impreso == real}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tabla", required=True)
    ap.add_argument("--salida-plan", required=True)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--json", required=True)
    a = ap.parse_args()
    ctx.prec = PREC
    r = {
        "prueba": "R0", "prereg": "prereg/R0-revision-plan-externo.md",
        "entorno": {"python": sys.version.split()[0], "plataforma": platform.platform(),
                    "python_flint": flint.__version__, "flint": flint.__FLINT_VERSION__, "precision_bits": PREC},
        "script_sha256": sha256(__file__),
        "entradas": {a.tabla: sha256(a.tabla), a.plan: sha256(a.plan), a.salida_plan: sha256(a.salida_plan)},
    }
    r["H1"] = h1(a.tabla)
    r["C1"] = c1()
    r["H2"] = h2()
    r["H3"] = h3()
    r["H4"] = h4()
    r["C2"] = c2()
    r["observacion_script_del_plan"] = obs_script(a.salida_plan, a.plan)
    c4 = all(v["dentro"] for v in r["H1"]["C4_odlyzko"].values())
    r["controles"] = {"C1": r["C1"]["responde"], "C2": r["C2"]["responde"], "C3": r["H3"]["C3"]["responde"], "C4": c4}
    Path(a.json).parent.mkdir(parents=True, exist_ok=True)
    Path(a.json).write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    resumen = {
        "H1 separacion": r["H1"]["separacion"], "H1 dato del plan": r["H1"]["veredicto_dato_del_plan"],
        "H1 prediccion": r["H1"]["prediccion_separacion_0.03_a_0.05"] and r["H1"]["prediccion_altura_a_menos_de_0.0005"],
        "H2 gamma 10^6": r["H2"]["gamma_1000000"], "H2 N(600269.677)": r["H2"]["N_valor"],
        "H2 prediccion": r["H2"]["prediccion_rango_600269.676_a_600269.678"] and r["H2"]["prediccion_N_999999"],
        "H3 prediccion": r["H3"]["prediccion_5040_falla_por_mas_de_50"] and r["H3"]["prediccion_5039_5041_1e8_cumplen"] and r["H3"]["igual_a_mathworld"],
        "H4 prediccion": r["H4"]["prediccion_todas_exactas"],
        "controles": r["controles"],
    }
    print(json.dumps(resumen, ensure_ascii=False, indent=1))
    return 0 if all(r["controles"].values()) else 2


if __name__ == "__main__":
    sys.exit(main())
