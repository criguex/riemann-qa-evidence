"""Escribe site/datos/musica.json: la escalera de Riemann J(x) reconstruida con
0, 1, 5, 10, 50 y 100 ceros (fórmula explícita de Riemann, 1859).

    J(x) = li(x) − Σ_ρ li(x^ρ) − ln 2 + ∫_x^∞ dt / (t (t² − 1) ln t)

J(x) sube 1 en cada primo p, 1/2 en cada p², 1/3 en cada p³, etc. La suma va
sobre los ceros ρ = ½ + iγ en pares (ρ, ρ̄), ordenados por γ; cada par aporta
2·Re li(x^ρ), con li(x^ρ) = Ei(ρ ln x). Los γ salen de site/datos/ceros.json
(tabla de Odlyzko). Ei y li se calculan con FLINT (acb.ei, bolas de 64 bits);
la integral, con mpmath.

Control: en x = n + ½ (n = 2 … 99) se compara cada curva con J(x) exacta y se
guarda el error máximo. No es una demostración de nada: muestra cómo la suma
de ondas se acerca a la escalera.

Uso: /home/user/venv-rh/bin/python -I site/datos/generar_musica.py
"""
import math
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comun import DATOS, entorno, escribir_json, generador, leer_json, rel, sha256  # noqa: E402

import mpmath as mp  # noqa: E402
from flint import acb, ctx  # noqa: E402

KS = [0, 1, 5, 10, 50, 100]
ONDAS = [1, 2, 3]
X_MIN, X_MAX, PUNTOS = 1.5, 100.0, 1600


def primos_hasta(n):
    criba = bytearray([1]) * (n + 1)
    criba[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if criba[i]:
            criba[i * i::i] = bytearray(len(criba[i * i::i]))
    return [i for i in range(n + 1) if criba[i]]


def escalones(n):
    """Saltos de J hasta n: (p^k, 1/k) para cada potencia de primo."""
    out = []
    for p in primos_hasta(n):
        k, q = 1, p
        while q <= n:
            out.append((q, Fraction(1, k), p, k))
            k, q = k + 1, q * p
    return sorted(out)


def j_exacta(x, saltos):
    return float(sum(f for q, f, _, _ in saltos if q <= x))


def parte_suave(x):
    mp.mp.dps = 30
    cola = mp.quad(lambda t: 1 / (t * (t * t - 1) * mp.log(t)), [x, 2 * x, mp.inf])
    return float(mp.li(x) - mp.log(2) + cola)


def onda(x, gamma):
    """Aporte de un par de ceros: −2·Re li(x^ρ), con li(x^ρ) = Ei(ρ ln x)."""
    lx = math.log(x)
    e = acb(0.5 * lx, gamma * lx).ei()
    return -2 * float(e.real.mid())


def main():
    ruta_ceros = DATOS / "ceros.json"
    ceros = leer_json(ruta_ceros)
    gammas = [float(g) for g in ceros["gamma"]]
    if len(gammas) < max(KS):
        raise SystemExit("ceros.json no tiene suficientes ceros")
    ctx.prec = 64
    saltos = escalones(int(X_MAX))
    paso = (math.log(X_MAX) - math.log(X_MIN)) / (PUNTOS - 1)
    xs = [math.exp(math.log(X_MIN) + i * paso) for i in range(PUNTOS)]

    def curvas_en(x):
        base = parte_suave(x)
        acumulado, salida, ondas = base, {0: base}, {}
        for k, g in enumerate(gammas[:max(KS)], start=1):
            w = onda(x, g)
            acumulado += w
            if k in KS:
                salida[k] = acumulado
            if k in ONDAS:
                ondas[k] = w
        return salida, ondas

    curvas = {k: [] for k in KS}
    ondas = {k: [] for k in ONDAS}
    for x in xs:
        c, o = curvas_en(x)
        for k in KS:
            curvas[k].append(round(c[k], 4))
        for k in ONDAS:
            ondas[k].append(round(o[k], 4))

    control = []
    error_max = {k: 0.0 for k in KS}
    for n in range(2, int(X_MAX)):
        x = n + 0.5
        c, _ = curvas_en(x)
        exacta = j_exacta(x, saltos)
        fila = [x, round(exacta, 4)]
        for k in KS:
            fila.append(round(c[k], 4))
            error_max[k] = max(error_max[k], abs(c[k] - exacta))
        control.append(fila)

    salida = {
        "que_es": "Escalera de Riemann J(x) (sube 1 en cada primo y 1/k en cada potencia p^k) y su reconstrucción con la fórmula explícita usando los primeros K ceros.",
        "formula": "J(x) = li(x) − Σ_ρ li(x^ρ) − ln 2 + ∫_x^∞ dt/(t(t²−1) ln t); cada cero ρ = ½ + iγ va con su reflejo ½ − iγ y el par aporta −2·Re Ei(ρ ln x)",
        "generador": generador(__file__),
        "entorno": entorno(),
        "entradas": {rel(ruta_ceros): sha256(ruta_ceros)},
        "K": KS,
        "x_min": X_MIN,
        "x_max": X_MAX,
        "muestreo": f"{PUNTOS} puntos espaciados por igual en ln x",
        "x": [round(x, 4) for x in xs],
        "curvas": {str(k): curvas[k] for k in KS},
        "ondas": {str(k): ondas[k] for k in ONDAS},
        "saltos": [{"x": q, "sube": f"{f.numerator}/{f.denominator}" if f.denominator > 1 else "1", "primo": p, "potencia": k}
                   for q, f, p, k in saltos],
        "control": {
            "que_hace": "compara cada curva con J(x) exacta en x = n + ½, n = 2 … 99 (lejos de los saltos)",
            "error_maximo": {str(k): round(error_max[k], 4) for k in KS},
            "columnas": ["x", "J_exacta"] + [f"K{k}" for k in KS],
            "filas": control,
        },
    }
    escribir_json(DATOS / "musica.json", salida)
    print("error máximo por K:", {k: round(v, 3) for k, v in error_max.items()}, file=sys.stderr)


if __name__ == "__main__":
    main()
