"""F1: confirma en la fuente lo que TC006, TC009 y TC010 tomaron de memoria.

Registro previo: prereg/F1-fuentes-de-los-primos.md
Uso:  python3 -I experiments/F1/fuentes.py --descargas <dir fuera de git> --json evidence/F1/F1.json
Los b-files de OEIS se comparan número contra número. De los PDF se guardan su hash y los pasajes
que contienen las cadenas fijadas en el registro previo; el veredicto de A5 a A7 lo da quien lee.
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

FUENTES = {
    "O1": "https://oeis.org/A006880/b006880.txt",
    "O2": "https://oeis.org/A007053/b007053.txt",
    "O3": "https://oeis.org/A014233/b014233.txt",
    "N1": "https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.186-5.pdf",
    "X1": "https://arxiv.org/pdf/2109.02249",
}

# Copiado de experiments/TC006/verificar_tc006.py (MEMORIA), sin tocar.
A1 = [4, 25, 168, 1229, 9592, 78498, 664579, 5761455, 50847534, 455052511,
      4118054813, 37607912018]
A2 = {32: 203280221}
A3 = {1: 2047, 2: 1373653, 3: 25326001, 4: 3215031751,
      9: 3825123056546413051, 10: 3825123056546413051, 11: 3825123056546413051,
      12: 318665857834031151167461, 13: 3317044064679887385961981}

PASAJES = {
    "A5": [r"nlen\s*/\s*2\s*[-–−]\s*100"],
    "A6": [r"A\.1\.3"],
    "A7": [r"2657", r"1[.,]101"],
}


def sha256(datos):
    return hashlib.sha256(datos).hexdigest()


def bajar(url):
    # curl y no urllib: OEIS y NIST responden 403 al cliente de Python (primera corrida: evidence/F1/F1.run.json; la buena es F1-b).
    r = subprocess.run(["curl", "-sSfL", "--max-time", "90", url], capture_output=True)
    if r.returncode != 0:
        raise RuntimeError(f"curl {r.returncode}: {r.stderr.decode(errors='replace').strip()}")
    return r.stdout


def bfile(texto):
    d = {}
    for linea in texto.splitlines():
        partes = linea.split()
        if len(partes) == 2 and not linea.startswith("#"):
            d[int(partes[0])] = int(partes[1])
    return d


def comparar(esperado, fuente):
    filas = [{"n": n, "repo": v, "fuente": fuente.get(n), "coincide": fuente.get(n) == v}
             for n, v in esperado.items()]
    falta = [f["n"] for f in filas if f["fuente"] is None]
    if falta:
        return "SIN_ACCESO", filas
    return ("CONFIRMADA" if all(f["coincide"] for f in filas) else "REFUTADA"), filas


def pasajes(texto, patrones, ancho=6):
    lineas = texto.splitlines()
    out = []
    for i, l in enumerate(lineas):
        if any(re.search(p, l) for p in patrones):
            out.append({"linea": i + 1, "texto": "\n".join(lineas[max(0, i - ancho): i + ancho + 1])})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--descargas", required=True)
    ap.add_argument("--json", required=True)
    a = ap.parse_args()
    dd = Path(a.descargas)
    dd.mkdir(parents=True, exist_ok=True)

    salida = {"fuentes": {}, "afirmaciones": {}}
    textos = {}
    for fid, url in FUENTES.items():
        try:
            datos = bajar(url)
        except Exception as e:  # se registra y sigue: el veredicto será SIN_ACCESO
            salida["fuentes"][fid] = {"url": url, "error": repr(e)}
            print(fid, "SIN_ACCESO", repr(e), flush=True)
            continue
        ext = ".pdf" if datos[:4] == b"%PDF" else ".txt"
        ruta = dd / f"{fid}{ext}"
        ruta.write_bytes(datos)
        info = {"url": url, "bytes": len(datos), "sha256": sha256(datos)}
        if ext == ".pdf":
            r = subprocess.run(["pdftotext", "-layout", str(ruta), "-"], capture_output=True, text=True)
            info["pdftotext_exit"] = r.returncode
            textos[fid] = r.stdout if r.returncode == 0 else ""
            info["caracteres_texto"] = len(textos[fid])
        else:
            textos[fid] = datos.decode("utf-8")
        salida["fuentes"][fid] = info
        print(fid, info["bytes"], "bytes", info["sha256"][:12], flush=True)

    for aid, fid, esperado in (("A1", "O1", dict(enumerate(A1, start=1))), ("A2", "O2", A2), ("A3", "O3", A3)):
        if fid not in textos:
            salida["afirmaciones"][aid] = {"veredicto": "SIN_ACCESO"}
            continue
        v, filas = comparar(esperado, bfile(textos[fid]))
        salida["afirmaciones"][aid] = {"fuente": fid, "veredicto": v, "filas": filas}
        print(aid, v, flush=True)

    if "O3" in textos:
        o3 = bfile(textos["O3"])
        ok = o3.get(4, 0) < 2**32 < o3.get(5, 0)
        salida["afirmaciones"]["A4"] = {"fuente": "O3", "veredicto": "CONFIRMADA" if ok else "REFUTADA",
                                        "A014233(4)": o3.get(4), "A014233(5)": o3.get(5), "2^32": 2**32}
        print("A4", salida["afirmaciones"]["A4"]["veredicto"], flush=True)

    for aid, fid in (("A5", "N1"), ("A6", "N1"), ("A7", "X1")):
        texto = textos.get(fid, "")
        if not texto.strip():
            salida["afirmaciones"][aid] = {"fuente": fid, "veredicto": "SIN_ACCESO"}
            print(aid, "SIN_ACCESO", flush=True)
            continue
        p = pasajes(texto, PASAJES[aid])
        salida["afirmaciones"][aid] = {"fuente": fid, "veredicto": "POR_LEER", "pasajes": p[:12],
                                       "total_pasajes": len(p)}
        print(aid, "POR_LEER", len(p), "pasajes", flush=True)

    Path(a.json).parent.mkdir(parents=True, exist_ok=True)
    Path(a.json).write_text(json.dumps(salida, ensure_ascii=False, indent=1), encoding="utf-8")
    malas = [k for k, v in salida["afirmaciones"].items() if v["veredicto"] == "REFUTADA"]
    return 1 if malas else 0


if __name__ == "__main__":
    sys.exit(main())
