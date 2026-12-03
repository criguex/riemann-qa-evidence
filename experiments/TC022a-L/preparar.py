"""TC022a-L: arma el proyecto Lean (fuera del repo) con clones superficiales de los 9 paquetes del manifiesto.

Uso:  python3 -I preparar.py <proyecto lean-tc022a del repo> <carpeta del proyecto nuevo>

Copia lakefile.toml, lake-manifest.json y lean-toolchain de lean-tc022a/ (los de TC022a) y, para cada paquete del
manifiesto, hace en <proyecto>/.lake/packages/<nombre>:
  git init; git remote add origin <url>; git fetch --depth 1 origin <rev>; git checkout --detach FETCH_HEAD
(clon de profundidad 1 en el commit exacto: el historial de mathlib4 no hace falta y el disco de guerra es escaso).
Comprueba que HEAD sea el commit del manifiesto y que `git status --porcelain --ignored` esté vacío.
Si la carpeta ya existe, sale con 2 (no borra nada). Sale con 1 si algún paquete no queda en su commit.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path


def git(d, *a):
    r = subprocess.run(["git", "-C", str(d), *a], capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"git {' '.join(a)} en {d}: código {r.returncode}\n{r.stderr}")
    return r.stdout.strip()


def main():
    proy, dest = Path(sys.argv[1]), Path(sys.argv[2])
    if dest.exists():
        print(f"{dest} ya existe: no lo toco"); return 2
    (dest / ".lake/packages").mkdir(parents=True)
    for f in ("lakefile.toml", "lake-manifest.json", "lean-toolchain"):
        shutil.copy2(proy / f, dest / f)
    man = json.loads((dest / "lake-manifest.json").read_text(encoding="utf-8"))
    ok = True
    for p in man["packages"]:
        d = dest / ".lake/packages" / p["name"]
        d.mkdir()
        git(d, "init", "-q")
        git(d, "remote", "add", "origin", p["url"])
        git(d, "fetch", "-q", "--depth", "1", "origin", p["rev"])
        git(d, "-c", "advice.detachedHead=false", "checkout", "-q", "--detach", "FETCH_HEAD")
        head = git(d, "rev-parse", "HEAD")
        sucio = git(d, "status", "--porcelain", "--ignored")
        bien = head == p["rev"] and not sucio
        ok &= bien
        print(f"{p['name']}\t{p['url']}\t{head}\t{'en su commit, limpio' if bien else 'MAL: ' + (sucio or 'otro commit')}", flush=True)
    for f in ("lakefile.toml", "lake-manifest.json", "lean-toolchain"):
        r = subprocess.run(["sha256sum", str(dest / f)], capture_output=True, text=True)
        print(r.stdout.strip())
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
