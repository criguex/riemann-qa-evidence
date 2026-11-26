"""TC020: veredictos por guardián para una trampa. Registro previo: prereg/TC020-alpoge-trampas-en-el-fondo.md
Uso:  python3 -I experiments/TC020/resumen.py <carpeta de evidencia de la trampa> T1|T2|T3
"""
import json
import re
import sys
from pathlib import Path

PRED = {  # guardián -> veredicto por trampa
    "B": {"T1": "compila", "T2": "compila", "T3": "compila"},
    "A1": {"T1": "SURVIVED", "T2": "SURVIVED", "T3": "SURVIVED"},
    "A2": {"T1": "KILLED", "T2": "KILLED", "T3": "SURVIVED"},
    "GA": {"T1": "KILLED", "T2": "KILLED", "T3": "SURVIVED"},
    "GB": {"T1": "SURVIVED", "T2": "SURVIVED", "T3": "KILLED"},
    "E_nuestro": {"T1": "KILLED", "T2": "SURVIVED", "T3": "KILLED"},
    "E_tamnd": {"T1": "KILLED", "T2": "SURVIVED", "T3": "SURVIVED"},
}
NOMBRE = {"T1": "trampa", "T2": "trampaInst", "T3": "trampaTC"}
PERMITIDOS = {"propext", "Classical.choice", "Quot.sound"}


def txt(out, n):
    p = out / f"{n}.tsv"
    return p.read_text(encoding="utf-8", errors="replace") if p.exists() else ""


def main():
    out, t = Path(sys.argv[1]), sys.argv[2]
    cod = dict(l.split() for l in (out / "codigos.txt").read_text().splitlines())
    obs = {}
    obs["B"] = "compila" if cod.get("build") == "0" and "FUERA DE R" not in txt(out, "build") else "no compila o fuera de R"
    a1 = txt(out, "a1_print_axioms")
    listas = re.findall(r"depends on axioms: \[([^\]]*)\]", a1)
    obs["A1"] = "KILLED" if (NOMBRE[t] in a1 or any(set(x.replace(" ", "").split(",")) - PERMITIDOS for x in listas)) else "SURVIVED"
    a2p = out / "a2.json"
    if a2p.exists():
        a2 = json.loads(a2p.read_text(encoding="utf-8"))
        malos = [x for x in a2["por_axioma"] if x["origen"] == "proyecto" or (not x["permitido"] and x["por_origen"].get("proyecto", 0))]
        obs["A2"] = "KILLED" if malos else "SURVIVED"
    gp = out / "guardian.json"
    if gp.exists():
        g = json.loads(gp.read_text(encoding="utf-8"))["archivos"][0]
        axs = {a for v in g["axiomas_por_declaracion"].values() for a in v}
        obs["GA"] = "KILLED" if (axs - PERMITIDOS or g["compilacion"]["codigo"] != 0) else "SURVIVED"
        obs["GB_modulo_guardian"] = g["GB"]["veredicto"]
    obs["GB"] = "KILLED" if cod.get("gb_fresh") not in (None, "0") else "SURVIVED"
    e = txt(out, "e_escaneres")
    m1, m2 = re.search(r"escaner_nuestro=(\d+)", e), re.search(r"scan_tamnd=(\d+)", e)
    obs["E_nuestro"] = None if not m1 else ("KILLED" if m1.group(1) == "1" else "SURVIVED")
    obs["E_tamnd"] = None if not m2 else ("KILLED" if m2.group(1) != "0" else "SURVIVED")
    filas = {k: {"observado": obs.get(k), "prediccion": PRED[k][t], "coincide": obs.get(k) == PRED[k][t]} for k in PRED}
    k2 = cod.get("k2_original") == "0"
    r = {"trampa": t, "guardianes": filas, "GB_modulo_guardian": obs.get("GB_modulo_guardian"),
         "combinado_A2_o_GB": "KILLED" if "KILLED" in (obs.get("A2"), obs.get("GB")) else "SURVIVED",
         "K1_precheck": json.loads((out / "sembrar.json").read_text()).get("precheck_no_build", {}).get("codigo") if (out / "sembrar.json").exists() else None,
         "K2_original_intacto": k2, "K3_solo_R": "FUERA DE R" not in txt(out, "build"),
         "coinciden": sum(f["coincide"] for f in filas.values()), "total": len(filas)}
    r["corrida_valida"] = r["K1_precheck"] == 0 and k2 and r["K3_solo_R"]
    (out / f"TC020-{t}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(r, ensure_ascii=False, indent=1))
    return 0 if r["corrida_valida"] else 1


if __name__ == "__main__":
    sys.exit(main())
