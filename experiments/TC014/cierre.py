"""TC014: cifras y cierre de imports de la prueba de Alpöge.

Registro previo: prereg/TC014-alpoge-cifras-y-cierre-de-imports.md
Uso:  python3 -I experiments/TC014/cierre.py --src <lean/src> --json evidence/TC014/TC014.json
"""
import argparse
import json
import re
import sys
import tempfile
from collections import deque
from pathlib import Path

EXTERNOS = ("Mathlib", "Lean", "Init", "Std", "Batteries", "Aesop", "Qq", "Plausible",
            "ProofWidgets", "ImportGraph", "LeanSearchClient", "Cli")
RX_IMPORT = re.compile(r"^(?:public\s+|private\s+)?(?:meta\s+)?import\s+(\S+)")
RX_DECL = re.compile(r"^\s*(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|noncomputable|partial|nonrec|unsafe|scoped|local)\s+)*"
                     r"(?:theorem|lemma|def|abbrev|instance|structure|class|inductive|opaque)\b")


def leer(src):
    """modulo -> (imports, lineas, declaraciones) de cada .lean bajo src."""
    mods = {}
    for p in Path(src).rglob("*.lean"):
        mod = ".".join(p.relative_to(src).with_suffix("").parts)
        texto = p.read_bytes().decode("utf-8", errors="replace")
        imports = []
        for linea in texto.splitlines():
            s = linea.strip()
            if not s or s.startswith("--"):
                continue
            m = RX_IMPORT.match(s)
            if m:
                imports.append(m.group(1))
            elif s.startswith("/-") or s.startswith("module") or s.startswith("prelude"):
                continue
            else:
                break  # los imports van todos al inicio
        decl = sum(1 for l in texto.splitlines() if RX_DECL.match(l))
        mods[mod] = (imports, texto.count("\n"), decl)
    return mods


def cierre(mods, raices):
    vistos, externos, sin_resolver = set(), set(), set()
    cola = deque(r for r in raices if r in mods)
    vistos.update(cola)
    while cola:
        m = cola.popleft()
        for i in mods[m][0]:
            if i in mods:
                if i not in vistos:
                    vistos.add(i)
                    cola.append(i)
            elif i.split(".")[0] in EXTERNOS:
                externos.add(i.split(".")[0])
            else:
                sin_resolver.add((m, i))
    return vistos, externos, sin_resolver


def sin_resolver_global(mods):
    return sorted((m, i) for m, (imps, _, _) in mods.items() for i in imps
                  if i not in mods and i.split(".")[0] not in EXTERNOS)


def control_c1():
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        arbol = {"A": "import B\nimport C\n", "B": "import D\n", "C": "", "D": "import Mathlib\n", "E": "", "F": "import NoExiste\n"}
        for k, v in arbol.items():
            (d / f"{k}.lean").write_text(v + "theorem x : True := trivial\n", encoding="utf-8")
        mods = leer(d)
        v, _, _ = cierre(mods, ["A"])
        sr = sin_resolver_global(mods)
        ok = v == {"A", "B", "C", "D"} and sr == [("F", "NoExiste")]
        return {"cierre_A": sorted(v), "sin_resolver": sr, "ok": ok}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--json", required=True)
    a = ap.parse_args()
    src = Path(a.src)
    out = {"C1": control_c1()}
    mods = leer(src)
    total_lineas = sum(x[1] for x in mods.values())
    total_decl = sum(x[2] for x in mods.values())
    v, ext, sr = cierre(mods, ["Main", "Statements"])
    srg = sin_resolver_global(mods)
    cut = "Formalism.HermitianCurvature.HermitianCurvatureProofs.CutCptCopy"
    fuera = sorted(set(mods) - v)
    por_lib = {}
    for m in fuera:
        por_lib[m.split(".")[0]] = por_lib.get(m.split(".")[0], 0) + 1
    out.update({
        "H1": {"archivos": len(mods), "lineas": total_lineas, "veredicto": "PASS" if (len(mods), total_lineas) == (175187, 17374215) else "FAIL"},
        "H2": {"declaraciones_textuales": total_decl, "veredicto": "PASS" if 900_000 <= total_decl <= 1_200_000 else "FAIL"},
        "H3": {"sin_resolver": len(srg), "ejemplos": srg[:10], "veredicto": "PASS" if not srg else "FAIL"},
        "H4": {"cierre_main": len(v), "fuera_del_cierre": len(fuera), "fuera_por_libreria": por_lib,
               "lineas_en_cierre": sum(mods[m][1] for m in v), "decl_en_cierre": sum(mods[m][2] for m in v),
               "externos": sorted(ext), "veredicto": "PASS" if len(v) < len(mods) else "FAIL"},
        "H5": {"CutCptCopy_en_cierre": cut in v, "veredicto": "PASS" if cut in v else "FAIL"},
    })
    # C2 y C3: mutantes sobre Main.lean en memoria (mismo parser, otra entrada)
    imps_main = mods["Main"][0]
    m2 = dict(mods)
    m2["Main"] = ([i for i in imps_main if i != "Supplements.Kernels.MainTheoremsAll"],) + mods["Main"][1:]
    v2, _, _ = cierre(m2, ["Main", "Statements"])
    out["C2"] = {"cierre": sorted(v2), "ok": v2 == {"Main", "Statements"}}
    m3 = dict(mods)
    m3["Main"] = (imps_main + ["Supplements.NoExiste"],) + mods["Main"][1:]
    out["C3"] = {"sin_resolver": len(sin_resolver_global(m3)), "ok": len(sin_resolver_global(m3)) == len(srg) + 1}
    Path(a.json).parent.mkdir(parents=True, exist_ok=True)
    Path(a.json).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: (v.get("veredicto") or v.get("ok")) for k, v in out.items()}, ensure_ascii=False))
    print(json.dumps({"H4": {k: out["H4"][k] for k in ("cierre_main", "fuera_del_cierre", "fuera_por_libreria", "lineas_en_cierre", "decl_en_cierre")},
                      "H2": total_decl}, ensure_ascii=False))
    controles_ok = out["C1"]["ok"] and out["C2"]["ok"] and out["C3"]["ok"]
    return 0 if controles_ok else 2


if __name__ == "__main__":
    sys.exit(main())
