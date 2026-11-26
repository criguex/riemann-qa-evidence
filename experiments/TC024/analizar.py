"""TC024 · Ajustes, extrapolaciones y veredictos automáticos. Registro previo: prereg/TC024-estres-de-candados.md

Uso:  python3 -I analizar.py <carpeta de evidencia>
Lee h1.json, h2_*.tsv, h2_*.json, h3.json, cver.json y h4.json; escribe medianas.tsv, ajustes.json y veredictos.json.
Las reglas de ajuste y las predicciones están aquí y en el registro previo, escritas antes de correr.
Las extrapolaciones son EXTRAPOLACIONES: no se midió nada de 1024 ni de 2048 bits en H2.
"""
import json
import math
import os
import statistics
import sys

ANIO_S = 365.25 * 86400
EDAD_UNIVERSO_ANIOS = 1.38e10  # Planck 2018 según Wikipedia («Age of the universe»): 13,8 mil millones de años
RSA250 = {"bits": 829, "nucleo_anios": 2700, "fuente": "Wikipedia, «RSA numbers»: RSA-250, febrero de 2020, Boudot y otros, "
          "≈ 2700 años-núcleo de un Intel Xeon Gold 6130 a 2,1 GHz (fuente secundaria; la primaria no se pudo abrir)"}
GNFS_C = (64 / 9) ** (1 / 3)

# Reglas de ajuste (registro previo, sección «Ajustes»)
PISO_S = 0.01          # solo puntos con mediana >= 10 ms (el resto es costo fijo de Python y FLINT)
FLINT_DESDE_BITS = 128  # región de la criba cuadrática (> 76 bits) y lejos del cambio SQUFOF/QS

# Predicciones (registro previo)
PRED_PENDIENTE = {"tentativa": (0.40, 0.60), "rho": (0.20, 0.33)}
PRED_C_FLINT = (0.6, 1.4)
PRED_ULTIMO = {"tentativa": (56, 64), "rho": (100, 124), "flint": (230, 290)}
H3_PRED = {  # (candado, ataque): ("abre", t_min, t_max) | ("no",) | ("sin predicción",)
    ("M1", "A-fermat"): ("abre", 1e-6, 1e-2), ("M2", "A-fermat"): ("abre", 1e-6, 1e-2),
    ("M3", "A-pm1"): ("abre", 0.1, 30), ("M4", "A-pm1"): ("abre", 0.1, 30),
    ("M4", "A-tentativa"): ("abre", 1e-3, 1), ("M4", "A-rho"): ("abre", 1e-4, 0.1),
    ("M1", "A-flint"): ("abre", 1e-2, 120), ("M4", "A-flint"): ("sin predicción",),
}
G1_PRED = {"CONTROL": True, "M1": False, "M2": False, "M3": True, "M4": True}


def leer_tsv(ruta):
    lineas = open(ruta).read().splitlines()
    cab = lineas[0].split("\t")
    return [dict(zip(cab, l.split("\t"))) for l in lineas[1:] if l.strip()]


