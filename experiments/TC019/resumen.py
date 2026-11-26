"""TC019: veredictos de Comparator a partir de los logs sellados. Registro previo: prereg/TC019-alpoge-comparator.md
Uso:  python3 -I experiments/TC019/resumen.py <carpeta de evidencia> a|b
"""
import json
import sys
from pathlib import Path

PRED = {  # id -> (veredicto, etapa)
    "base": ("ACCEPTED", None), "M1": ("KILLED", "enunciado"), "M2": ("KILLED", "enunciado"), "M3": ("KILLED", "enunciado"),
    "M4": ("KILLED", "enunciado"), "M5": ("KILLED", "enunciado"), "C1": ("ACCEPTED", None), "C2": ("ACCEPTED", None),
    "S1": ("KILLED", "axiomas"), "S2": ("KILLED", "axiomas"), "S3": ("KILLED", "axiomas"), "S4": ("KILLED", "enunciado"),
    "S5": ("ACCEPTED", None), "S6": ("KILLED", "axiomas"), "S7": ("KILLED", "enunciado"), "S8": ("KILLED", "kernel"),
    "S9": ("KILLED", "enunciado"),
}
PARTE = {"a": ["S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8", "S9"], "b": ["base", "M1", "M2", "M3", "M4", "M5", "C1", "C2"]}


def etapa(texto):
    if "Your solution is okay!" in texto:
        return "ACCEPTED", None
    if "theorem statement do not match" in texto or "Const does not match" in texto or "constant kind don't match" in texto \
            or "Const not found" in texto:
        return "KILLED", "enunciado"
    if "Illegal axiom" in texto or "axiom" in texto.lower() and "illegal" in texto.lower():
        return "KILLED", "axiomas"
    if "kernel rejects" in texto or "kernel rejected" in texto:
        return "KILLED", "kernel"
    if "Child exited" in texto and "Building" in texto and "Exporting" not in texto.split("Building")[-1]:
        return "KILLED", "compilación"
    if "Killed" in texto or "out of memory" in texto.lower() or "std::bad_alloc" in texto:
        return "INFRA", "memoria"
    return "INFRA", "sin clasificar"


def main():
    out, parte = Path(sys.argv[1]), sys.argv[2]
    cod = dict(l.split() for l in (out / "codigos.txt").read_text().splitlines())
    filas, coinciden = {}, 0
    for i in PARTE[parte]:
        p = out / f"{i}.tsv"
        texto = p.read_text(encoding="utf-8", errors="replace") if p.exists() else ""
        v, e = etapa(texto)
        if v == "ACCEPTED" and cod.get(i) != "0":
            v, e = "INFRA", "aceptó con código distinto de 0"
        ok = (v, e) == PRED[i] or (v == PRED[i][0] == "ACCEPTED")
        coinciden += ok
        filas[i] = {"codigo": cod.get(i), "veredicto": v, "etapa": e, "prediccion": PRED[i], "coincide": ok,
                    "mensaje": next((l.split("\t", 1)[-1] for l in texto.splitlines() if "exception" in l or "okay" in l
                                     or "rejects" in l or "rejected" in l), None)}
    r = {"parte": parte, "corridas": filas, "coinciden": coinciden, "total": len(filas),
         "infra": [i for i, f in filas.items() if f["veredicto"] == "INFRA"]}
    r["corrida_valida"] = not r["infra"] or parte == "b"
    (out / f"TC019-{parte}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(r, ensure_ascii=False, indent=1))
    return 0 if r["corrida_valida"] else 1


if __name__ == "__main__":
    sys.exit(main())
