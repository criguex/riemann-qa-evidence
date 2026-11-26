"""Escribe site/datos/alpoge.json para la estación 8 (revisores.html): los resultados de
TC013 a TC016, TC018, TC023 y B0 sobre la prueba en Lean de Alpöge (20-nov-2026), el
estado de B1 y la cuenta de la revisión de su nota.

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
    """B1 todavía no tiene evidencia: se dice «en curso» solo si el índice de features lo dice."""
    if (EV / "B1").exists():
        raise SystemExit("evidence/B1 ya existe: falta enseñarle a generar_alpoge.py a leer sus resultados")
    p = RAIZ / "features" / "README.md"
    texto = "B1 (en curso)"
    if texto not in p.read_text(encoding="utf-8"):
        raise SystemExit(f"no encuentro «{texto}» en {rel(p)}")
    fuentes.append({"ruta": rel(p), "sha256": sha256(p)})
    return {"estado": "en_curso", "cita": {"texto": texto, "fuente": rel(p)}}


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
        "que_es": "Resultados de TC013 a TC016, TC018, TC023 y B0 sobre la prueba en Lean de Alpöge (20-nov-2026), estado de B1 y revisión de su nota",
        "archivo_original": archivo_original(),
        "TC013": tc013(), "TC014": tc014(), "TC015": tc015(), "TC016": tc016(),
        "TC018": tc018(), "TC023": tc023(), "B0": b0(), "B1": b1(), "nota": nota(),
    }
    salida["fuentes"] = fuentes
    salida["generador"] = generador(__file__)
    escribir_json(DATOS / "alpoge.json", salida)


if __name__ == "__main__":
    main()
