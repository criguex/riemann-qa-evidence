"""Escribe site/datos/paisaje.json (la malla del paisaje zeta en 3D) y
site/descargas/paisaje_zeta.stl (la misma malla, más gruesa, como sólido
imprimible).

Altura: log10 |ζ(σ + it)| calculada con FLINT (acb.zeta, bolas de 53 bits),
recortada a [-2, 1.6]: abajo para que los pozos (donde ζ = 0) tengan fondo,
arriba para el polo en s = 1, donde |ζ| crece sin límite.
Malla: σ de -1 a 2 cada 0,025; t de 0 a 40 cada 0,1, más una fila exacta en la
altura de cada cero de la tabla de Odlyzko (site/datos/ceros.json) menor que 40,
para que cada pozo llegue al fondo justo donde está el cero.

Uso: nice -n 10 /home/user/venv-rh/bin/python -I site/datos/generar_paisaje.py
"""
import math
import struct
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comun import DATOS, SITE, entorno, escribir_json, generador, leer_json, rel, sha256  # noqa: E402

from flint import acb, arb, ctx, fmpq  # noqa: E402

SIGMA_MIN, SIGMA_MAX, SIGMA_PASO = Fraction(-1), Fraction(2), Fraction(1, 40)
T_MIN, T_MAX, T_PASO = Fraction(0), Fraction(40), Fraction(1, 10)
PISO, TECHO = -2.0, 1.6
STL = SITE / "descargas" / "paisaje_zeta.stl"
# Medidas del sólido impreso, en milímetros
MM_SIGMA, MM_T, MM_ALTURA, MM_BASE = 30.0, 4.0, 8.0, 4.0


def a_arb(fr):
    return arb(fmpq(fr.numerator, fr.denominator))


def altura(sigma, t):
    """log10|ζ(σ+it)| recortado; devuelve también |ζ| para el registro."""
    if sigma == 1 and t == 0:
        return TECHO, None  # el polo: |ζ| no está definido, se recorta arriba
    z = acb(a_arb(sigma), a_arb(t)).zeta()
    a = abs(z)
    if not a.is_finite():
        return TECHO, None
    m = float(a.mid())
    if m <= 0:
        return PISO, m
    return min(TECHO, max(PISO, math.log10(m))), m


def malla(sigmas, ts):
    filas = []
    for t in ts:
        filas.append([round(altura(s, t)[0], 3) for s in sigmas])
    return filas


def triangulo(a, b, c):
    ux, uy, uz = (b[i] - a[i] for i in range(3))
    vx, vy, vz = (c[i] - a[i] for i in range(3))
    n = (uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx)
    largo = math.sqrt(sum(x * x for x in n)) or 1.0
    return struct.pack("<12fH", *(x / largo for x in n), *a, *b, *c, 0)


def escribir_stl(ruta, xs, ys, alturas):
    """Sólido cerrado: superficie arriba, paredes a los lados, fondo plano."""
    nx, ny = len(xs), len(ys)
    arriba = [[(xs[i], ys[j], alturas[j][i]) for i in range(nx)] for j in range(ny)]
    abajo = [[(xs[i], ys[j], 0.0) for i in range(nx)] for j in range(ny)]
    tris = []
    for j in range(ny - 1):
        for i in range(nx - 1):
            a, b, c, d = arriba[j][i], arriba[j][i + 1], arriba[j + 1][i + 1], arriba[j + 1][i]
            tris += [(a, b, c), (a, c, d)]
    # paredes (normales hacia afuera)
    for i in range(nx - 1):  # t mínimo (y = 0): normal -y
        tris += [(abajo[0][i], abajo[0][i + 1], arriba[0][i + 1]), (abajo[0][i], arriba[0][i + 1], arriba[0][i])]
        jm = ny - 1  # t máximo: normal +y
        tris += [(abajo[jm][i + 1], abajo[jm][i], arriba[jm][i]), (abajo[jm][i + 1], arriba[jm][i], arriba[jm][i + 1])]
    for j in range(ny - 1):  # σ mínimo (x = 0): normal -x
        tris += [(abajo[j + 1][0], abajo[j][0], arriba[j][0]), (abajo[j + 1][0], arriba[j][0], arriba[j + 1][0])]
        im = nx - 1  # σ máximo: normal +x
        tris += [(abajo[j][im], abajo[j + 1][im], arriba[j + 1][im]), (abajo[j][im], arriba[j + 1][im], arriba[j][im])]
    # fondo (normal -z): franjas a lo ancho, con abanicos en la primera y la última
    # fila para compartir cada arista con las paredes (sin uniones en T)
    izq, der = 0, nx - 1
    for j in range(ny - 1):
        a, b = abajo[j][izq], abajo[j][der]
        c, d = abajo[j + 1][der], abajo[j + 1][izq]
        if j == 0:
            for i in range(nx - 1):
                tris.append((abajo[0][i + 1], abajo[0][i], d))
            tris.append((b, d, c))
        elif j == ny - 2:
            for i in range(nx - 1):
                tris.append((abajo[ny - 1][i], abajo[ny - 1][i + 1], a))
            tris.append((a, c, b))
        else:
            tris += [(a, d, c), (a, c, b)]
    cabecera = b"Paisaje zeta: log10|zeta(s)| recortada; site/datos/generar_paisaje.py".ljust(80, b" ")
    datos = b"".join(triangulo(*t) for t in tris)
    Path(ruta).write_bytes(cabecera + struct.pack("<I", len(tris)) + datos)
    return tris


