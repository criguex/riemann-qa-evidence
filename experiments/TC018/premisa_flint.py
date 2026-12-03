"""TC018: la premisa numérica de M1 y M5, certificada con FLINT (bolas de 128 bits).

Registro previo: prereg/TC018-alpoge-mutantes-del-enunciado.md.
Uso:  python -I experiments/TC018/premisa_flint.py --json <salida.json>

Lean (TC018/Puentes.lean) demuestra `hardyZ 14 * hardyZ 15 < 0 → ¬ M1` y lo mismo para M5, y
`hardyZ t = Re(ζ(½+it)·Γℝ(½+it)) / ‖Γℝ(½+it)‖` (TC018/HardyZ.lean). Aquí FLINT evalúa esa misma
expresión, con Γℝ(s) = π^(−s/2)·Γ(s/2), y dice si la bola del producto queda entera bajo 0.

Además (AGREGADO después del registro, sin predicción registrada; no cambia ningún veredicto):
el valor basura de Mathlib `LFunction (1 : DirichletCharacter ℂ N) 1`, que decide M3. Mathlib lo
caracteriza como límite (`tendsto_hurwitzZeta_sub_one_div_nhds_one` y la definición
`ZMod.LFunction`), y para s ≠ 1 L(1_N, s) = ∏_{p|N}(1 − p^(−s))·ζ(s) (`LFunctionTrivChar_eq_mul_riemannZeta`).
Juntando las dos cosas: L(1_N, 1) = lim_{s→1} [∏(1 − p^(−s))·ζ(s) − N^(−s)·φ(N) / ((s − 1)·Γℝ(s))].
Se evalúa en s = 1 + ε (ε = 10⁻⁴⁰, 640 bits) y se compara con la fórmula escrita en el registro:
(φ(N)/N)·[(γ − log 4π)/2 + log N + Σ_{p|N} log p/(p − 1)]. El paso «límite = valor de Mathlib» es
lectura de la fuente de Mathlib, no está demostrado en Lean aquí.
"""
import argparse
import hashlib
import json
import sys
import time

import flint
from flint import acb, arb, ctx, fmpz


def texto(x, cifras=40):
    return [x.mid().str(cifras, radius=False), x.rad().str(5, radius=False)]


def gammaR(s):
    return (acb(arb.pi()) ** (-s / 2)) * (s / 2).gamma()


def hardy_z(t):
    s = acb(arb("0.5"), arb(t))
    g = gammaR(s)
    return (s.zeta() * g).real / abs(g)


def factores_primos(n):
    return sorted({int(p) for p, _ in fmpz(n).factor()}) if n > 1 else []


def phi(n):
    r = n
    for p in factores_primos(n):
        r = r // p * (p - 1)
    return r


def basura_limite(N, eps_exp=40):
    s = acb(1) + acb(arb(10) ** (-eps_exp))
    prod = acb(1)
    for p in factores_primos(N):
        prod *= 1 - acb(p) ** (-s)
    return prod * s.zeta() - acb(N) ** (-s) * phi(N) / ((s - 1) * gammaR(s))


def basura_formula(N):
    g, pi = arb.const_euler(), arb.pi()
    suma = sum((arb(p).log() / (p - 1) for p in factores_primos(N)), arb(0))
    return arb(phi(N)) / N * ((g - (4 * pi).log()) / 2 + arb(N).log() + suma)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", required=True)
    a = ap.parse_args()
    t0 = time.time()
    ctx.prec = 128
    z14, z15 = hardy_z(14), hardy_z(15)
    prod = z14 * z15
    premisa = bool(prod < 0)  # arb: True solo si TODA la bola está bajo 0
    res = {
        "python": sys.version.split()[0], "python_flint": flint.__version__, "flint": flint.__FLINT_VERSION__,
        "script_sha256": hashlib.sha256(open(__file__, "rb").read()).hexdigest(),
        "prec_bits": 128,
        "Z14": texto(z14), "Z15": texto(z15), "producto": texto(prod),
        "Z14_negativo": bool(z14 < 0), "Z15_positivo": bool(z15 > 0),
        "premisa_hardyZ14_por_hardyZ15_negativo": premisa,
    }
    # Agregado: valor basura de L(1_N, 1) por el límite, contra la fórmula del registro.
    ctx.prec = 640
    filas = []
    for N in range(1, 31):
        lim, form = basura_limite(N), basura_formula(N)
        dif = abs(lim - acb(form))
        filas.append({"N": N, "phi": phi(N), "limite_s_1_mas_1e-40": texto(lim.real, 30),
                      "limite_im": texto(lim.imag, 5), "formula": texto(form, 30),
                      "dif_abs_cota": dif.upper().str(5, radius=False),
                      "formula_contiene_0": bool(form.contains(0))})
    res["agregado_M3_valor_basura"] = {
        "aviso": "Agregado después del registro, sin predicción registrada. No cambia veredictos.",
        "eps": "1e-40", "prec_bits": 640, "filas": filas,
        "max_dif": max(float(f["dif_abs_cota"]) for f in filas),
        "algun_N_con_0_en_la_bola": any(f["formula_contiene_0"] for f in filas),
    }
    ctx.prec = 128
    res["segundos"] = round(time.time() - t0, 2)
    with open(a.json, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1, ensure_ascii=False)
    print(json.dumps({k: res[k] for k in ("Z14", "Z15", "premisa_hardyZ14_por_hardyZ15_negativo")}, ensure_ascii=False))
    print("agregado M3: max |límite − fórmula| =", res["agregado_M3_valor_basura"]["max_dif"],
          "· algún N con 0 en la bola:", res["agregado_M3_valor_basura"]["algun_N_con_0_en_la_bola"])
    return 0 if premisa else 1


if __name__ == "__main__":
    sys.exit(main())
