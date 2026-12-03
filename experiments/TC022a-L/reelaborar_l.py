"""TC022a-L: vuelve a elaborar con Lake, en Linux, unos módulos de Mathlib sobre la caché oficial, y hashea todo.

Uso:  python3 -I reelaborar_l.py <proyecto> <carpeta de copias> --json <salida.json> --logs <carpeta> [--reps 2]
          --modulo Mathlib/X/Y [--modulo ...]

Para cada módulo M (en el orden dado), con los artefactos de M que bajó `lake exe cache get`:
  1. hashea (SHA-256) todos los archivos `lib/lean/M.*` e `ir/M.*` de la caché y los copia a <copias>/cache/M/;
     lee el `depHash` de `M.trace` (el hash de las entradas que calculó Lake en el CI de Mathlib);
  2. en cada repetición r: borra todos los `lib/lean/M.*` e `ir/M.*`, corre
       env -i HOME PATH LANG=C.UTF-8 USER XDG_CACHE_HOME LEAN_NUM_THREADS=2 LAKE_ARTIFACT_CACHE=false \
         lake build -v Mathlib.X.Y          (desde <proyecto>, sin --no-cache)
     guarda el log entero en <logs>/<M>_r<r>.log.gz, cuenta las líneas «Built» y «Replayed», copia las salidas
     a <copias>/r<r>/M/ y las hashea; comprueba que solo se compiló M y que sus salidas son posteriores al borrado;
  3. al final, vuelve a poner los archivos de la caché (para que los módulos siguientes lean la caché) y lo comprueba.
Sale con 0 si todos los `lake build` terminaron con 0, cada uno compiló exactamente M y la caché quedó restaurada.
No compara con la Mac mini: eso lo hace comparar_l.py.
"""
import argparse
import gzip
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

EXTS = ("olean", "olean.server", "olean.private", "ilean", "c", "ir")  # las de TC022a-x


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def archivos(build, m):
    """Todos los archivos de M en la carpeta de build: lib/lean/M.* e ir/M.* (no entra en la carpeta M/)."""
    out = []
    for sub in ("lib/lean", "ir"):
        d = build / sub / Path(m).parent
        if d.is_dir():
            out += sorted(p for p in d.glob(Path(m).name + ".*") if p.is_file())
    return out


def clave(build, p):
    return p.relative_to(build).as_posix()


def por_ext(build, m, hashes):
    """{ext: sha} para las 6 extensiones de TC022a-x (.c en ir/, lo demás en lib/lean/)."""
    out = {}
    for e in EXTS:
        sub = "ir" if e == "c" else "lib/lean"
        out[e] = hashes.get(f"{sub}/{m}.{e}")
    return out


def dep_hash(build, m):
    t = build / "lib/lean" / f"{m}.trace"
    try:
        return json.loads(t.read_text(encoding="utf-8")).get("depHash")
    except (OSError, ValueError):
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("proyecto"); ap.add_argument("copias")
    ap.add_argument("--json", required=True); ap.add_argument("--logs", required=True)
    ap.add_argument("--reps", type=int, default=2)
    ap.add_argument("--modulo", action="append", required=True)
    x = ap.parse_args()
    proy, copias, logs = Path(x.proyecto), Path(x.copias), Path(x.logs)
    build = proy / ".lake/packages/mathlib/.lake/build"
    logs.mkdir(parents=True, exist_ok=True)
    env = {k: os.environ[k] for k in ("HOME", "PATH", "USER") if k in os.environ}
    env.update(LANG="C.UTF-8", XDG_CACHE_HOME=str(proy.parent / "xdg"), LEAN_NUM_THREADS="2",
               LAKE_ARTIFACT_CACHE="false")
    print("entorno de lake: " + " ".join(f"{k}={v}" for k, v in sorted(env.items())), flush=True)
    res, ok = {}, True
    for m in x.modulo:
        nombre = m.replace("/", ".")
        arch = archivos(build, m)
        cache = {clave(build, p): sha(p) for p in arch}
        fila = {"cache": {"archivos": cache, "por_ext": por_ext(build, m, cache), "depHash": dep_hash(build, m)},
                "reps": []}
        if not cache:
            print(f"{m}: la caché no trajo ningún archivo", flush=True)
            ok = False; res[m] = fila; continue
        cdir = copias / "cache" / m
        cdir.mkdir(parents=True, exist_ok=True)
        for p in arch:
            shutil.copy2(p, cdir / p.relative_to(build).as_posix().replace("/", "__"))
        for r in range(1, x.reps + 1):
            for p in archivos(build, m):
                p.unlink()
            t_borrado = time.time()
            t0 = time.time()
            pr = subprocess.run(["lake", "build", "-v", nombre], cwd=proy, env=env,
                                capture_output=True, text=True, errors="replace")
            seg = round(time.time() - t0, 1)
            salida = pr.stdout + pr.stderr
            lpath = logs / f"{m.replace('/', '.')}_r{r}.log.gz"
            with gzip.open(lpath, "wt", encoding="utf-8") as f:
                f.write(salida)
            built = re.findall(r"Built (\S+)", salida)
            replayed = len(re.findall(r"Replayed ", salida))
            otros = [l for l in salida.splitlines() if re.search(r"Fetched|Downloaded|Unpacked|Restored", l)]
            cmd = [l for l in salida.splitlines() if l.startswith("trace: .>") and f"{m}.lean" in l]
            nuevos = archivos(build, m)
            h = {clave(build, p): sha(p) for p in nuevos}
            viejos = [clave(build, p) for p in nuevos if p.stat().st_mtime < t_borrado]
            solo_m = built == [nombre]
            ok_r = pr.returncode == 0 and solo_m and not viejos and not otros and bool(h)
            ok &= ok_r
            rdir = copias / f"r{r}" / m
            rdir.mkdir(parents=True, exist_ok=True)
            for p in nuevos:
                shutil.copy2(p, rdir / p.relative_to(build).as_posix().replace("/", "__"))
            pe = por_ext(build, m, h)
            fila["reps"].append({"codigo": pr.returncode, "segundos": seg, "built": built, "replayed": replayed,
                                 "lineas_de_descarga": otros, "comando_lean": cmd[:1],
                                 "salidas_anteriores_al_borrado": viejos, "valida": ok_r,
                                 "archivos": h, "por_ext": pe, "depHash": dep_hash(build, m),
                                 "log": lpath.name, "log_sha256": sha(lpath)})
            print(f"{m} r{r}: código {pr.returncode}, {seg} s, Built {built}, Replayed {replayed}"
                  + (f", DESCARGA {otros}" if otros else "") + (f", VIEJOS {viejos}" if viejos else "")
                  + f", válida {ok_r}", flush=True)
            print("   " + " ".join(f"{e}={'=caché' if pe[e] == fila['cache']['por_ext'][e] else (pe[e] or '-')[:12]}"
                                   for e in EXTS) + f" depHash {'=caché' if fila['reps'][-1]['depHash'] == fila['cache']['depHash'] else fila['reps'][-1]['depHash']}",
                  flush=True)
        # Devolver la caché a su lugar, tal cual
        for p in archivos(build, m):
            p.unlink()
        for f in cdir.iterdir():
            dst = build / f.name.replace("__", "/")
            shutil.copy2(f, dst)
        vuelta = {clave(build, p): sha(p) for p in archivos(build, m)}
        fila["cache_restaurada"] = vuelta == cache
        ok &= fila["cache_restaurada"]
        print(f"{m}: caché restaurada {fila['cache_restaurada']}", flush=True)
        res[m] = fila
    Path(x.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
