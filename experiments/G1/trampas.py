#!/usr/bin/env python3
"""G1: trampas para el cambio del chequeo 2 de verificar.py (recibos), sobre COPIAS del repo.

Registro previo: prereg/G1-guardian-recibos.md. Correr desde la raíz del repo, con el árbol limpio:
  python -I tools/evidencia.py --id G1 --salida evidence/G1 --prereg prereg/G1-guardian-recibos.md \
     --entrada verificar.py --entrada tools/merkle.py --entrada experiments/G1/trampas.py \
     --resultado evidence/G1/G1.json -- python -I experiments/G1/trampas.py --json evidence/G1/G1.json

Cada caso arma una copia del commit actual en un directorio temporal:
  con git: un worktree (git worktree add --detach), que ve todo el historial del repo;
  sin git: una exportación (git archive), sin carpeta .git, como un ZIP bajado de GitHub.
Aplica la trampa en la copia, corre verificar.py ahí y guarda: código de salida, OK/FALLA de cada
chequeo, problemas y avisos del chequeo 2 por tipo, y la huella. Las predicciones de abajo son las
del registro previo, copiadas tal cual; el script solo compara. Los archivos reales no se tocan: se
comprueba con la raíz de Merkle del árbol real antes y después (control C2).
"""
import argparse
import collections
import importlib.util
import io
import json
import platform
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
REPO = Path(__file__).resolve().parents[2]
DATOS = ("evidence", "experiments", "prereg", "plan-externo")
PROPIO = "evidence/G1/"  # lo que escribe esta misma corrida: no cuenta para el control C2
CHEQUEOS = ["sumas", "recibos", "merkle", "sigma", "robin", "lehmer"]
TODOS_OK = {c: "OK" for c in CHEQUEOS}
AVISOS_BASE = {"no_versionado": 42, "en_git": 4, "codigo_fuera": 2, "sin_commit": 11, "falta_fuera": 8}


def con(**cambios):
    d = dict(TODOS_OK)
    d.update(cambios)
    return d


# Predicciones del registro previo (prereg/G1-guardian-recibos.md, tabla «Casos»).
# «nombran»: cuántas líneas de problemas contienen cada texto; toda línea debe contener alguno.
SIN_GIT = "no se pudo buscar en git"
PREDICCIONES = {
    "C0": {"exit": 0, "chequeos": TODOS_OK, "problemas": 0, "nombran": {}, "avisos": AVISOS_BASE},
    "C1": {"exit": 1, "chequeos": con(recibos="FALLA"), "problemas": 4,
           "nombran": {"experiments/TC009/tc009.py": 4, SIN_GIT: 4}, "avisos": dict(AVISOS_BASE, en_git=0)},
    "M1": {"exit": 1, "chequeos": con(recibos="FALLA", merkle="FALLA"), "problemas": 3,
           "nombran": {"evidence/TC006/tc006.json": 3}},
    "M2": {"exit": 1, "chequeos": con(recibos="FALLA", merkle="FALLA"), "problemas": 2,
           "nombran": {"evidence/TC009/primos_1024.txt": 2}},
    "M3": {"exit": 1, "chequeos": con(recibos="FALLA", merkle="FALLA"), "problemas": 6,
           "nombran": {"experiments/TC009/tc009.py": 4, "experiments/TC010/tc010.py": 2, SIN_GIT: 6}},
    "M4": {"exit": 1, "chequeos": con(merkle="FALLA"), "problemas": 0, "nombran": {},
           "avisos": dict(AVISOS_BASE, en_git=6)},
    "M5": {"exit": 1, "chequeos": con(recibos="FALLA", merkle="FALLA"), "problemas": 3,
           "nombran": {"falta experiments/TC003D/datos/zeros6.gz": 3}, "avisos": dict(AVISOS_BASE, no_versionado=39)},
    "M6": {"exit": 1, "chequeos": con(recibos="FALLA", merkle="FALLA"), "error": "no sabe leer esta regla de .gitignore"},
    "M7": {"exit": 1, "chequeos": con(recibos="FALLA", merkle="FALLA"), "problemas": 2,
           "nombran": {"falta experiments/TC010/tc010.py": 2}},
}


def git(*args, binario=False):
    r = subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=not binario)
    if r.returncode != 0:
        err = r.stderr if not binario else r.stderr.decode("utf-8", "replace")
        raise RuntimeError(f"git {' '.join(args)}: {err.strip()}")
    return r.stdout


def cargar(ruta, nombre):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def raiz_real():
    m = cargar(REPO / "tools" / "merkle.py", "merkle_real")
    return m.raiz_de_entradas([(h, r) for h, r in m.calcular(REPO, DATOS) if not r.startswith(PROPIO)])


# ---------- copias ----------

def copia_con_git(destino, commit):
    git("worktree", "add", "--detach", "--quiet", str(destino), commit)


def copia_sin_git(destino, commit):
    tar = git("archive", "--format=tar", commit, binario=True)
    destino.mkdir(parents=True)
    with tarfile.open(fileobj=io.BytesIO(tar)) as t:
        if sys.version_info >= (3, 12):
            t.extractall(destino, filter="data")
        else:
            t.extractall(destino)


