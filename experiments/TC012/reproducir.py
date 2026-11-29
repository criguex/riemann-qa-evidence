#!/usr/bin/env python3
"""TC012: la misma huella de verificar.py con otros intérpretes y entornos, y mutantes del verificador.

Registro previo: prereg/TC012-reproducibilidad.md. Correr desde la raíz del repo, con el árbol limpio:
  python -I tools/evidencia.py --id TC012 --salida evidence/TC012 --prereg prereg/TC012-reproducibilidad.md \
     --entrada verificar.py --entrada tools/merkle.py --entrada experiments/TC012/reproducir.py \
     --resultado evidence/TC012/TC012.json -- python -I experiments/TC012/reproducir.py \
     --python py313=/ruta/python --python py312=/ruta/python --python py39=/ruta/python --json evidence/TC012/TC012.json

Cada corrida se hace sobre una exportación (git archive) del commit actual, en un directorio temporal:
las corridas no se contaminan unas a otras con los archivos de evidencia que se van agregando.
"""
import argparse
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
REPO = Path(__file__).resolve().parents[2]


def git(*a):
    return subprocess.run(["git", *a], cwd=REPO, capture_output=True, check=True).stdout


def exportar(commit, destino):
    destino.mkdir(parents=True)
    datos = git("archive", "--format=tar", commit)
    with tarfile.open(fileobj=io.BytesIO(datos), mode="r:") as t:
        t.extractall(destino, filter="data")


def correr(py, carpeta, extra_env):
    env = {k: os.environ[k] for k in ("PATH", "HOME") if k in os.environ}
    env.update(extra_env)
    p = subprocess.run([py, "verificar.py"], cwd=str(carpeta), env=env, capture_output=True, text=True, encoding="utf-8")
    sal = p.stdout + p.stderr
    huella = re.search(r"^Huella: ([0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4})", sal, re.M)
    version = re.search(r"Versión de los datos: ([0-9a-f]{12})", sal)
    chequeos = re.findall(r"\[(OK|FALLA)\]\s+(.+?)\s+\(", sal)
    return {"exit": p.returncode, "huella": huella.group(1) if huella else None,
            "version_datos": version.group(1) if version else None,
            "chequeos": [f"{e} {n}" for e, n in chequeos]}


def comparar(huellas):
    """REPRODUCIBLE si hay al menos dos huellas, todas presentes e iguales; si no, DIVERGE."""
    if len(huellas) < 2 or None in huellas:
        return "DIVERGE"
    return "REPRODUCIBLE" if len(set(huellas)) == 1 else "DIVERGE"


MUTANTES = [
    ("M1", "+ platform.python_version()", "KILLED", "interprete"),
    ("M2", "+ str(__import__('time').time_ns())", "KILLED", "repeticion"),
    ("M3", None, "KILLED", "semilla"),
    ("M4", "+ str(ROOT)", "KILLED", "ruta"),
    ("M5", "+ platform.system()", "SURVIVED", "ninguno"),
]
MARCA = '    texto = "|".join(partes)  # huella:unir'


def mutar(carpeta, nombre, adicion):
    p = Path(carpeta) / "verificar.py"
    t = p.read_text(encoding="utf-8")
    if t.count(MARCA) != 1:
        raise SystemExit("no encuentro la línea marcada de verificar.py: el mutante no se pudo aplicar")
    nuevo = MARCA.replace('"|".join(partes)', '"|".join(list(set(partes)))') if adicion is None else \
        MARCA.replace('"|".join(partes)', '"|".join(partes) ' + adicion)
    p.write_text(t.replace(MARCA, nuevo), encoding="utf-8")


def rejilla(pys, carpeta, carpeta_ruta):
    """Lista de (nombre, eje, intérprete, carpeta, env). Semilla de hash fija salvo en el eje 'semilla'."""
    base = {"PYTHONHASHSEED": "0"}
    py13 = pys[0][1]
    r = [(f"{n}", "interprete", p, carpeta, dict(base)) for n, p in pys]
    r.append(("repeticion", "repeticion", py13, carpeta, dict(base)))
    r.append(("TZ-Tokyo-LC_ALL-C", "entorno", py13, carpeta, dict(base, TZ="Asia/Tokyo", LC_ALL="C")))
    r.append(("semilla-1", "semilla", py13, carpeta, {"PYTHONHASHSEED": "1"}))
    r.append(("semilla-random-a", "semilla", py13, carpeta, {"PYTHONHASHSEED": "random"}))
    r.append(("semilla-random-b", "semilla", py13, carpeta, {"PYTHONHASHSEED": "random"}))
    r.append(("ruta-con-espacios-y-ñ", "ruta", py13, carpeta_ruta, dict(base)))
    return r


