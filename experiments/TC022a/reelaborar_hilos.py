"""TC022a-y (exploratoria): copia de reelaborar.py (TC022a-x) que además fija LEAN_NUM_THREADS con --hilos.

TC022a-x: vuelve a elaborar con `lean` unos módulos de Mathlib, varias veces, y compara las salidas.

Uso:  python3 -I reelaborar_hilos.py <copia A> <copia B> <carpeta temporal> --json <salida.json> --hilos N [--reps 1] [--modulo M ...]

Para cada módulo M corre, desde la copia B y con `lake env`, el mismo comando que usa Lake:
  lean <B>/.lake/packages/mathlib/M.lean -o T/M.olean -i T/M.ilean -c T/M.c --setup <B>/…/ir/M.setup.json --json
con la salida en una carpeta temporal (B no se toca). Hashea .olean, .olean.server, .olean.private, .ilean, .c, .ir
de cada repetición y los compara con los de A (caché) y B (build). Sale con 0 si todos los `lean` terminaron con 0.
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

EXTS = ("olean", "olean.server", "olean.private", "ilean", "c", "ir")


def sha(p):
    p = Path(p)
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None


def artefactos(copia, m):
    b = Path(copia) / ".lake/packages/mathlib/.lake/build"
    out = {}
    for e in EXTS:
        sub = "ir" if e in ("c",) else "lib/lean"
        out[e] = sha(b / sub / f"{m}.{e}")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("a"); ap.add_argument("b"); ap.add_argument("tmp")
    ap.add_argument("--json", required=True)
    ap.add_argument("--reps", type=int, default=3)
    ap.add_argument("--modulo", action="append", required=True)
    ap.add_argument("--hilos", required=True)
    x = ap.parse_args()
    a, b, tmp = Path(x.a), Path(x.b), Path(x.tmp)
    env = {k: os.environ[k] for k in ("HOME", "PATH", "USER") if k in os.environ}
    env.update(LANG="en_US.UTF-8", LAKE_NO_CACHE="1", LAKE_CACHE_DIR="", LAKE_ARTIFACT_CACHE="false",
               XDG_CACHE_HOME=str(b.parent / "xdg-B"), LEAN_NUM_THREADS=str(x.hilos))
    res, ok = {}, True
    for m in x.modulo:
        fila = {"A": artefactos(a, m), "B": artefactos(b, m), "reps": []}
        for r in range(1, x.reps + 1):
            t = tmp / f"r{r}"
            if t.exists():
                shutil.rmtree(t)
            t.mkdir(parents=True)
            src = b / ".lake/packages/mathlib" / f"{m}.lean"
            setup = b / ".lake/packages/mathlib/.lake/build/ir" / f"{m}.setup.json"
            cmd = ["lake", "env", "lean", str(src), "-o", str(t / "M.olean"), "-i", str(t / "M.ilean"),
                   "-c", str(t / "M.c"), "--setup", str(setup), "--json"]
            t0 = time.time()
            p = subprocess.run(cmd, cwd=b, env=env, capture_output=True, text=True)
            seg = round(time.time() - t0, 1)
            ok &= p.returncode == 0
            h = {e: sha(t / f"M.{e}") for e in EXTS}
            fila["reps"].append({"codigo": p.returncode, "segundos": seg, "hashes": h})
            shutil.rmtree(t)
            print(f"hilos={x.hilos} {m} r{r}: código {p.returncode}, {seg} s, " + " ".join(
                f"{e}={'=A' if h[e] == fila['A'][e] else ''}{'=B' if h[e] == fila['B'][e] else ''}{'' if h[e] in (fila['A'][e], fila['B'][e]) else (h[e] or '-')[:10]}"
                for e in EXTS), flush=True)
        distintos = {}
        for e in EXTS:
            vals = [fila["A"][e], fila["B"][e]] + [r["hashes"][e] for r in fila["reps"]]
            distintos[e] = len(set(v for v in vals if v))
        fila["valores_distintos_por_ext"] = distintos
        res[m] = fila
        print(f"{m}: valores distintos entre A, B y {x.reps} repeticiones: {distintos}", flush=True)
    Path(x.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
