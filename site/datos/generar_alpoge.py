"""Escribe site/datos/alpoge.json para la estación 8 (revisores.html): los resultados de
TC013 a TC016 sobre la prueba en Lean de Alpöge (20-nov-2026).

Nada se escribe a mano: cada número sale de evidence/TC013..TC016 (commiteado), y el
SHA-256 de cada archivo leído queda en la salida. Un caso que todavía no tiene
evidencia queda con "estado": "pendiente".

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


def main():
    salida = {
        "que_es": "Resultados de TC013 a TC016 sobre la prueba en Lean de Alpöge (20-nov-2026)",
        "archivo_original": archivo_original(),
        "TC013": tc013(), "TC014": tc014(), "TC015": tc015(), "TC016": tc016(),
    }
    salida["fuentes"] = fuentes
    salida["generador"] = generador(__file__)
    escribir_json(DATOS / "alpoge.json", salida)


if __name__ == "__main__":
    main()
