"""TC013: integridad del archivo de Alpöge y guardianes del espejo tamnd.

Registro previo: prereg/TC013-alpoge-integridad-y-guardianes-del-espejo.md
Uso:  python3 -I experiments/TC013/correr.py --arbol <lean extraído> --partes <dir con las 14 partes>
          --manifiesto <files.sha256 de tamnd> --trabajo <dir temporal> --json evidence/TC013/TC013.json

Cada mutante se aplica sobre un clon APFS copy-on-write (cp -cR) de una réplica del layout de tamnd.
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

AQUI = Path(__file__).resolve().parent


def sha256(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def manifiesto(raiz):
    """{ruta relativa POSIX desde raiz: sha256} de todos los archivos de raiz/lean."""
    out = {}
    for d, _, archivos in os.walk(raiz / "lean"):
        for a in archivos:
            p = Path(d) / a
            out[p.relative_to(raiz).as_posix()] = sha256(p)
    return out


def leer_manifiesto(ruta):
    out = {}
    for linea in Path(ruta).read_text(encoding="utf-8").splitlines():
        if linea.strip():
            h, r = linea.split(None, 1)
            out[r.lstrip("*")] = h
    return out


def comparar(ref, obs):
    modificados = sorted(r for r in ref.keys() & obs.keys() if ref[r] != obs[r])
    faltan = sorted(ref.keys() - obs.keys())
    agregados = sorted(obs.keys() - ref.keys())
    return {"modificados": modificados, "faltan": faltan, "agregados": agregados}


def correr(cmd, cwd):
    t0 = time.monotonic()
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    return {"exit": r.returncode, "s": round(time.monotonic() - t0, 1),
            "stdout_fin": r.stdout[-600:], "stderr_fin": r.stderr[-600:]}


def g_tamnd_verify(replica, partes, trabajo):
    w = trabajo / "verify-work"
    shutil.rmtree(w, ignore_errors=True)
    (w / "parts").mkdir(parents=True)
    for p in sorted(Path(partes).glob("lean.tar.gz.part*")):
        subprocess.run(["cp", "-c", str(p), str(w / "parts" / p.name)], check=True)
    r = correr(["sh", "scripts/verify-source.sh", str(w)], replica)
    shutil.rmtree(w, ignore_errors=True)
    return r


def g_tamnd_ci(replica):
    return correr(["shasum", "-a", "256", "-c", "--quiet", "manifests/files.sha256"], replica)


def g_nuestro(replica, ref):
    t0 = time.monotonic()
    d = comparar(ref, manifiesto(replica))
    malo = any(d.values())
    return {"exit": 1 if malo else 0, "s": round(time.monotonic() - t0, 1),
            "diferencias": {k: v[:5] for k, v in d.items()},
            "conteos": {k: len(v) for k, v in d.items()}}


def aplicar(nombre, r):
    st = r / "lean/src/Statements.lean"
    main = r / "lean/src/Main.lean"
    if nombre == "M1":
        t = st.read_bytes()
        viejo = "s ≠ 1 → s.re = 1 / 2".encode()
        assert t.count(viejo) == 1, "M1: el texto a mutar no aparece una sola vez"
        st.write_bytes(t.replace(viejo, "s ≠ 1 → s.re = 1 / 3".encode()))
    elif nombre == "M2":
        aplicar("M1", r)
        nuevo = sha256(st)
        m = r / "manifests/files.sha256"
        lineas = m.read_text(encoding="utf-8").splitlines(keepends=True)
        cambio = 0
        for i, l in enumerate(lineas):
            if l.rstrip("\n").endswith("  lean/src/Statements.lean"):
                lineas[i] = f"{nuevo}  lean/src/Statements.lean\n"
                cambio += 1
        assert cambio == 1, "M2: la línea del manifiesto no aparece una sola vez"
        m.write_text("".join(lineas), encoding="utf-8")
    elif nombre == "M3":
        (r / "lean/src/Intruso.lean").write_text("theorem intruso : True := trivial\n", encoding="utf-8")
    elif nombre == "M4":
        main.rename(r / "lean/src/Main2.lean")
    elif nombre == "M5":
        main.unlink()
    elif nombre == "M6":
        t = main.read_bytes()
        assert b"\r" not in t
        main.write_bytes(t.replace(b"\n", b"\r\n"))
    elif nombre == "M7":
        for d, _, archivos in os.walk(r / "lean"):
            for a in archivos:
                os.utime(Path(d) / a, (946684800, 946684800))  # 2000-01-01
    else:
        raise ValueError(nombre)


PREDICCION = {  # guardián -> veredicto esperado (KILLED / SURVIVED / PASS)
    "M1": {"tamnd_verify": "SURVIVED", "tamnd_ci": "KILLED", "nuestro": "KILLED"},
    "M2": {"tamnd_verify": "KILLED", "tamnd_ci": "SURVIVED", "nuestro": "KILLED"},
    "M3": {"tamnd_verify": "KILLED", "tamnd_ci": "SURVIVED", "nuestro": "KILLED"},
    "M4": {"tamnd_verify": "KILLED", "tamnd_ci": "KILLED", "nuestro": "KILLED"},
    "M5": {"tamnd_verify": "KILLED", "tamnd_ci": "KILLED", "nuestro": "KILLED"},
    "M6": {"tamnd_verify": "SURVIVED", "tamnd_ci": "KILLED", "nuestro": "KILLED"},
    "M7": {"tamnd_verify": "PASS", "tamnd_ci": "PASS", "nuestro": "PASS"},
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arbol", required=True, help="directorio que contiene lean/ extraído del original")
    ap.add_argument("--partes", required=True)
    ap.add_argument("--manifiesto", required=True)
    ap.add_argument("--trabajo", required=True)
    ap.add_argument("--json", required=True)
    ap.add_argument("--solo", nargs="*", default=None)
    a = ap.parse_args()
    trabajo = Path(a.trabajo)
    shutil.rmtree(trabajo, ignore_errors=True)
    trabajo.mkdir(parents=True)

    # Réplica del layout de tamnd: lean/ del original, manifests/ y scripts/ de tamnd (54f24d40).
    base = trabajo / "base"
    base.mkdir()
    subprocess.run(["cp", "-cR", str(Path(a.arbol) / "lean"), str(base / "lean")], check=True)
    (base / "manifests").mkdir()
    (base / "scripts").mkdir()
    shutil.copy(a.manifiesto, base / "manifests/files.sha256")
    for f in ("parts.sha256", "release.sha256"):
        shutil.copy(AQUI / "tamnd" / f, base / "manifests" / f)
    shutil.copy(AQUI / "tamnd" / "verify-source.sh", base / "scripts/verify-source.sh")

    ref = manifiesto(Path(a.arbol))  # referencia: el árbol extraído del .tar.gz de alpo.ge
    ref_tamnd = leer_manifiesto(a.manifiesto)
    salida = {
        "entradas": {"manifiesto_tamnd": sha256(a.manifiesto),
                     "partes": {p.name: sha256(p) for p in sorted(Path(a.partes).glob("lean.tar.gz.part*"))},
                     "verify-source.sh": sha256(AQUI / "tamnd/verify-source.sh")},
        "referencia": {"archivos": len(ref), "igual_a_manifiesto_tamnd": comparar(ref_tamnd, ref)},
        "resultados": {},
    }

    def guardianes(r):
        return {"tamnd_verify": g_tamnd_verify(r, a.partes, trabajo),
                "tamnd_ci": g_tamnd_ci(r),
                "nuestro": g_nuestro(r, ref)}

    print("H1 línea base", flush=True)
    h1 = guardianes(base)
    salida["H1"] = h1
    base_ok = all(g["exit"] == 0 for g in h1.values())
    salida["H1_veredicto"] = "PASS" if base_ok else "INVALIDA"
    print(json.dumps({k: v["exit"] for k, v in h1.items()}), flush=True)

    total = {"coinciden": 0, "no_coinciden": 0}
    for m in (a.solo or list(PREDICCION)):
        if not base_ok:
            break
        r = trabajo / m
        subprocess.run(["cp", "-cR", str(base), str(r)], check=True)
        aplicar(m, r)
        g = guardianes(r)
        ver = {}
        for k, v in g.items():
            if m == "M7":
                ver[k] = "PASS" if v["exit"] == 0 else "FALSA_ALARMA"
            else:
                ver[k] = "KILLED" if v["exit"] != 0 else "SURVIVED"
        coinc = {k: ver[k] == PREDICCION[m][k] for k in ver}
        for c in coinc.values():
            total["coinciden" if c else "no_coinciden"] += 1
        salida["resultados"][m] = {"veredicto": ver, "prediccion": PREDICCION[m], "coincide": coinc, "guardianes": g}
        print(m, json.dumps(ver), "coincide:", all(coinc.values()), flush=True)
        shutil.rmtree(r, ignore_errors=True)

    salida["total_predicciones"] = total
    shutil.rmtree(trabajo, ignore_errors=True)
    Path(a.json).parent.mkdir(parents=True, exist_ok=True)
    Path(a.json).write_text(json.dumps(salida, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0 if base_ok else 2


if __name__ == "__main__":
    sys.exit(main())
