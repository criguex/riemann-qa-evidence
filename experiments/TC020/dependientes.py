"""TC020: ¿cuántos módulos hay que recompilar si se siembra una trampa en un archivo?

Registro previo: prereg/TC020-alpoge-trampas-en-el-fondo.md
Uso:  python3 -I experiments/TC020/dependientes.py --src <lean/src> --json SALIDA.json
          [--b0 evidence/B0/build.tsv.gz] [--b1 evidence/B1/build.tsv.gz] [--modulo M ...]

Lee los imports con el mismo parser de TC014 (experiments/TC014/cierre.py) y calcula:
  - la profundidad de cada módulo: distancia más corta (en imports) desde Main;
  - para cada candidato, su cierre inverso: los módulos que lo importan directa o
    transitivamente. Eso es lo que lake vuelve a compilar si el archivo cambia;
  - el tiempo estimado de recompilar ese cierre, con los tiempos por módulo de un log de lake
    (B0 tiene 2 019 módulos; B1, cuando termine, los tiene todos).
Candidatos: los que se pasan con --modulo y, si no se pasa ninguno, una muestra de los más
profundos más los archivos de TC015 (MainTheorems, BuildAid.D1) y CutCptCopy.
No compila nada. Es una estimación sobre texto: no ve imports generados por metaprogramas.
"""
import argparse
import gzip
import importlib.util
import json
import re
import statistics
import sys
from collections import deque
from pathlib import Path

AQUI = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("cierre", AQUI.parent / "TC014" / "cierre.py")
cierre = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cierre)

RX_BUILT = re.compile(r"Built (\S+) \(([\d.]+)(ms|s)\)")
FIJOS = ["Supplements.Kernels.MainTheorems", "BuildAid.D1",
         "Formalism.HermitianCurvature.HermitianCurvatureProofs.CutCptCopy",
         "Formalism.HermitianCurvature.HermitianCurvatureProofs.CutMainCpt"]


def tiempos_lake(ruta):
    """modulo -> segundos, de las líneas «Built X (Nms)» de un log de lake (tsv o tsv.gz)."""
    if not ruta or not Path(ruta).exists():
        return {}
    abrir = gzip.open if str(ruta).endswith(".gz") else open
    t = {}
    with abrir(ruta, "rt", encoding="utf-8", errors="replace") as f:
        for linea in f:
            m = RX_BUILT.search(linea)
            if m:
                v = float(m.group(2))
                t[m.group(1)] = v / 1000 if m.group(3) == "ms" else v
    return t


def grafos(mods):
    adelante = {m: [i for i in imps if i in mods] for m, (imps, _, _) in mods.items()}
    atras = {m: [] for m in mods}
    for m, imps in adelante.items():
        for i in imps:
            atras[i].append(m)
    return adelante, atras


def profundidad(adelante, raiz="Main"):
    d = {raiz: 0}
    cola = deque([raiz])
    while cola:
        m = cola.popleft()
        for i in adelante[m]:
            if i not in d:
                d[i] = d[m] + 1
                cola.append(i)
    return d


def cierre_inverso(atras, m):
    vistos = {m}
    cola = deque([m])
    while cola:
        x = cola.popleft()
        for y in atras[x]:
            if y not in vistos:
                vistos.add(y)
                cola.append(y)
    return vistos


def estimar(conjunto, t):
    con = [t[m] for m in conjunto if m in t]
    media = statistics.mean(t.values()) if t else None
    sin = len(conjunto) - len(con)
    total = sum(con) + (sin * media if media else 0)
    return {"con_tiempo_medido": len(con), "sin_tiempo": sin,
            "cpu_s_estimado": round(total, 1) if media else None,
            "media_por_modulo_s": round(media, 3) if media else None}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--json", required=True)
    ap.add_argument("--b0", default=None)
    ap.add_argument("--b1", default=None)
    ap.add_argument("--modulo", action="append", default=[])
    ap.add_argument("--muestra", type=int, default=300, help="cuántos de los más profundos se miden")
    a = ap.parse_args()
    mods = cierre.leer(Path(a.src))
    adelante, atras = grafos(mods)
    prof = profundidad(adelante)
    t = tiempos_lake(a.b1) or tiempos_lake(a.b0)
    fuente_t = "B1" if tiempos_lake(a.b1) else ("B0" if t else None)
    candidatos = list(a.modulo)
    if not candidatos:
        por_prof = sorted(prof, key=lambda m: (-prof[m], m))
        candidatos = [m for m in FIJOS if m in mods] + por_prof[: a.muestra]
    filas = []
    for m in dict.fromkeys(candidatos):
        inv = cierre_inverso(atras, m)
        filas.append({"modulo": m, "profundidad": prof.get(m), "importadores_directos": len(atras[m]),
                      "cierre_inverso": len(inv), "imports_del_proyecto": len(adelante[m]),
                      "estimacion": estimar(inv, t)})
    hist = {}
    for v in prof.values():
        hist[v] = hist.get(v, 0) + 1
    profundos = [f for f in filas if f["modulo"] not in FIJOS]
    mejor = min(profundos, key=lambda f: (f["cierre_inverso"], -(f["profundidad"] or 0))) if profundos else None
    out = {"modulos": len(mods), "alcanzables_desde_Main": len(prof), "profundidad_maxima": max(prof.values()),
           "histograma_profundidad": dict(sorted(hist.items())), "tiempos_de": fuente_t,
           "modulos_con_tiempo": len(t), "candidatos": filas, "profundo_con_menor_cierre_inverso": mejor}
    Path(a.json).parent.mkdir(parents=True, exist_ok=True)
    Path(a.json).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("modulos", "alcanzables_desde_Main", "profundidad_maxima", "tiempos_de", "modulos_con_tiempo")}, ensure_ascii=False))
    for f in filas[: len(FIJOS)]:
        print(json.dumps(f, ensure_ascii=False))
    print("profundo con menor cierre inverso:", json.dumps(mejor, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
