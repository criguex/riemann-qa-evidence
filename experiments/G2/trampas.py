#!/usr/bin/env python3
"""G2: trampas para el cambio de los chequeos 1 y 2 de verificar.py, sobre COPIAS del repo.

Registro previo: prereg/G2-guardian-listas-ajenas-y-corridas-repetidas.md. Correr desde la raíz, con el árbol limpio:
  python3 -I tools/evidencia.py --id G2 --salida evidence/G2 --prereg prereg/G2-guardian-listas-ajenas-y-corridas-repetidas.md \
     --entrada verificar.py --entrada experiments/G2/trampas.py --entrada experiments/G2/listas-ajenas.tsv \
     --entrada experiments/G2/corridas-repetidas.tsv --resultado evidence/G2/G2.json \
     -- python3 -I experiments/G2/trampas.py --json evidence/G2/G2.json

Cada caso arma una copia del commit actual (git worktree add --detach), aplica la trampa, corre verificar.py
en la copia (código de salida y OK/FALLA de cada chequeo) y además llama a sus chequeos 1 y 2 para contar
problemas y avisos. Las predicciones son las del registro previo, copiadas tal cual; el script solo compara.
Control C2: la raíz de Merkle del árbol real (sin evidence/G2/) es la misma antes y después.
"""
import argparse
import importlib.util
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
REPO = Path(__file__).resolve().parents[2]
DATOS = ("evidence", "experiments", "prereg", "plan-externo")
PROPIO = "evidence/G2/"  # se reemplaza en main() por la carpeta de --json (G2-b dejó ver que fijo fallaba con otro id)

# Predicciones del registro previo (tabla «Casos»). «contiene»: textos que deben aparecer en los problemas.
PRED = {
    "C0": {"exit": 0, "sumas": "OK", "recibos": "OK", "merkle": "OK", "avisos_ajena": 16, "avisos_repetida": 1},
    "T1": {"exit": 1, "sumas": "FALLA", "recibos": "OK", "merkle": "FALLA", "contiene": ["lean/lakefile.toml"]},
    "T2": {"exit": 1, "sumas": "FALLA", "recibos": "OK", "merkle": "FALLA", "falta_partes": 14},
    "T3": {"exit": 1, "sumas": "OK", "recibos": "FALLA", "merkle": "FALLA", "contiene": ["resultados_faltantes"]},
    "T4": {"exit": 1, "sumas": "OK", "recibos": "FALLA", "merkle": "FALLA", "contiene": ["su repetición declarada"]},
    "T5": {"exit": 1, "sumas": "OK", "recibos": "FALLA", "merkle": "FALLA", "contiene": ["TC018.out"]},
    "T6": {"exit": 1, "sumas": "FALLA", "recibos": "OK", "merkle": "FALLA", "contiene": ["no-existe.bin"]},
}


def git(*args):
    r = subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr.strip()}")
    return r.stdout


def cargar(ruta, nombre):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def raiz_real():
    m = cargar(REPO / "tools" / "merkle.py", "merkle_real")  # excluye lo que escribe esta corrida (PROPIO)
    return m.raiz_de_entradas([(h, r) for h, r in m.calcular(REPO, DATOS) if not r.startswith(PROPIO)])