def revisar_cerrado(tris):
    """Guardia del STL: cada arista la comparten exactamente dos triángulos, en sentidos opuestos."""
    aristas = {}
    for t in tris:
        for k in range(3):
            a, b = t[k], t[(k + 1) % 3]
            aristas[(a, b)] = aristas.get((a, b), 0) + 1
    malas = [e for e, n in aristas.items() if n != 1 or aristas.get((e[1], e[0]), 0) != 1]
    return len(malas)


def main():
    ruta_ceros = DATOS / "ceros.json"
    ceros = leer_json(ruta_ceros)
    ctx.prec = 53
    n_sigma = int((SIGMA_MAX - SIGMA_MIN) / SIGMA_PASO) + 1
    sigmas = [SIGMA_MIN + i * SIGMA_PASO for i in range(n_sigma)]
    n_t = int((T_MAX - T_MIN) / T_PASO) + 1
    ts_uniformes = [T_MIN + j * T_PASO for j in range(n_t)]
    marcados = []
    for n, g in enumerate(ceros["gamma"], start=1):
        gamma = Fraction(g)
        if gamma < T_MAX:
            z = acb(arb(0.5), arb(g)).zeta()
            marcados.append({"n": n, "gamma": g, "abs_zeta_en_la_tabla": f"{float(abs(z).mid()):.1e}"})
    ts = sorted(set(ts_uniformes) | {Fraction(m["gamma"]) for m in marcados})
    medio = Fraction(1, 2)
    if medio not in sigmas:
        raise SystemExit("la malla no pasa por σ = 1/2")
    filas = malla(sigmas, ts)
    # guardia: en cada cero marcado el pozo llega al piso; lejos de los ceros, no
    i_medio = sigmas.index(medio)
    for m in marcados:
        j = ts.index(Fraction(m["gamma"]))
        if filas[j][i_medio] != PISO:
            raise SystemExit(f"el pozo del cero {m['gamma']} no llega al piso")
    en_piso = sum(1 for f in filas for v in f if v == PISO)

    # STL desde la misma malla: una de cada dos columnas y filas uniformes, más las filas de los ceros
    cols = [i for i, s in enumerate(sigmas) if (s - SIGMA_MIN) / SIGMA_PASO % 2 == 0]
    filas_stl = [j for j, t in enumerate(ts) if (t in ts_uniformes and ts_uniformes.index(t) % 2 == 0) or t not in ts_uniformes]
    xs = [float((sigmas[i] - SIGMA_MIN) * Fraction(MM_SIGMA).limit_denominator()) for i in cols]
    ys = [float(ts[j] * Fraction(MM_T).limit_denominator()) for j in filas_stl]
    alt = [[MM_BASE + (filas[j][i] - PISO) * MM_ALTURA for i in cols] for j in filas_stl]
    STL.parent.mkdir(parents=True, exist_ok=True)
    tris = escribir_stl(STL, xs, ys, alt)
    abiertas = revisar_cerrado(tris)
    if abiertas:
        raise SystemExit(f"el STL no es un sólido cerrado: {abiertas} aristas sin pareja")

    salida = {
        "que_es": "Paisaje de la función zeta: altura = log10 |ζ(σ + it)|, recortada. Cada fila es un valor de t; cada columna, un valor de σ.",
        "generador": generador(__file__),
        "entorno": entorno(),
        "entradas": {rel(ruta_ceros): sha256(ruta_ceros)},
        "calculo": "acb.zeta de python-flint, 53 bits; |ζ| tomado del centro de la bola",
        "altura": "log10 |ζ(σ + it)|",
        "recorte": {"piso": PISO, "techo": TECHO,
                    "por_que": "en un cero |ζ| = 0 y el logaritmo baja sin fin; en el polo s = 1 sube sin fin"},
        "sigma": [float(s) for s in sigmas],
        "t": [float(t) for t in ts],
        "polo": {"sigma": 1, "t": 0},
        "ceros_marcados": marcados,
        "puntos_en_el_piso": en_piso,
        "stl": {
            "ruta": rel(STL),
            "sha256": sha256(STL),
            "triangulos": len(tris),
            "solido_cerrado": True,
            "medidas_mm": {"ancho_sigma": round(xs[-1], 1), "largo_t": round(ys[-1], 1),
                           "alto_max": round(max(max(f) for f in alt), 1), "base": MM_BASE},
            "escala_mm": {"por_unidad_de_sigma": MM_SIGMA, "por_unidad_de_t": MM_T, "por_unidad_de_log10": MM_ALTURA},
        },
        "filas": filas,
    }
    escribir_json(DATOS / "paisaje.json", salida)


if __name__ == "__main__":
    main()