def minimos_cuadrados(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
    a = my - b * mx
    res = [y - (a + b * x) for x, y in zip(xs, ys)]
    syy = sum((y - my) ** 2 for y in ys)
    r2 = 1 - sum(r * r for r in res) / syy if syy else 1.0
    return a, b, r2, max(abs(r) for r in res)


def L_half(bits):
    ln = bits * math.log(2)
    return math.sqrt(ln * math.log(ln))


def L_tercio(bits):
    ln = bits * math.log(2)
    return GNFS_C * ln ** (1 / 3) * math.log(ln) ** (2 / 3)


def main():
    d = sys.argv[1]
    out = {"nota": "EXTRAPOLACIÓN: los valores de 1024 y 2048 bits no se midieron; salen de ajustar curvas a lo medido y suponer que siguen igual.",
           "edad_universo_anios": EDAD_UNIVERSO_ANIOS, "metodos": {}}
    ver = {}
    # ---------------- H1
    h1 = json.load(open(os.path.join(d, "h1.json")))
    max_med = max(f["mediana_s"] for f in h1["filas"])
    ver["H1"] = {"prediccion": "toda mediana < 1 ms (y < 10 µs); control del reloj > 1 ms; todos los productos correctos",
                 "max_mediana_s": max_med, "control_reloj_s": h1["control_reloj"]["mediana_s"],
                 "cumple": max_med < 1e-3 and h1["control_reloj"]["mediana_s"] > 1e-3 and all(f["producto_correcto"] for f in h1["filas"]),
                 "cumple_10us": max_med < 1e-5}
    # ---------------- H2
    filas_med = []
    discrepancias = 0
    total_verif = 0
    for m in ("tentativa", "rho", "flint"):
        ruta = os.path.join(d, f"h2_{m}.tsv")
        if not os.path.exists(ruta):
            continue
        filas = leer_tsv(ruta)
        meta = json.load(open(os.path.join(d, f"h2_{m}.json")))
        por_bits = {}
        for f in filas:
            por_bits.setdefault(int(f["n_bits"]), []).append(f)
            if f["estado"] == "terminó":
                total_verif += 1
                discrepancias += f["verificado"] != "sí"
        puntos = []
        ultimo_completo = None
        for b in sorted(por_bits):
            fs = por_bits[b]
            term = [f for f in fs if f["estado"] == "terminó"]
            completo = len(term) == len(fs) and all(f["verificado"] == "sí" for f in term)
            ts = [float(f["t_s"]) for f in term]
            cs = [float(f["cpu_s"]) for f in term]
            pas = [int(f["pasos"]) for f in term if f["pasos"]]
            med = statistics.median(ts) if ts else None
            fila = {"metodo": m, "n_bits": b, "intentos": len(fs), "terminaron": len(term), "mediana_s": med,
                    "min_s": min(ts) if ts else None, "max_s": max(ts) if ts else None,
                    "mediana_cpu_s": statistics.median(cs) if cs else None,
                    "mediana_pasos": statistics.median(pas) if pas else None,
                    "estados": ",".join(f["estado"] for f in fs)}
            filas_med.append(fila)
            if completo:
                ultimo_completo = b
                if med >= PISO_S and (m != "flint" or b >= FLINT_DESDE_BITS):
                    puntos.append((b, med, fila["mediana_pasos"]))
        info = {"motivo_fin": meta["motivo_fin"], "tope_s": meta["tope_s"], "ultimo_tamano_completo": ultimo_completo,
                "puntos_del_ajuste": [p[0] for p in puntos]}
        if len(puntos) >= 3:
            xs = [p[0] for p in puntos]
            if m in ("tentativa", "rho"):
                a, b, r2, maxres = minimos_cuadrados(xs, [math.log2(p[1]) for p in puntos])
                info["modelo"] = "log2 t = a + b·bits"
                info.update({"a": a, "b": b, "r2": r2, "max_residuo_log2": maxres, "teoria_b": 0.5 if m == "tentativa" else 0.25})
                ext = {k: (a + b * k) * math.log10(2) for k in (1024, 2048)}  # log10 de segundos
                if m == "rho":
                    a4 = statistics.mean(math.log2(p[1]) - p[0] / 4 for p in puntos)
                    info["a_con_b_fijo_un_cuarto"] = a4
                    info["extrapolacion_b_fijo_un_cuarto_log10_s"] = {str(k): (a4 + k / 4) * math.log10(2) for k in (1024, 2048)}
                    pp = [(p[0], math.log2(p[2])) for p in puntos if p[2]]
                    if len(pp) >= 3:
                        _, bp, r2p, _ = minimos_cuadrados([x for x, _ in pp], [y for _, y in pp])
                        info["pendiente_pasos"] = bp
                        info["r2_pasos"] = r2p
                lo, hi = PRED_PENDIENTE[m]
                pend_ok = lo <= b <= hi
                pred_txt = f"pendiente b en [{lo}, {hi}]"
                valor = b
            else:
                ys = [math.log(p[1]) for p in puntos]
                a, c, r2, maxres = minimos_cuadrados([L_half(x) for x in xs], ys)
                info["modelo"] = "ln t = a + c·√(ln n · ln ln n)   (forma L[1/2] de la criba cuadrática)"
                info.update({"a": a, "c": c, "r2": r2, "max_residuo_ln": maxres, "teoria_c": 1.0})
                ext = {k: (a + c * L_half(k)) / math.log(10) for k in (1024, 2048)}  # log10 de segundos
                lo, hi = PRED_C_FLINT
                pend_ok = lo <= c <= hi
                pred_txt = f"c en [{lo}, {hi}]"
                valor = c
            info["extrapolacion_log10_s"] = {str(k): v for k, v in ext.items()}
            info["extrapolacion_log10_anios"] = {str(k): v - math.log10(ANIO_S) for k, v in ext.items()}
            info["log10_veces_edad_universo"] = {str(k): v - math.log10(ANIO_S) - math.log10(EDAD_UNIVERSO_ANIOS) for k, v in ext.items()}
            lo_u, hi_u = PRED_ULTIMO[m]
            ver[f"H2-{m}"] = {"prediccion": pred_txt + f"; último tamaño completo en [{lo_u}, {hi_u}] bits",
                              "valor": valor, "ultimo_tamano_completo": ultimo_completo,
                              "cumple": pend_ok and ultimo_completo is not None and lo_u <= ultimo_completo <= hi_u,
                              "cumple_forma": pend_ok}
        out["metodos"][m] = info
    # Referencia GNFS (no medida): escala L[1/3, (64/9)^(1/3)] desde RSA-250, sin el o(1).
    ref = {str(k): RSA250["nucleo_anios"] * math.exp(L_tercio(k) - L_tercio(RSA250["bits"])) for k in (1024, 2048)}
    out["referencia_gnfs"] = {"supuesto": "t(k) = 2700 años-núcleo · exp(L(k) − L(829)), L = (64/9)^(1/3)·(ln n)^(1/3)·(ln ln n)^(2/3), sin el o(1)",
                              "fuente_ancla": RSA250["fuente"], "anios_nucleo": ref,
                              "veces_edad_universo_un_nucleo": {k: v / EDAD_UNIVERSO_ANIOS for k, v in ref.items()}}
    ver["H2-extrapolacion"] = {"prediccion": "a 2048 bits, cada método medido (un núcleo) da más que la edad del universo; a 1024, más de 10^6 años",
                               "cumple": all(out["metodos"].get(m, {}).get("log10_veces_edad_universo", {}).get("2048", -1) > 0 and
                                             out["metodos"].get(m, {}).get("extrapolacion_log10_anios", {}).get("1024", 0) > 6
                                             for m in ("tentativa", "rho", "flint"))}
    # Orden de los métodos en los tamaños medidos por varios (>= 56 bits, mediana >= 1 ms)
    medianas = {(f["metodo"], f["n_bits"]): f["mediana_s"] for f in filas_med if f["terminaron"] == f["intentos"]}
    violaciones = []
    for b in sorted({k[1] for k in medianas}):
        if b < 56:
            continue
        v = [(m, medianas.get((m, b))) for m in ("flint", "rho", "tentativa")]
        v = [(m, t) for m, t in v if t is not None]
        for (m1, t1), (m2, t2) in zip(v, v[1:]):
            if max(t1, t2) >= 1e-3 and not t1 < t2:
                violaciones.append({"bits": b, "mas_rapido_esperado": m1, "t1": t1, "otro": m2, "t2": t2})
    ver["H2-orden"] = {"prediccion": "desde 56 bits: flint < rho < tentativa", "violaciones": violaciones, "cumple": not violaciones}
    with open(os.path.join(d, "medianas.tsv"), "w") as fo:
        cols = list(filas_med[0].keys())
        fo.write("\t".join(cols) + "\n")
        for f in filas_med:
            fo.write("\t".join("" if f[c] is None else (f"{f[c]:.6g}" if isinstance(f[c], float) else str(f[c])) for c in cols) + "\n")
    # ---------------- H3
    rh3 = os.path.join(d, "h3.json")
    h3 = json.load(open(rh3)) if os.path.exists(rh3) else []
    filas3 = []
    for cand in h3:
        g1_ok = cand["G1_pasa"] == G1_PRED[cand["id"]]
        filas3.append({"candado": cand["id"], "fila": "G1", "prediccion": "pasa" if G1_PRED[cand["id"]] else "rechaza",
                       "observado": "pasa" if cand["G1_pasa"] else "rechaza", "cumple": g1_ok})
        for a in cand["ataques"]:
            pred = H3_PRED.get((cand["id"], a["ataque"]), ("no",))
            if pred[0] == "abre":
                ok = a["abrio"] and pred[1] <= a["t_s"] <= pred[2]
                ptxt = f"abre en [{pred[1]:g}, {pred[2]:g}] s"
            elif pred[0] == "no":
                ok = not a["abrio"]
                ptxt = "no abre"
            else:
                ok = None
                ptxt = "sin predicción"
            filas3.append({"candado": cand["id"], "fila": a["ataque"], "prediccion": ptxt,
                           "observado": (f"abre en {a['t_s']:.3g} s" if a["abrio"] else f"no abre ({a['estado']}, {a['t_s']:.3g} s)"),
                           "cumple": ok})
        discrepancias += sum(1 for a in cand["ataques"] if a["factor"] and not a["abrio"])
        total_verif += sum(1 for a in cand["ataques"] if a["factor"])
    ver["H3"] = {"filas": filas3, "cumplen": sum(1 for f in filas3 if f["cumple"] is True),
                 "no_cumplen": sum(1 for f in filas3 if f["cumple"] is False), "sin_prediccion": sum(1 for f in filas3 if f["cumple"] is None),
                 "control_no_abre": all(not a["abrio"] for c in h3 if c["id"] == "CONTROL" for a in c["ataques"])}
    gen_ok = all(c["p_primo"][0] and c["q_primo"][0] and c["producto"] for c in h3)
    # ---------------- controles de corrección
    cv = json.load(open(os.path.join(d, "cver.json")))
    ver["C-VER"] = {"prediccion": "el verificador acepta el factor bueno y rechaza los 5 falsos", "cumple": all(c["responde"] for c in cv)}
    ver["C-CORRECCION"] = {"prediccion": "0 factorizaciones que no se verifican; 0 primos generados que fallan el test independiente",
                           "factorizaciones_verificadas": total_verif, "discrepancias": discrepancias,
                           "candados_H3_generados_bien": gen_ok, "cumple": discrepancias == 0 and gen_ok}
    # ---------------- H4
    rh4 = os.path.join(d, "h4.json")
    if os.path.exists(rh4):
        h4 = json.load(open(rh4))
        ver["H4"] = {"resumen": h4["resumen"],
                     "alcanzables_ok": all(c["observado"] in ("ok", "rechaza con aviso", "abre bien", "no abre") for c in h4["casos"] if c["alcanzable_por_la_interfaz"]),
                     "fallos": [{"caso": c["caso"], "observado": c["observado"], "error": c["error"], "alcanzable": c["alcanzable_por_la_interfaz"]}
                                for c in h4["casos"] if c["observado"] not in ("ok", "rechaza con aviso", "abre bien", "no abre")],
                     "no_como_se_predijo": [c["caso"] for c in h4["casos"] if c["como_se_predijo"] is False]}
    json.dump(out, open(os.path.join(d, "ajustes.json"), "w"), ensure_ascii=False, indent=1)
    json.dump(ver, open(os.path.join(d, "veredictos.json"), "w"), ensure_ascii=False, indent=1)
    for k, v in ver.items():
        print(k, "→", v.get("cumple", ""), {kk: vv for kk, vv in v.items() if kk in ("valor", "ultimo_tamano_completo", "max_mediana_s", "cumplen", "no_cumplen", "violaciones")})


if __name__ == "__main__":
    main()
