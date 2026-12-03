"""B1: borra los *.setup.json de los módulos ya compilados (su .olean existe y es más nuevo) y anota cuántos y cuántos bytes.

Uso:  python3 -I barrendero.py <lean/> <barrendero.csv> [edad mínima en s, 120]
B0-posterior midió que lake no necesita el setup.json después de compilar (mismo SHA-256 del .olean).
"""
import os
import sys
import time
from pathlib import Path

def main():
    lean, csv = Path(sys.argv[1]), Path(sys.argv[2])
    edad = float(sys.argv[3]) if len(sys.argv) > 3 else 120
    ir, lib = lean / ".lake/build/ir", lean / ".lake/build/lib/lean"
    ahora, n, b, sin_olean = time.time(), 0, 0, 0
    for raiz, _, archivos in os.walk(ir):
        for a in archivos:
            if not a.endswith(".setup.json"):
                continue
            s = Path(raiz) / a
            try:
                st = s.stat()
            except FileNotFoundError:
                continue
            if ahora - st.st_mtime < edad:
                continue
            o = lib / s.relative_to(ir).with_name(a[: -len(".setup.json")] + ".olean")
            try:
                if o.stat().st_mtime >= st.st_mtime:
                    s.unlink()
                    n, b = n + 1, b + st.st_size
                else:
                    sin_olean += 1
            except FileNotFoundError:
                sin_olean += 1
    with csv.open("a") as f:
        f.write(f"{int(ahora)},{n},{b},{sin_olean}\n")
    return 0

if __name__ == "__main__":
    sys.exit(main())
