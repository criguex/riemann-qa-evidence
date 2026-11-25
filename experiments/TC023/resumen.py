"""TC023: veredictos a partir de los registros sellados. Registro previo: prereg/TC023-alpoge-es-la-zeta.md.

Uso:  python3 -I experiments/TC023/resumen.py <carpeta de evidencia>
Escribe TC023.json y sale con 0 si todo salió como se predijo, con 1 si no. Un teorema cuenta solo si
el archivo compiló desde la fuente (paso «lean», exit 0, sin «error:»), la guarda dijo OK y su
#print axioms es exactamente {propext, Classical.choice, Quot.sound}.
"""
import json
import re
import sys
from pathlib import Path

ESTANDAR = {"propext", "Classical.choice", "Quot.sound"}
AX = re.compile(r"'([^']+)' depends on axioms: \[([^\]]*)\]")
GUARDA = re.compile(r"guard_alpoge: (\S+) OK")
LEAN = {
    "L1": ["TC023.l1_modulo_uno"],
    "L2": ["TC023.l2_no_se_anula_en_uno"],
    "L3": ["TC023.l3_serie", "TC023.l3_serie_L"],
    "L4": ["TC023.l4_euler"],
    "L5": ["TC023.l5_unicidad", "TC023.l5_zeta_cumple"],
    "L6": ["TC023.l6_zeta_dos", "TC023.l6_zeta_cuatro", "TC023.l6_zeta_cero", "TC023.l6_zeta_neg_uno",
           "TC023.l6_zeta_neg_dos", "TC023.l6_residuo", "TC023.l6_basura"],
    "L7": ["TC023.l7_trivial"],
}


def filas(p):
    if not p.is_file():
        return []
    return [l.partition("\t")[2] for l in p.read_text(encoding="utf-8", errors="replace").splitlines()
            if "\t" in l and not l.startswith("# ")]


def main():
    ev = Path(sys.argv[1])
    codigos = {k: int(v) for k, v in (l.split() for l in (ev / "codigos.txt").read_text().splitlines() if l.strip())}
    lean = filas(ev / "lean.tsv")
    axiomas = {m.group(1): {a.strip() for a in m.group(2).split(",") if a.strip()} for l in lean for m in [AX.search(l)] if m}
    guardas = {m.group(1) for l in lean for m in [GUARDA.search(l)] if m}
    errores = [l for l in lean if re.search(r"(^|\s)error:", l)]

    def vale(n):
        return codigos.get("lean") == 0 and not errores and axiomas.get(n) == ESTANDAR and n in guardas

    num = json.loads((ev / "numeros.json").read_text()) if (ev / "numeros.json").is_file() else {}
    v = {}
    for k, ns in LEAN.items():
        v[k] = {"pred": "PASS", "obs": "PASS" if all(vale(n) for n in ns) else "FAIL", "teoremas": ns}
    v["MZ1"] = {"pred": "KILLED", "obs": "KILLED" if vale("TC023.mz1_refutado") else "SURVIVED"}
    v["MZ2"] = {"pred": "KILLED", "obs": "KILLED" if vale("TC023.mz2_sin_derivabilidad_es_falso") else "SURVIVED"}
    for k in ("F1", "F2", "F3", "F4"):
        v[k] = {"pred": "PASS", "obs": num.get(f"{k}_veredicto", "NO_CORRIO")}
    for k, m in num.get("mutantes", {}).items():
        v[k] = {"pred": m["prediccion"], "obs": m["veredicto"]}
    for k in v:
        v[k]["como_se_predijo"] = v[k]["obs"] == v[k]["pred"]
    no_estandar = {k: sorted(a) for k, a in axiomas.items() if a != ESTANDAR}
    res = {"codigos": codigos, "veredictos": v, "axiomas": {k: sorted(a) for k, a in axiomas.items()},
           "axiomas_no_estandar": no_estandar, "guardas_ok": sorted(guardas), "errores_en_lean": errores,
           "F3_dif_max": num.get("F3", {}).get("dif_max"),
           "todo_como_se_predijo": all(x["como_se_predijo"] for x in v.values()) and not no_estandar
                                   and codigos.get("build") == 0}
    (ev / "TC023.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    for k, x in v.items():
        print(f"{k:5} predicho {x['pred']:9} observado {x['obs']:9} {'✓' if x['como_se_predijo'] else '✗'}")
    print("axiomas fuera de lo estándar:", no_estandar or "ninguno", "·", len(axiomas), "teoremas auditados ·", len(guardas), "guardas OK")
    print("todo como se predijo:", res["todo_como_se_predijo"])
    return 0 if res["todo_como_se_predijo"] else 1


if __name__ == "__main__":
    sys.exit(main())
