"""TC022a: junta los pasos de la corrida y escribe <evidencia>/TC022a.json con lo predicho y lo observado.

Uso:  python3 -I resumen.py <carpeta de evidencia>

Sale con 0 si todos los pasos necesarios corrieron y el control del comparador (K0 y K1) pasó: la corrida vale como
medición, salgan como salgan las hipótesis. Sale con 1 si no. Si se cumplió cada predicción lo dice el campo
«todo_como_se_predijo», no el código de salida (registro previo).
"""
import json
import sys
from pathlib import Path


def leer_tsv(p):
    meta, filas = {}, []
    if not p.is_file():
        return None, []
    for l in p.read_text(encoding="utf-8").splitlines():
        if l.startswith("# "):
            k, _, v = l[2:].partition("\t")
            meta[k] = v
        else:
            filas.append(l.split("\t", 1)[1] if "\t" in l else l)
    return meta, filas


def leer_json(p):
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else None


def valor(filas, prefijo):
    for f in filas:
        if f.startswith(prefijo):
            return f[len(prefijo):].strip()
    return None


def main():
    ev = Path(sys.argv[1])
    codigos = {}
    for l in (ev / "codigos.txt").read_text().splitlines():
        n, c = l.split()
        codigos[n] = int(c)
    cmp_ = leer_json(ev / "comparacion.json") or {}
    ctrl = leer_json(ev / "control.json") or {}
    fa, fb = leer_json(ev / "fechas_A.json") or {}, leer_json(ev / "fechas_B.json") or {}
    _, ax_a = leer_tsv(ev / "axiomas_A.tsv")
    _, ax_b = leer_tsv(ev / "axiomas_B.tsv")
    _, hu_a = leer_tsv(ev / "huella_A.tsv")
    _, hu_b = leer_tsv(ev / "huella_B.tsv")
    meta_b, build_b = leer_tsv(ev / "build_B.tsv")
    _, cach = leer_tsv(ev / "caches.tsv")
    pe = cmp_.get("por_extension", {})
    oleans = {e: pe.get(e, {}) for e in ("olean", "olean.server", "olean.private")}
    otras = {e: c for e, c in pe.items() if e not in oleans}
    n_dist_olean = sum(c.get("distintos", 0) for c in oleans.values())
    n_igual_olean = sum(c.get("iguales", 0) for c in oleans.values())
    n_dist_otras = sum(c.get("distintos", 0) for c in otras.values())
    solo = {e: (c.get("solo_a", 0), c.get("solo_b", 0)) for e, c in pe.items() if c.get("solo_a") or c.get("solo_b")}
    ax_igual = ax_a == ax_b and bool(ax_a) and codigos.get("axiomas_A") == 0 and codigos.get("axiomas_B") == 0
    hsa, hsb = valor(hu_a, "huella_sha256 "), valor(hu_b, "huella_sha256 ")
    ca, cb = valor(hu_a, "constantes: "), valor(hu_b, "constantes: ")
    construidos_b = sum(1 for f in build_b if " Built " in f)
    v = {
        "S": ("PASS", "PASS" if codigos.get("fuentes_A_antes") == 0 and codigos.get("fuentes_B_antes") == 0 else "FAIL"),
        "H1": ("compilan las dos", "compilan las dos" if all(codigos.get(k) == 0 for k in ("cache_A", "build_A", "build_B"))
               else f"no: cache_A={codigos.get('cache_A')} build_A={codigos.get('build_A')} build_B={codigos.get('build_B')}"),
        "H2": ("mismo conjunto de .olean", "mismo conjunto de .olean" if pe.get("olean") and not pe["olean"].get("solo_a")
               and not pe["olean"].get("solo_b") else f"distinto: {pe.get('olean')}"),
        "H3a": ("idénticos byte a byte", "idénticos byte a byte" if n_dist_olean == 0 and n_igual_olean > 0
                else f"{n_dist_olean} distintos de {n_dist_olean + n_igual_olean}"),
        "H3b": ("idénticos byte a byte", "idénticos byte a byte" if n_dist_otras == 0 and otras
                else f"{n_dist_otras} distintos: " + ", ".join(f"{e}={c.get('distintos', 0)}/{sum(c.values())}" for e, c in otras.items() if c.get("distintos"))),
        "H4": ("misma salida", "misma salida" if ax_igual else "distinta o no corrió"),
        "H5": ("misma huella", "misma huella" if hsa and hsa == hsb and codigos.get("huella_A") == 0 and codigos.get("huella_B") == 0
               else f"distinta o no corrió (A {ca} constantes, B {cb})"),
        "F-A": ("0 artefactos anteriores al inicio", f"{fa.get('anteriores_al_inicio')} artefactos anteriores al inicio"),
        "F-B": ("0 artefactos anteriores al inicio", f"{fb.get('anteriores_al_inicio')} artefactos anteriores al inicio"),
        "C-vacia": ("PASS", "PASS" if codigos.get("caches") == 0 else "FAIL"),
        "K0": ("PASS", "PASS" if ctrl.get("K0", {}).get("ok") else "FAIL"),
        "K1": ("PASS", "PASS" if ctrl.get("K1", {}).get("ok") and ctrl.get("A_intacta_despues") else "FAIL"),
    }
    ver = {k: {"pred": p, "obs": o, "como_se_predijo": p == o} for k, (p, o) in v.items()}
    necesarios = ("fuentes_A_antes", "fuentes_B_antes", "cache_A", "build_A", "build_B", "comparar", "control")
    valida = all(codigos.get(k) == 0 for k in necesarios) and ver["K0"]["obs"] == "PASS" and ver["K1"]["obs"] == "PASS"
    res = {
        "codigos": codigos, "veredictos": ver,
        "oleans": oleans, "otras_extensiones": otras, "solo_en_una_copia": solo, "excluidos": cmp_.get("excluidos"),
        "n_distintos_total": cmp_.get("n_distintos"), "distintos_muestra": cmp_.get("distintos", [])[:200],
        "detalle_oleans_distintos": cmp_.get("detalle_oleans_distintos", {}),
        "huella": {"A": {"sha256": hsa, "constantes": ca}, "B": {"sha256": hsb, "constantes": cb}},
        "axiomas_A": ax_a, "axiomas_B": ax_b,
        "build_B": {"segundos": float(meta_b["fin_s"]) if meta_b and "fin_s" in meta_b else None, "modulos_built": construidos_b},
        "fechas": {"A": {k: fa.get(k) for k in ("archivos", "anteriores_al_inicio", "mtime_min", "mtime_max", "inicio_epoch")},
                   "B": {k: fb.get(k) for k in ("archivos", "anteriores_al_inicio", "mtime_min", "mtime_max", "inicio_epoch")}},
        "caches": cach,
        "corrida_valida": valida,
        "todo_como_se_predijo": all(x["como_se_predijo"] for x in ver.values()),
    }
    (ev / "TC022a.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    for k, x in ver.items():
        print(f"{k:8} pred: {x['pred']:40} obs: {x['obs']}")
    print("corrida válida:", valida, "· todo como se predijo:", res["todo_como_se_predijo"])
    return 0 if valida else 1


if __name__ == "__main__":
    sys.exit(main())