def ejecutar_rejilla(pys, carpeta, carpeta_ruta):
    out = []
    for nombre, eje, py, c, env in rejilla(pys, carpeta, carpeta_ruta):
        r = correr(py, c, env)
        r.update({"nombre": nombre, "eje": eje, "python": nombre if eje == "interprete" else pys[0][0], "env": env})
        out.append(r)
        print(f"  {nombre:28s} exit={r['exit']} huella={r['huella']} datos={r['version_datos']}", flush=True)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--python", action="append", default=[], help="nombre=ruta del intérprete (el primero es el de base)")
    ap.add_argument("--json", required=True)
    a = ap.parse_args()
    pys = [tuple(x.split("=", 1)) for x in a.python]
    commit = git("rev-parse", "HEAD").decode().strip()
    informe = {"prueba": "TC012", "commit_exportado": commit, "python_del_script": sys.version.split()[0]}
    tmp = Path(tempfile.mkdtemp(prefix="tc012-"))
    try:
        informe["interpretes"] = {}
        for n, p in pys:
            v = subprocess.run([p, "-c", "import sys;print(sys.version.replace(chr(10),' '))"], capture_output=True, text=True).stdout.strip()
            informe["interpretes"][n] = {"ruta": p, "version": v}
        print("commit exportado:", commit, flush=True)
        base = tmp / "base"; exportar(commit, base)
        ruta_ene = tmp / "carpeta con espacios y ñ" / "repo"; ruta_ene.parent.mkdir(); shutil.copytree(base, ruta_ene)
        print("rejilla del verificador real:", flush=True)
        corridas = ejecutar_rejilla(pys, base, ruta_ene)
        informe["corridas"] = corridas
        hu = lambda ejes: [c["huella"] for c in corridas if c["eje"] in ejes]
        todas_ok = all(c["exit"] == 0 and all(x.startswith("OK") for x in c["chequeos"]) and len(c["chequeos"]) == 6 for c in corridas)
        informe["H1"] = {"veredicto": comparar(hu(("interprete", "repeticion"))), "todos_los_chequeos_OK": todas_ok,
                         "huellas": sorted(set(hu(("interprete", "repeticion")))), "interpretes": [n for n, _ in pys]}
        informe["H2"] = {"veredicto": comparar(hu(("interprete", "repeticion", "entorno", "semilla", "ruta"))),
                         "huellas": sorted(set(hu(("interprete", "repeticion", "entorno", "semilla", "ruta"))))}
        h_base = corridas[0]["huella"]
        # controles
        c1d = tmp / "c1"; shutil.copytree(base, c1d)
        p = c1d / "evidence/C/M3.json"; b = bytearray(p.read_bytes()); b[len(b) // 2] ^= 1; p.write_bytes(bytes(b))
        r1 = correr(pys[0][1], c1d, {"PYTHONHASHSEED": "0"})
        c2d = tmp / "c2"; shutil.copytree(base, c2d)
        for actual, _s, archivos in os.walk(c2d):
            for f in archivos:
                os.utime(os.path.join(actual, f), (1_000_000_000, 1_000_000_000))
        r2 = correr(pys[0][1], c2d, {"PYTHONHASHSEED": "0"})
        versiones = [v["version"] for v in informe["interpretes"].values()]
        informe["controles"] = {
            "C1_sensibilidad": {"huella_cambia": r1["huella"] != h_base, "recibos_FALLA": any(x.startswith("FALLA Recibos") for x in r1["chequeos"]),
                                "huella": r1["huella"], "exit": r1["exit"]},
            "C2_fecha_no_cambia_la_huella": {"misma_huella": r2["huella"] == h_base, "huella": r2["huella"]},
            "C3_comparador": {"iguales": comparar(["AAAA-BBBB-CCCC", "AAAA-BBBB-CCCC"]), "distintas": comparar(["AAAA-BBBB-CCCC", "AAAA-BBBB-CCCD"])},
            "C4_interpretes_distintos": {"versiones": versiones, "todas_distintas": len(set(versiones)) == len(versiones)},
        }
        c = informe["controles"]
        informe["controles_responden"] = (c["C1_sensibilidad"]["huella_cambia"] and c["C1_sensibilidad"]["recibos_FALLA"]
                                          and c["C2_fecha_no_cambia_la_huella"]["misma_huella"]
                                          and c["C3_comparador"]["iguales"] == "REPRODUCIBLE" and c["C3_comparador"]["distintas"] == "DIVERGE"
                                          and c["C4_interpretes_distintos"]["todas_distintas"])
        print("controles responden:", informe["controles_responden"], flush=True)
        # mutantes del verificador
        informe["mutantes"] = {}
        if informe["controles_responden"] and informe["H1"]["veredicto"] == "REPRODUCIBLE":
            for nombre, adicion, pred, eje_pred in MUTANTES:
                md = tmp / nombre; shutil.copytree(base, md); mutar(md, nombre, adicion)
                mr = tmp / (nombre + "-ruta") / "carpeta con espacios y ñ"; mr.parent.mkdir(); shutil.copytree(md, mr)
                print(nombre + ":", flush=True)
                cm = ejecutar_rejilla(pys, md, mr)
                base_m = cm[0]["huella"]
                ejes_que_divergen = sorted({x["eje"] for x in cm if x["huella"] != base_m})
                sin_semillas = [x["huella"] for x in cm if x["eje"] != "semilla"]
                informe["mutantes"][nombre] = {
                    "prediccion": pred, "eje_predicho": eje_pred,
                    "veredicto": "KILLED" if comparar([x["huella"] for x in cm]) == "DIVERGE" else "SURVIVED",
                    "ejes_que_divergen_de_la_base": ejes_que_divergen,
                    "mata_sin_variar_la_semilla": comparar(sin_semillas) == "DIVERGE",
                    "huellas_distintas": len(set(x["huella"] for x in cm)),
                    "huella_distinta_de_la_real": base_m != h_base,
                }
                informe["mutantes"][nombre]["veredicto_coincide"] = informe["mutantes"][nombre]["veredicto"] == pred
                print("  ->", informe["mutantes"][nombre]["veredicto"], "(predicho", pred + ")", "ejes:", ejes_que_divergen, flush=True)
                shutil.rmtree(md); shutil.rmtree(mr.parent)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    Path(a.json).write_text(json.dumps(informe, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("H1:", informe["H1"]["veredicto"], "| H2:", informe["H2"]["veredicto"], "| controles:", informe["controles_responden"])
    return 0 if informe["controles_responden"] else 3


if __name__ == "__main__":
    sys.exit(main())
