"""TC022a: fechas de los artefactos de build de una copia frente al inicio de un paso.

Uso:  python3 -I fechas.py <copia> <archivo con el epoch de inicio> --json <salida.json>

Recorre los mismos directorios que comparar.py (lib/lean e ir de cada paquete y del proyecto) y cuenta los archivos
con fecha de modificación anterior al inicio. Sale con 0 si no hay ninguno anterior y con 1 si hay alguno.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comparar import inventario  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("copia")
    ap.add_argument("inicio")
    ap.add_argument("--json", required=True)
    x = ap.parse_args()
    t0 = float(Path(x.inicio).read_text().split()[0])
    inv = inventario(x.copia)
    antes, tiempos = [], []
    por_ext = {}
    for clave, f in inv.items():
        m = f.stat().st_mtime
        tiempos.append(m)
        ext = f.name.split(".", 1)[1] if "." in f.name else ""
        c = por_ext.setdefault(ext, {"total": 0, "anteriores": 0})
        c["total"] += 1
        if m < t0:
            antes.append((clave, m))
            c["anteriores"] += 1
    res = {"copia": str(Path(x.copia).resolve()), "inicio_epoch": t0, "archivos": len(inv),
           "anteriores_al_inicio": len(antes), "muestra_anteriores": sorted(antes, key=lambda t: t[1])[:50],
           "mtime_min": min(tiempos) if tiempos else None, "mtime_max": max(tiempos) if tiempos else None,
           "por_extension": por_ext}
    Path(x.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"archivos: {len(inv)} · anteriores al inicio ({t0:.0f}): {len(antes)}")
    if tiempos:
        print(f"mtime mínimo − inicio: {min(tiempos) - t0:.1f} s · máximo − inicio: {max(tiempos) - t0:.1f} s")
    for c, m in res["muestra_anteriores"][:10]:
        print(f"anterior: {c} ({m - t0:.0f} s)")
    return 0 if not antes else 1


if __name__ == "__main__":
    sys.exit(main())
