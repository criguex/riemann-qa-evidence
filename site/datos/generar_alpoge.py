"""Escribe site/datos/alpoge.json para la estación 8 (revisores.html): los resultados de
TC013 a TC016, TC018, TC023, B0, B1 (B1-b) y TC017 (TC017-c) sobre la prueba en Lean de Alpöge (20-nov-2026)
y la cuenta de la revisión de su nota.

Nada se escribe a mano: cada número sale de evidence/ (commiteado) o de un archivo del
repo, y el SHA-256 de cada archivo leído queda en la salida. Un caso que todavía no
tiene evidencia queda con "estado": "pendiente".

Uso: python3 -I site/datos/generar_alpoge.py
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comun import DATOS, RAIZ, escribir_json, generador, leer_json, rel, sha256  # noqa: E402

EV = RAIZ / "evidence"
fuentes = []


def leer(ruta):
    fuentes.append({"ruta": rel(ruta), "sha256": sha256(ruta)})
    return leer_json(ruta)


def archivo_original():
    p = RAIZ / "experiments" / "TC013" / "tamnd" / "release.sha256"
    fuentes.append({"ruta": rel(p), "sha256": sha256(p)})
    h = next(l.split()[0] for l in p.read_text(encoding="utf-8").splitlines() if l.endswith(" lean.tar.gz"))
    return {"url": "https://alpo.ge/lean.tar.gz.part01 … part14", "sha256": h}


def tc013():
    p = EV / "TC013" / "TC013.json"
    if not p.is_file():
        return {"estado": "pendiente"}
    d = leer(p)
    muts = []
    for m, r in d["resultados"].items():
        muts.append({"id": m, "veredicto": r["veredicto"], "prediccion": r["prediccion"],
                     "coincide": all(r["coincide"].values())})
    return {"estado": "hecha", "archivos": d["referencia"]["archivos"],
            "linea_base": d["H1_veredicto"], "mutantes": muts,
            "predicciones": d["total_predicciones"]}


def tc014():
    d = leer(EV / "TC014" / "TC014.json")
    return {"estado": "hecha", "archivos": d["H1"]["archivos"], "lineas": d["H1"]["lineas"],
            "declaraciones": d["H2"]["declaraciones_textuales"], "cierre_main": d["H4"]["cierre_main"],
            "fuera_del_cierre": d["H4"]["fuera_del_cierre"], "prediccion_modulos_muertos": d["H4"]["veredicto"],
            "cutcptcopy_en_cierre": d["H5"]["CutCptCopy_en_cierre"]}


def tc015():
    p = EV / "TC015" / "TC015.json"
    if not p.is_file():
        return {"estado": "pendiente"}
    d = leer(p)
    muts = [{"id": m, "veredicto": r["veredicto"], "prediccion": r["prediccion"],
             "coincide": all(v is True for v in r["coincide"].values())} for m, r in d["resultados"].items()]
    return {"estado": "hecha", "linea_base": d["H1_veredicto"], "mutantes": muts, "predicciones": d["total_predicciones"]}


def tc016():
    p = EV / "TC016" / "TC016.out"
    fuentes.append({"ruta": rel(p), "sha256": sha256(p)})
    filas = []
    for linea in p.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(v4\.\d+\.\d+) ([0-9a-f]{8}) ([0-9a-f]{40})$", linea)
        if m:
            filas.append([m.group(1), m.group(3)[:8]])
    if not filas:
        raise SystemExit("TC016.out no tiene la tabla de versiones")
    return {"estado": "hecha", "version_alpoge": "v4.33.1", "versiones": filas}


def todo_como_se_predijo(ruta):
    d = leer(ruta)
    v = d["veredictos"]
    return {"estado": "hecha", "filas": len(v), "como_se_predijo": sum(bool(x["como_se_predijo"]) for x in v.values()),
            "todo_como_se_predijo": d["todo_como_se_predijo"], "veredictos": {k: x["obs"] for k, x in v.items()}}


def tc018():
    # La corrida TC018 se cayó en el resumen (FINDINGS F10); cuenta su repetición TC018-b.
    p = EV / "TC018-b" / "TC018.json"
    if not p.is_file():
        return {"estado": "pendiente"}
    out = todo_como_se_predijo(p)
    # TC018-m3 cerró en Lean el caso N ≥ 2 de M3 (M3d), que TC018-b dejó INDECIDIDO.
    m = EV / "TC018-m3" / "TC018-m3.json"
    if m.is_file():
        d = leer(m)
        fuentes.append({"ruta": rel(m), "sha256": sha256(m)})
        out["m3_en_lean"] = d["veredictos"]["M3"]["obs"]
        out["m3_demostrado"] = d["veredictos"]["M3"]["obs"] == "EQUIVALENT demostrado" and d["todo_como_se_predijo"]
    return out


def tc023():
    p = EV / "TC023" / "TC023.json"
    return todo_como_se_predijo(p) if p.is_file() else {"estado": "pendiente"}


def b0():
    d = leer(EV / "B0" / "resumen.json")
    p = EV / "B0" / "recursos.csv"
    fuentes.append({"ruta": rel(p), "sha256": sha256(p)})
    filas = [l.split(",") for l in p.read_text(encoding="utf-8").splitlines()]
    col = filas[0].index("oleans")
    build = d["pasos"]["build"]
    return {"estado": "hecha", "veredictos": d["veredictos"], "modulos_compilados": int(filas[-1][col]),
            "lineas_error": build["lineas_error"], "minutos_de_build": round(build["duracion_s"] / 60),
            "ram_max_gb": round(d["recursos"]["ram_usada_max_gb"], 1)}


def b1():
    """B1 (el build completo). B1 se cortó el 28-nov sin recibo; lo terminó B1-b, que sí tiene recibo
    y resumen.json. Si evidence/B1 existe sin el resumen de B1-b, se detiene: hay que enseñarle a leer
    lo que haya."""
    if not (EV / "B1").exists():
        p = RAIZ / "features" / "README.md"
        texto = "B1 (en curso)"
        if texto not in p.read_text(encoding="utf-8"):
            raise SystemExit(f"no encuentro «{texto}» en {rel(p)}")
        fuentes.append({"ruta": rel(p), "sha256": sha256(p)})
        return {"estado": "en_curso", "cita": {"texto": texto, "fuente": rel(p)}}
    p = EV / "B1" / "B1-b" / "resumen.json"
    if not p.is_file():
        raise SystemExit("evidence/B1 existe sin B1-b/resumen.json: falta enseñarle a generar_alpoge.py a leer sus resultados")
    recibo = leer(EV / "B1" / "B1-b" / "B1-b.run.json")
    d = leer(p)
    if recibo["resultados"].get(rel(p)) != sha256(p):
        raise SystemExit(f"{rel(p)} no coincide con el hash de su recibo")
    # Hasta dónde llegó B1 antes del corte: la última muestra de su recursos.csv.
    r = EV / "B1" / "B1" / "recursos.csv"
    fuentes.append({"ruta": rel(r), "sha256": sha256(r)})
    filas = [l.split(",") for l in r.read_text(encoding="utf-8").splitlines()]
    oleans_b1 = int(filas[-1][filas[0].index("oleans")])
    todo_pass = all(v == "PASS" for v in d["veredictos"].values())
    compilo = recibo["codigo_salida"] == 0 and d["codigo_salida"] == 0 and d["lineas_error"] == 0 and d["oleans_final"] == d["oleans_esperados"]
    return {"estado": "hecha", "corrida": "B1-b", "compilo_entera": compilo and todo_pass,
            "veredictos": d["veredictos"], "codigo_salida": d["codigo_salida"], "lineas_error": d["lineas_error"],
            "modulos": d["oleans_final"], "modulos_esperados": d["oleans_esperados"],
            "horas_b1b": round(recibo["duracion_s"] / 3600, 1), "ram_max_gb": round(d["ram_max_gb"], 1),
            "b1_cortada_en": oleans_b1, "axiomas": "ver TC017"}


def tc017():
    """TC017 (axiomas de los 5 teoremas de Main y de todo el entorno, recalculados). Cuenta TC017-c:
    TC017 y TC017-b pararon A2 y se repitieron (experiments/G2/corridas-repetidas.tsv). Lee los
    veredictos de resumen.py (TC017.json), lo que recalculó la herramienta (a2.json) y el guardián con
    las opciones del lakefile (a3b_guardian.json), y comprueba sus SHA-256 contra el recibo."""
    car = EV / "TC017-c"
    p = car / "TC017.json"
    if not p.is_file():
        return {"estado": "pendiente"}
    recibo = leer(car / "TC017-c.run.json")
    for f in ("TC017.json", "a2.json", "a3b_guardian.json"):
        if recibo["resultados"].get(rel(car / f)) != sha256(car / f):
            raise SystemExit(f"{rel(car / f)} no coincide con el hash de su recibo")
    d, a2, g = leer(p), leer(car / "a2.json"), leer(car / "a3b_guardian.json")
    permitidos = sorted(["propext", "Classical.choice", "Quot.sound"])
    no_perm = {x["axioma"]: x["dependientes"] for x in a2["por_axioma"] if not x["permitido"] and x["dependientes"] > 0}
    del_proyecto = sum(x["por_origen"].get("proyecto", 0) for x in a2["por_axioma"] if not x["permitido"])
    sorry = next(x["dependientes"] for x in a2["por_axioma"] if x["axioma"] == "sorryAx")
    cut = next(x for x in g["archivos"] if x["archivo"].endswith("CutMainCpt.lean"))
    return {"estado": "hecha", "corrida": "TC017-c", "corrida_valida": d["corrida_valida"],
            "teoremas": {t: ax for t, ax in d["A1"].items()},
            "solo_los_tres": all(sorted(ax) == permitidos for ax in d["A1"].values()) and d["H2"] == "PASS",
            "veredictos": {k: (d[k] if isinstance(d[k], str) else d[k]["veredicto"]) for k in
                           ("H1", "H2", "H3a", "H3b", "H4", "H5a", "H5b", "H5c", "H7")},
            "constantes": a2["constantes"], "constantes_del_proyecto": a2["constantes_por_origen"]["proyecto"],
            "axiomas_en_el_entorno": a2["axiomas_en_el_entorno"],
            "no_permitidos_con_dependientes": no_perm, "dependientes_del_proyecto_de_no_permitidos": del_proyecto,
            "dependientes_de_sorryAx": sorry,
            "cierre_de_los_5": sum(a2["cierre_union_por_origen"].values()),
            "guardian_con_opciones_cutmaincpt": {"GA": cut["GA"]["veredicto"], "GB": cut["GB"]["veredicto"],
                                                 "declaraciones": cut["declaraciones_auditadas"]}}


def nota():
    """Cuenta las afirmaciones de la nota de Alpöge por estado, según las etiquetas de su feature."""
    p = RAIZ / "features" / "alpoge" / "09-lo-que-afirma-alpoge.feature"
    fuentes.append({"ruta": rel(p), "sha256": sha256(p)})
    cuenta = {"cumple": 0, "pendiente": 0, "no-comprobable": 0, "contradice": 0}
    afirmaciones = 0
    for linea in p.read_text(encoding="utf-8").splitlines():
        etiquetas = linea.split()
        if etiquetas and re.fullmatch(r"@A\d+", etiquetas[0]):
            afirmaciones += 1
            for e in etiquetas[1:]:
                if e[1:] in cuenta:
                    cuenta[e[1:]] += 1
    if sum(cuenta.values()) != afirmaciones:
        raise SystemExit(f"{rel(p)}: cada afirmación debe tener un solo estado")
    return {"afirmaciones": afirmaciones, "medidas_y_coinciden": cuenta["cumple"], "pendientes": cuenta["pendiente"],
            "no_comprobables": cuenta["no-comprobable"], "contradichas": cuenta["contradice"],
            "revision": "docs/alpoge/REVISION-remark.md"}


def main():
    salida = {
        "que_es": "Resultados de TC013 a TC016, TC018, TC023, B0, B1 (terminado en B1-b) y TC017 (TC017-c) sobre la prueba en Lean de Alpöge (20-nov-2026) y revisión de su nota",
        "archivo_original": archivo_original(),
        "TC013": tc013(), "TC014": tc014(), "TC015": tc015(), "TC016": tc016(),
        "TC018": tc018(), "TC023": tc023(), "B0": b0(), "B1": b1(), "TC017": tc017(), "nota": nota(),
    }
    salida["fuentes"] = fuentes
    salida["generador"] = generador(__file__)
    escribir_json(DATOS / "alpoge.json", salida)


if __name__ == "__main__":
    main()
