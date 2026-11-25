"""Escribe site/datos/ceros.json: los primeros 100 ceros de la tabla zeros1 de
Odlyzko (evidence/A/zeros1.gz), tal como están escritos en la tabla.

Guardia: cada valor se compara con FLINT (acb.zeta_zeros) con el mismo margen
de la prueba A (3·10⁻⁹ + radio de la bola). Si uno falla, el script se detiene.

Uso: /home/user/venv-rh/bin/python -I site/datos/generar_ceros.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comun import DATOS, entorno, escribir_json, generador, leer_ceros_odlyzko  # noqa: E402

from flint import acb, arb, ctx  # noqa: E402

CUANTOS = 100
MARGEN = arb("3e-9")


def main():
    ceros, fuente = leer_ceros_odlyzko(CUANTOS)
    ctx.prec = 64
    flint = acb.zeta_zeros(1, CUANTOS)
    peor = arb(0)
    for texto, z in zip(ceros, flint):
        if not (z.real - arb(0.5)).is_zero():
            raise SystemExit(f"FLINT dio parte real distinta de 1/2 en {texto}")
        dif = abs(z.imag - arb(texto))
        if not dif.upper() <= MARGEN.lower():
            raise SystemExit(f"el cero {texto} se aleja de FLINT más que el margen: {dif}")
        if dif.upper() > peor.upper():
            peor = dif
    salida = {
        "que_es": "Primeros 100 ceros no triviales de la función zeta: la altura γ de cada uno, tal como la escribe la tabla zeros1 de Odlyzko (9 decimales). Cada cero es ½ + iγ.",
        "generador": generador(__file__),
        "entorno": entorno(),
        "fuente": fuente,
        "cuantos": CUANTOS,
        "gamma": ceros,
        "guardia_flint": {
            "que_hace": "compara cada γ con acb.zeta_zeros de FLINT (bolas, 64 bits) y exige parte real ½ exacta; margen 3·10⁻⁹ como en la prueba A",
            "margen": "3e-9",
            "peor_diferencia": f"{float(peor.upper()):.3e}",
            "pasa": True,
        },
    }
    escribir_json(DATOS / "ceros.json", salida)


if __name__ == "__main__":
    main()
