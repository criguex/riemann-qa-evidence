"""TC022a: revisa las fuentes de una copia (A o B) contra su lake-manifest.json.

Uso:  python3 -I fuentes.py <copia> --json <salida.json> [--antes]

Para cada paquete del manifiesto: que la carpeta exista, que `git rev-parse HEAD` sea el `rev` del manifiesto y lo que
diga `git status --porcelain --ignored` (archivos cambiados, sin seguimiento o ignorados). Cuenta además los
artefactos de build (.olean, .ilean, .c, .ir y similares) que haya en toda la copia, fuera de los .git.

Con --antes exige (código 0) que todo esté en su commit, sin cambios ni ignorados, y con cero artefactos: es la
comprobación de «copia limpia». Sin --antes solo registra (código 0 si cada paquete está en su commit).
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

ARTEFACTOS = (".olean", ".olean.server", ".olean.private", ".ilean", ".c", ".ir", ".ir.sig", ".ltar")


def git(d, *a):
    r = subprocess.run(["git", "-C", str(d), *a], capture_output=True, text=True)
    return r.stdout.rstrip("\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("copia")
    ap.add_argument("--json", required=True)
    ap.add_argument("--antes", action="store_true")
    x = ap.parse_args()
    copia = Path(x.copia)
    man = json.loads((copia / "lake-manifest.json").read_text(encoding="utf-8"))
    pkgs, ok = {}, True
    for p in man["packages"]:
        d = copia / man["packagesDir"] / p["name"]
        head = git(d, "rev-parse", "HEAD") if d.is_dir() else None
        estado = git(d, "status", "--porcelain", "--ignored").splitlines() if d.is_dir() else ["(no existe)"]
        en_commit = head == p["rev"]
        ok &= en_commit
        if x.antes:
            ok &= not estado
        pkgs[p["name"]] = {"rev_manifiesto": p["rev"], "head": head, "en_commit": en_commit, "git_status_ignored": estado}
    artefactos = []
    for f in copia.rglob("*"):
        if ".git" in f.parts or not f.is_file():
            continue
        if f.name.endswith(ARTEFACTOS):
            artefactos.append(str(f.relative_to(copia)))
    if x.antes:
        ok &= not artefactos
    res = {"copia": str(copia.resolve()), "modo": "antes" if x.antes else "despues", "paquetes": pkgs,
           "n_artefactos": len(artefactos), "artefactos_muestra": artefactos[:20], "ok": ok}
    Path(x.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    for n, v in pkgs.items():
        print(f"{n:18} {v['head']} en_commit={v['en_commit']} status={v['git_status_ignored'][:6]}")
    print(f"artefactos de build en la copia: {len(artefactos)}")
    print("OK" if ok else "NO OK")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
