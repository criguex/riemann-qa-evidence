"""Resume B1: veredictos de H1 a H5 y mediciones.

Uso:  python3 -I resumen.py <carpeta de evidencia> [módulos esperados, 175187]
"""
import gzip
import json
import re
import sys
from collections import Counter
from pathlib import Path

def main():
    ev = Path(sys.argv[1]); esperados = int(sys.argv[2]) if len(sys.argv) > 2 else 175187
    tsv = ev / "build.tsv"
    texto = (gzip.open(ev / "build.tsv.gz", "rt") if not tsv.exists() else tsv.open()).read()
    meta = dict(l[2:].split("\t", 1) for l in texto.splitlines() if l.startswith("# ") and "\t" in l)
    lineas = [l.split("\t", 1)[1] for l in texto.splitlines() if not l.startswith("# ") and "\t" in l]
    errores = [l for l in lineas if re.search(r"(^|\s)error:", l)]
    built = Counter(m.group(1) for l in lineas for m in [re.search(r"\] Built (\S+)", l)] if m)
    repetidos = {k: v for k, v in built.items() if v > 1}
    rec = [l.split(",") for l in (ev / "recursos.csv").read_text().splitlines()[1:] if l.count(",") >= 7]
    oleans_fin = int((ev / "oleans_final.txt").read_text().split()[0]) if (ev / "oleans_final.txt").exists() else None
    oom = (ev / "oom.txt").read_text().split()
    oom_delta = int(oom[1]) - int(oom[0]) if len(oom) == 2 else None
    barr = [l.split(",") for l in (ev / "barrendero.csv").read_text().splitlines()[1:] if l]
    codigo = int(meta.get("codigo_salida", -1))
    out = {
        "codigo_salida": codigo, "duracion_s_reloj_de_pared": float(meta.get("fin_s", 0)),
        "lineas": len(lineas), "lineas_error": len(errores), "primeros_errores": errores[:20],
        "modulos_built_en_log": len(built), "built_repetidos": len(repetidos), "ejemplos_repetidos": list(repetidos.items())[:10],
        "oleans_final": oleans_fin, "oleans_esperados": esperados,
        "ram_max_gb": max(float(r[1]) for r in rec) / 2**20 if rec else None,
        "c_libre_min_gb": min(float(r[5]) for r in rec) / 2**30 if rec else None,
        "barrendero_borrados": sum(int(r[1]) for r in barr), "barrendero_gb": sum(int(r[2]) for r in barr) / 2**30,
        "freno": (ev / "freno.txt").read_text() if (ev / "freno.txt").exists() else None,
        "oom_kill_delta": oom_delta,
    }
    out["veredictos"] = {
        "H1": "PASS" if codigo == 0 and not errores else "FAIL",
        "H2": "PASS" if oleans_fin == esperados else "FAIL",
        "H3": "PASS" if out["freno"] is None else "FAIL",
        "H4": "PASS" if not repetidos else "FAIL",
        "H5": "PASS" if oom_delta == 0 else "FAIL",
    }
    (ev / "resumen.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k not in ("primeros_errores", "ejemplos_repetidos")}, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    sys.exit(main())
