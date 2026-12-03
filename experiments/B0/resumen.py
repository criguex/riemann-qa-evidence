"""Resume el piloto B0: veredictos de H1 a H3, ritmo del build y recursos.

Uso:  python3 -I resumen.py <carpeta de evidencia>
Lee cache.tsv, statements.tsv, build.tsv, recursos.csv y oom.txt; escribe resumen.json.
"""
import json
import re
import sys
from pathlib import Path

PROG = re.compile(r"\[(\d+)/(\d+)\]")

def leer_tsv(p):
    filas, meta = [], {}
    for l in p.read_text(encoding="utf-8", errors="replace").splitlines():
        if l.startswith("# "):
            k, _, v = l[2:].partition("\t")
            meta[k] = v
        elif "\t" in l:
            t, _, texto = l.partition("\t")
            filas.append((float(t), texto))
    return meta, filas

def main():
    ev = Path(sys.argv[1])
    out = {"pasos": {}}
    for paso in ("cache", "statements", "build"):
        p = ev / f"{paso}.tsv"
        if not p.is_file():
            out["pasos"][paso] = {"estado": "NO_CORRIO"}
            continue
        meta, filas = leer_tsv(p)
        errores = [t for _, t in filas if re.search(r"(^|\s)error:", t)]
        out["pasos"][paso] = {"codigo_salida": int(meta.get("codigo_salida", -1)), "duracion_s": float(meta.get("fin_s", 0)),
                              "lineas": len(filas), "lineas_error": len(errores), "primeros_errores": errores[:10]}
        if paso == "build":
            prog = [(t, int(m.group(1)), int(m.group(2))) for t, x in filas for m in [PROG.search(x)] if m]
            if prog:
                total = max(n for _, _, n in prog)
                hechos = max(k for _, k, _ in prog)
                fin = prog[-1][0]
                ventana = [(t, k) for t, k, _ in prog if t >= fin - 1200]
                ritmo = (ventana[-1][1] - ventana[0][1]) / ((ventana[-1][0] - ventana[0][0]) / 60) if len(ventana) > 1 and ventana[-1][0] > ventana[0][0] else None
                serie = []
                for minuto in range(0, int(fin // 60) + 1):
                    ks = [k for t, k, _ in prog if t <= (minuto + 1) * 60]
                    serie.append(max(ks) if ks else 0)
                out["pasos"][paso].update({"total_modulos_N": total, "hechos": hechos, "ritmo_modulos_por_min_ult20": ritmo,
                    "estimacion_restante_h": ((total - hechos) / ritmo / 60) if ritmo else None, "hechos_por_minuto_acumulado": serie})
    rec = ev / "recursos.csv"
    if rec.is_file():
        filas = [l.split(",") for l in rec.read_text().splitlines()[1:] if l]
        col = lambda i: [float(f[i]) for f in filas if len(f) > i and f[i]]
        mem, swap, disco, lean = col(1), col(2), col(4), col(6)
        out["recursos"] = {"muestras": len(filas), "ram_usada_max_gb": max(mem) / 2**20 if mem else None,
                           "swap_max_gb": max(swap) / 2**20 if swap else None,
                           "disco_crecio_gb": (max(disco) - disco[0]) / 2**30 if disco else None,
                           "rss_lean_max_gb": max(lean) / 2**20 if lean else None}
    oom = (ev / "oom.txt").read_text().split() if (ev / "oom.txt").is_file() else []
    oom_delta = int(oom[1]) - int(oom[0]) if len(oom) == 2 else None
    out["oom_kill_delta"] = oom_delta
    c, s, b = (out["pasos"][k] for k in ("cache", "statements", "build"))
    out["veredictos"] = {
        "H1": "PASS" if c.get("codigo_salida") == 0 else "FAIL",
        "H2": "PASS" if s.get("codigo_salida") == 0 else "FAIL",
        # 124: timeout cortó (lo esperado); 0: terminó antes de los 30 min
        "H3": "PASS" if b.get("codigo_salida") in (0, 124) and b.get("lineas_error") == 0 and oom_delta == 0 else "FAIL",
    }
    (ev / "resumen.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k != "pasos"}, ensure_ascii=False))
    for k, v in out["pasos"].items():
        print(k, {x: y for x, y in v.items() if x not in ("hechos_por_minuto_acumulado", "primeros_errores")})
    return 0

if __name__ == "__main__":
    sys.exit(main())
