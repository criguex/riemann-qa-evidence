"""F2: Schoenfeld 1976 y Bach 1990 en la fuente, desde los PDF que Cristian bajó con su navegador.

Registro previo: prereg/F2-schoenfeld-y-bach.md
Uso:  python3 -I experiments/F2/fuentes.py --fuentes experiments/F2/fuentes --json evidence/F2/F2.json
Guarda el SHA-256 de cada PDF y los pasajes con las cadenas fijadas; el veredicto lo da quien lee.
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ARCHIVOS = {"B1": "bach1990.pdf", "S1": "schoenfeld1976.pdf"}
PATRONES = {
    "B1": [r"witness", r"2\s*\(?log", r"Theorem 2"],
    "S1": [r"2657", r"73\.2", r"8\s*(pi|π|7r|it)", r"Corollary 1", r"Theorem 10"],
}


def pasajes(texto, patrones, ancho=5):
    lineas = texto.splitlines()
    return [{"linea": i + 1, "patron": next(p for p in patrones if re.search(p, l)),
             "texto": "\n".join(lineas[max(0, i - ancho): i + ancho + 1])}
            for i, l in enumerate(lineas) if any(re.search(p, l) for p in patrones)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fuentes", required=True)
    ap.add_argument("--json", required=True)
    a = ap.parse_args()
    salida = {}
    for fid, nombre in ARCHIVOS.items():
        ruta = Path(a.fuentes) / nombre
        if not ruta.is_file():
            salida[fid] = {"archivo": nombre, "estado": "SIN_ARCHIVO"}
            print(fid, "SIN_ARCHIVO", flush=True)
            continue
        datos = ruta.read_bytes()
        r = subprocess.run(["pdftotext", "-layout", str(ruta), "-"], capture_output=True, text=True)
        p = pasajes(r.stdout, PATRONES[fid]) if r.returncode == 0 else []
        salida[fid] = {"archivo": nombre, "bytes": len(datos), "sha256": hashlib.sha256(datos).hexdigest(),
                       "pdftotext_exit": r.returncode, "caracteres_texto": len(r.stdout),
                       "estado": "POR_LEER" if r.stdout.strip() else "SIN_TEXTO",
                       "total_pasajes": len(p), "pasajes": p[:40]}
        print(fid, salida[fid]["estado"], len(datos), "bytes", salida[fid]["sha256"][:12], len(p), "pasajes", flush=True)
    Path(a.json).parent.mkdir(parents=True, exist_ok=True)
    Path(a.json).write_text(json.dumps(salida, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