def voltear_bit(d, ruta):
    p = d / ruta
    b = bytearray(p.read_bytes())
    b[len(b) // 2] ^= 0x01
    p.write_bytes(bytes(b))


def agregar_byte(d, ruta):
    # TC018.out está vacío (0 bytes): no hay bit que voltear. Cambio declarado en RESULTADOS (T5).
    p = d / ruta
    p.write_bytes(p.read_bytes() + b"x")


def quitar_linea(d, ruta, empieza):
    p = d / ruta
    lineas = p.read_text(encoding="utf-8").splitlines(keepends=True)
    nuevas = [x for x in lineas if not x.startswith(empieza)]
    if len(nuevas) != len(lineas) - 1:
        raise RuntimeError(f"{empieza!r} no está una sola vez en {ruta}")
    p.write_text("".join(nuevas), encoding="utf-8")


CASOS = [
    ("C0", None, "control: el commit tal cual"),
    ("T1", lambda d: voltear_bit(d, "experiments/TC018/entradas-alpoge/lakefile.toml"), "un bit en entradas-alpoge/lakefile.toml"),
    ("T2", lambda d: quitar_linea(d, "experiments/G2/listas-ajenas.tsv", "experiments/TC013/tamnd/parts.sha256"), "quitar parts.sha256 del registro de listas ajenas"),
    ("T3", lambda d: quitar_linea(d, "experiments/G2/corridas-repetidas.tsv", "evidence/TC018/TC018.run.json"), "quitar TC018 del registro de corridas repetidas"),
    ("T4", lambda d: (d / "evidence/TC018-b/TC018-b.run.json").unlink(), "borrar el recibo de TC018-b"),
    ("T5", lambda d: agregar_byte(d, "evidence/TC018/TC018.out"), "un byte agregado a la salida (vacía) de la corrida fallida de TC018"),
    ("T6", lambda d: (d / "experiments/G2/trampa.sha256").write_text("0" * 64 + "  no-existe.bin\n", encoding="utf-8"), "lista nueva sin registrar con un archivo ausente"),
]


def correr_caso(cid, trampa, commit):
    with tempfile.TemporaryDirectory(prefix=f"g2-{cid}-") as tmp:
        d = Path(tmp) / "copia"
        git("worktree", "add", "--detach", "--quiet", str(d), commit)
        try:
            if trampa:
                trampa(d)
            r = subprocess.run([sys.executable, "-I", "verificar.py"], cwd=d, capture_output=True, text=True)
            estados = {}
            for m in re.finditer(r"(\d)/6\s+\[(OK|FALLA)\]", r.stdout):
                estados[int(m.group(1))] = m.group(2)
            v = cargar(d / "verificar.py", f"verificar_{cid}")
            s_ok, s_det, _, s_av = v.chequeo_sumas()
            r_ok, r_det, _, r_av = v.chequeo_recibos()
        finally:
            git("worktree", "remove", "--force", str(d))
    return {"exit": r.returncode, "sumas": estados.get(1), "recibos": estados.get(2), "merkle": estados.get(3),
            "otros": {k: estados.get(k) for k in (4, 5, 6)},
            "sumas_detalle": s_det, "recibos_detalle": r_det if not r_ok else "",
            "avisos_ajena": sum("lista ajena" in a for a in s_av),
            "avisos_repetida": sum("corrida repetida" in a for a in r_av)}


def comparar(cid, obs):
    p = PRED[cid]
    fallas = []
    for k in ("exit", "sumas", "recibos", "merkle", "avisos_ajena", "avisos_repetida"):
        if k in p and obs.get(k) != p[k]:
            fallas.append(f"{k}: predicho {p[k]}, observado {obs.get(k)}")
    texto = obs["sumas_detalle"] + "\n" + obs["recibos_detalle"]
    for c in p.get("contiene", []):
        if c not in texto:
            fallas.append(f"no aparece {c!r} en los problemas")
    if "falta_partes" in p:
        n = len(re.findall(r"falta: lean\.tar\.gz\.part\d\d", texto))
        if n != p["falta_partes"]:
            fallas.append(f"falta_partes: predicho {p['falta_partes']}, observado {n}")
    if any(v != "OK" for v in obs["otros"].values()):
        fallas.append(f"chequeos 4 a 6: {obs['otros']}")
    return fallas


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", required=True)
    a = ap.parse_args()
    if git("status", "--porcelain", "--untracked-files=no").strip():
        sys.exit("el árbol tiene cambios sin commitear: commitéalos antes de correr las trampas")
    global PROPIO
    PROPIO = Path(a.json).resolve().parent.relative_to(REPO).as_posix() + "/"
    commit = git("rev-parse", "HEAD").strip()
    antes = raiz_real()
    salida = {"commit": commit, "python": sys.version.split()[0], "casos": {}}
    for cid, trampa, que in CASOS:
        obs = correr_caso(cid, trampa, commit)
        fallas = comparar(cid, obs)
        salida["casos"][cid] = {"trampa": que, "prediccion": PRED[cid], "observado": obs, "coincide": not fallas, "diferencias": fallas}
        print(cid, "coincide" if not fallas else f"NO coincide: {fallas}", flush=True)
    despues = raiz_real()
    salida["C2_raiz_real"] = {"antes": antes, "despues": despues, "igual": antes == despues}
    print("C2 raíz real igual:", antes == despues, flush=True)
    Path(a.json).parent.mkdir(parents=True, exist_ok=True)
    Path(a.json).write_text(json.dumps(salida, ensure_ascii=False, indent=1), encoding="utf-8")
    ok = all(c["coincide"] for c in salida["casos"].values()) and antes == despues
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