def quitar_copia(destino, tipo):
    if tipo == "git":
        git("worktree", "remove", "--force", str(destino))
    else:
        shutil.rmtree(destino)


# ---------- trampas ----------

def voltear_bit(d, ruta):
    p = d / ruta
    b = bytearray(p.read_bytes())
    b[len(b) // 2] ^= 0x01
    p.write_bytes(bytes(b))


def quitar_regla(d, ruta, regla):
    p = d / ruta
    lineas = p.read_bytes().split(b"\n")
    nuevas = [x for x in lineas if x.strip() != regla.encode()]
    if len(nuevas) != len(lineas) - 1:
        raise RuntimeError(f"la regla {regla!r} no está una sola vez en {ruta}")
    p.write_bytes(b"\n".join(nuevas))


def agregar_regla(d, ruta, regla):
    p = d / ruta
    t = p.read_bytes()
    p.write_bytes(t + (b"" if t.endswith(b"\n") else b"\n") + regla.encode() + b"\n")


CASOS = [
    ("C0", "git", None, "línea base: el commit de la corrida, con historial"),
    ("C1", "sin_git", None, "línea base sin git: exportación del mismo commit, como un ZIP de GitHub"),
    ("M1", "git", lambda d: voltear_bit(d, "evidence/TC006/tc006.json"),
     "un bit volteado en evidence/TC006/tc006.json (resultado de TC006, entrada de TC008 y TC008-M1)"),
    ("M2", "git", lambda d: voltear_bit(d, "evidence/TC009/primos_1024.txt"),
     "un bit volteado en evidence/TC009/primos_1024.txt (git tiene la versión que leyó TC009-c, pero es evidencia)"),
    ("M3", "sin_git", lambda d: voltear_bit(d, "experiments/TC010/tc010.py"),
     "un bit volteado en experiments/TC010/tc010.py, en la copia sin git"),
    ("M4", "git", lambda d: voltear_bit(d, "experiments/TC010/tc010.py"),
     "el mismo bit volteado en experiments/TC010/tc010.py, en la copia con git"),
    ("M5", "git", lambda d: quitar_regla(d, "experiments/TC003D/.gitignore", "datos/"),
     "se borra la regla «datos/» de experiments/TC003D/.gitignore"),
    ("M6", "git", lambda d: agregar_regla(d, "evidence/TC003/.gitignore", "!zeros6.gz"),
     "se agrega «!zeros6.gz» (negación, que verificar.py no lee) a evidence/TC003/.gitignore"),
    ("M7", "git", lambda d: (d / "experiments/TC010/tc010.py").unlink(),
     "se borra experiments/TC010/tc010.py (código versionado; git sí lo tiene)"),
]


# ---------- observar ----------

def tipo_aviso(a):
    if "no se versiona por diseño" in a:
        return "no_versionado"
    if "está en git, commit" in a:
        return "en_git"
    if "cambios sin commit" in a:
        return "sin_commit"
    if "código fuera de los datos" in a:
        return "codigo_fuera"
    if ": falta /" in a:
        return "falta_fuera"
    return "otro"


def leer_informe(ruta):
    estados, huella = [], None
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\[(OK|FALLA)\] ", linea)
        if m:
            estados.append(m.group(1))
        elif linea.startswith("huella: "):
            huella = linea.split(": ", 1)[1].strip()
    return dict(zip(CHEQUEOS, estados)), huella


def chequeo2(d, cid):
    """Corre chequeo_recibos() de la copia en este proceso, para tener todos los avisos."""
    mod = cargar(d / "verificar.py", f"verificar_{cid}")
    try:
        ok, detalle, valor, avisos = mod.chequeo_recibos()
    except Exception as exc:  # la regla ilegible de M6 termina aquí, igual que en verificar.py
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
    m = re.search(r"; (\d+) problemas:", detalle)
    lineas = detalle.splitlines()
    return {"ok": ok, "valor": valor, "problemas": int(m.group(1)) if m else 0, "detalle": lineas[0],
            "lineas_de_problemas": lineas[1:],
            "avisos": dict(collections.Counter(tipo_aviso(a) for a in avisos)),
            "avisos_en_git": [a for a in avisos if tipo_aviso(a) == "en_git"]}


def comparar(pred, obs):
    fallas = []
    if obs["exit"] != pred["exit"]:
        fallas.append(f"exit {obs['exit']} (se predijo {pred['exit']})")
    if obs["chequeos"] != pred["chequeos"]:
        fallas.append(f"chequeos {obs['chequeos']} (se predijo {pred['chequeos']})")
    c2 = obs["chequeo2"]
    if "error" in pred:
        if pred["error"] not in c2.get("error", ""):
            fallas.append(f"se predijo el error «{pred['error']}»; se vio {c2.get('error') or 'ningún error'}")
        return fallas
    if "error" in c2:
        return fallas + [f"error inesperado: {c2['error']}"]
    if c2["problemas"] != pred["problemas"]:
        fallas.append(f"{c2['problemas']} problemas (se predijeron {pred['problemas']})")
    lineas = c2["lineas_de_problemas"]
    cuentas = {texto: sum(texto in x for x in lineas) for texto in pred["nombran"]}
    if cuentas != pred["nombran"]:
        fallas.append(f"líneas por texto {cuentas} (se predijo {pred['nombran']})")
    sueltas = [x for x in lineas if not any(texto in x for texto in pred["nombran"])]
    if sueltas:
        fallas.append(f"problemas que no nombran lo predicho: {sueltas[:3]}")
    if "avisos" in pred:
        vistos = {k: c2["avisos"].get(k, 0) for k in pred["avisos"]}
        if vistos != pred["avisos"] or c2["avisos"].get("otro"):
            fallas.append(f"avisos {c2['avisos']} (se predijo {pred['avisos']})")
    return fallas


def correr_caso(tmp, commit, caso):
    cid, tipo, trampa, que = caso
    d = tmp / cid
    (copia_con_git if tipo == "git" else copia_sin_git)(d, commit)
    try:
        if trampa:
            trampa(d)
        informe = tmp / f"{cid}.informe.txt"
        p = subprocess.run([sys.executable, "-I", "verificar.py", "--informe", str(informe)], cwd=str(d),
                           capture_output=True, text=True, encoding="utf-8")
        chequeos, huella = leer_informe(informe)
        obs = {"exit": p.returncode, "chequeos": chequeos, "huella": huella, "chequeo2": chequeo2(d, cid)}
    finally:
        quitar_copia(d, tipo)
    fallas = comparar(PREDICCIONES[cid], obs)
    return {"id": cid, "copia": tipo, "trampa": que, "prediccion": PREDICCIONES[cid], "observado": obs,
            "coincide": not fallas, "diferencias": fallas}


# ---------- control C3: el lector de .gitignore contra git ----------

PRUEBAS_C3 = [
    "experiments/TC006/pi/target/release/pi", "experiments/TC006/target", "evidence/TC003/zeros6.gz",
    "evidence/TC003C/zeros6.gz", "evidence/TC003/sub/zeros6.gz", "experiments/TC003D/datos",
    "experiments/TC003D/x/salidas/y.gz", "experiments/TC010/tc010.py",
]


def control_c3():
    v = cargar(REPO / "verificar.py", "verificar_c3")
    reglas = v.reglas_no_versionado()
    rutas = set(PRUEBAS_C3)
    for rc in REPO.glob("evidence/**/*.run.json"):
        d = json.loads(rc.read_text(encoding="utf-8"))
        rutas |= {(rc.parent / n).relative_to(REPO).as_posix() for n in d.get("salidas", {})}
        for grupo in ("entradas", "resultados"):
            rutas |= {n for n in d.get(grupo, {}) if Path(n).parts[0] in DATOS}
    rutas = sorted(rutas)
    diferencias, ignoradas = [], 0
    for r in rutas:
        nuestro = v.no_versionado(r, reglas) is not None
        p = subprocess.run(["git", "-C", str(REPO), "check-ignore", "-q", "--no-index", r], capture_output=True)
        if p.returncode not in (0, 1):
            raise RuntimeError(f"git check-ignore falló con {r}: {p.stderr!r}")
        de_git = p.returncode == 0
        ignoradas += de_git
        if nuestro != de_git:
            diferencias.append({"ruta": r, "verificar": nuestro, "git": de_git})
    return {"rutas": len(rutas), "ignoradas_segun_git": ignoradas, "diferencias": diferencias, "responde": not diferencias}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", required=True)
    a = ap.parse_args()
    commit = git("rev-parse", "HEAD").strip()
    if git("status", "--porcelain", "--untracked-files=no").strip():
        raise SystemExit("hay cambios sin commit en archivos versionados: commitéalos antes de correr")
    antes = raiz_real()
    tmp = Path(tempfile.mkdtemp(prefix="g1-"))
    try:
        casos = [correr_caso(tmp, commit, c) for c in CASOS]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
        git("worktree", "prune")
    despues = raiz_real()
    c3 = control_c3()
    salida = {
        "id": "G1", "commit": commit, "python": platform.python_version(),
        "git": subprocess.run(["git", "--version"], capture_output=True, text=True).stdout.strip(),
        "casos": casos,
        "controles": {
            "C2_arbol_real_intacto": {"raiz_antes": antes, "raiz_despues": despues, "responde": antes == despues},
            "C3_lector_gitignore_contra_git": c3,
        },
    }
    Path(a.json).write_text(json.dumps(salida, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for c in casos:
        print(f"{c['id']}: exit {c['observado']['exit']}, chequeos {c['observado']['chequeos']}, "
              f"{'coincide' if c['coincide'] else 'NO coincide: ' + '; '.join(c['diferencias'])}")
    print(f"C2 árbol real intacto: {antes == despues}   C3 lector contra git: {c3['rutas']} rutas, "
          f"{len(c3['diferencias'])} diferencias")
    return 0 if (antes == despues and c3["responde"]) else 3


if __name__ == "__main__":
    sys.exit(main())
