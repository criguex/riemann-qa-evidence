import argparse
import datetime
import hashlib
import json
import platform
import subprocess
import sys
import time
from pathlib import Path


def sha256(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def git(*args):
    r = subprocess.run(["git", *args], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else None


def prereg_commit(ruta):
    if git("ls-files", "--error-unmatch", ruta) is None:
        raise SystemExit(f"el registro previo {ruta} no está en git: commitéalo antes de correr")
    if git("status", "--porcelain", "--", ruta):
        raise SystemExit(f"el registro previo {ruta} tiene cambios sin commitear: commitéalo antes de correr")
    return git("log", "-1", "--format=%H", "--", ruta)


def main():
    ap = argparse.ArgumentParser(description="Corre un comando y deja su evidencia: prereg, entradas, salidas, entorno y código de salida.")
    ap.add_argument("--id", required=True)
    ap.add_argument("--salida", required=True, help="carpeta de evidencia")
    ap.add_argument("--prereg", required=True, help="registro previo que debe estar commiteado")
    ap.add_argument("--entrada", action="append", default=[], help="archivo de entrada a hashear (repetible)")
    ap.add_argument("--resultado", action="append", default=[], help="archivo que produce el comando, a hashear al final (repetible)")
    ap.add_argument("comando", nargs=argparse.REMAINDER)
    a = ap.parse_args()
    cmd = a.comando[1:] if a.comando[:1] == ["--"] else a.comando
    if not cmd:
        raise SystemExit("falta el comando después de --")
    salida = Path(a.salida)
    salida.mkdir(parents=True, exist_ok=True)
    registro = {
        "id": a.id,
        "prereg": {"ruta": a.prereg, "commit": prereg_commit(a.prereg)},
        "repo": {"commit": git("rev-parse", "HEAD"), "cambios_sin_commit": bool(git("status", "--porcelain"))},
        "comando": cmd,
        "entradas": {e: sha256(e) for e in a.entrada},
        "entorno": {"python": sys.version.split()[0], "plataforma": platform.platform(), "maquina": platform.node()},
        "inicio_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
    }
    t0 = time.time()
    with open(salida / f"{a.id}.out", "wb") as out, open(salida / f"{a.id}.err", "wb") as err:
        codigo = subprocess.run(cmd, stdout=out, stderr=err).returncode
    registro["duracion_s"] = round(time.time() - t0, 2)
    registro["fin_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    registro["codigo_salida"] = codigo
    registro["salidas"] = {p.name: sha256(p) for p in (salida / f"{a.id}.out", salida / f"{a.id}.err")}
    registro["resultados"] = {r: sha256(r) for r in a.resultado if Path(r).is_file()}
    registro["resultados_faltantes"] = [r for r in a.resultado if not Path(r).is_file()]
    (salida / f"{a.id}.run.json").write_text(json.dumps(registro, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({"id": a.id, "codigo_salida": codigo, "duracion_s": registro["duracion_s"]}))
    return codigo


if __name__ == "__main__":
    sys.exit(main())
