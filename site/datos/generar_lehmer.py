"""Escribe site/datos/lehmer.json: la función Z de Hardy alrededor del par de
Lehmer (ceros 6709 y 6710), para el juego «¿la malla ve los ceros?».

Z(t) = Re(e^{iθ(t)} ζ(½ + it)), θ(t) = Im log Γ(¼ + it/2) − (t/2) ln π, la misma
definición de experiments/C/contador.py, con bolas de FLINT de 96 bits.
Z es real y cambia de signo en cada cero de la recta crítica.

Es una ilustración: NO es la prueba TC-004 del plan (ver experiments/TC004). Muestra por
qué una malla gruesa puede saltarse dos ceros muy juntos.

Uso: nice -n 10 /home/user/venv-rh/bin/python -I site/datos/generar_lehmer.py
"""
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comun import DATOS, entorno, escribir_json, generador, leer_ceros_odlyzko  # noqa: E402

from flint import acb, arb, ctx, fmpq  # noqa: E402

DESDE, HASTA, PASO = Fraction("7003.6"), Fraction("7007.2"), Fraction("0.001")


def z_hardy(t):
    tt = arb(fmpq(t.numerator, t.denominator))
    s = acb(arb(0.5), tt)
    theta = acb(arb(0.25), tt / 2).lgamma().imag - tt / 2 * arb.pi().log()
    return (acb(0, theta).exp() * s.zeta()).real


def main():
    ctx.prec = 96
    ceros, fuente = leer_ceros_odlyzko(6711)
    n = int((HASTA - DESDE) / PASO) + 1
    ts = [DESDE + i * PASO for i in range(n)]
    valores, peor_radio = [], 0.0
    for t in ts:
        z = z_hardy(t)
        if z.contains(0):
            raise SystemExit(f"signo indeterminado en t = {float(t)}")
        peor_radio = max(peor_radio, float(z.rad()))
        valores.append(round(float(z.mid()), 6))
    en_ventana = [(i + 1, g) for i, g in enumerate(ceros) if DESDE <= Fraction(g) <= HASTA]
    cambios = sum(1 for a, b in zip(valores, valores[1:]) if (a > 0) != (b > 0))
    if cambios != len(en_ventana):
        raise SystemExit(f"la malla fina ve {cambios} cambios de signo y la tabla tiene {len(en_ventana)} ceros")
    entre = [v for t, v in zip(ts, valores) if Fraction(en_ventana[1][1]) < t < Fraction(en_ventana[2][1])]
    salida = {
        "que_es": "Valores de la función Z de Hardy cerca del par de Lehmer (ceros 6709 y 6710). Z cambia de signo en cada cero.",
        "advertencia": "Ilustración calculada para la página de los guardianes; el resultado de la prueba TC-004 del plan está en experiments/TC004/RESULTADOS.md.",
        "generador": generador(__file__),
        "entorno": entorno(),
        "fuente_de_los_ceros": fuente,
        "definicion": "Z(t) = Re(exp(iθ(t)) ζ(1/2 + it)), θ(t) = Im lnΓ(1/4 + it/2) − (t/2) ln π (como experiments/C/contador.py)",
        "precision_bits": 96,
        "peor_radio": f"{peor_radio:.1e}",
        "t_desde": float(DESDE),
        "t_paso": float(PASO),
        "puntos": n,
        "ceros_en_la_ventana": [{"n": k, "gamma": g} for k, g in en_ventana],
        "cambios_de_signo_con_paso_fino": cambios,
        "Z_extremo_entre_6709_y_6710": max(entre, key=abs),
        "Z_extremo_en_la_ventana": max(valores, key=abs),
        "Z": valores,
    }
    escribir_json(DATOS / "lehmer.json", salida)


if __name__ == "__main__":
    main()
