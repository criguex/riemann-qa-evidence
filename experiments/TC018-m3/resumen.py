"""TC018-m3: veredicto de M3d y M3 a partir de los registros sellados.
Registro previo: prereg/TC018-m3-caso-N-mayor-que-1.md.

Uso:  python3 -I experiments/TC018-m3/resumen.py <carpeta de evidencia> <fuente M3N.lean>
Escribe TC018-m3.json y sale con 0 si todo salió como se predijo en el registro, con 1 si no.
Un teorema cuenta solo si (1) el archivo compiló desde la fuente (paso «m3n», exit 0, sin «error:»),
(2) la guarda #guard_alpoge dijo OK para él y (3) su #print axioms es exactamente
{propext, Classical.choice, Quot.sound}. Además la fuente no puede tener sorry, admit,
native_decide, decide ni declaraciones axiom.
"""
import json
import re
import sys
from pathlib import Path

ESTANDAR = {"propext", "Classical.choice", "Quot.sound"}
AX = re.compile(r"'([^']+)' depends on axioms: \[([^\]]*)\]")
GUARDA = re.compile(r"guard_alpoge: (\S+) OK")
PROHIBIDO = re.compile(r"\b(sorry|admit|native_decide|decide|axiom)\b")
TEOREMAS = {
    "F": "TC018.M3N.valor_basura",
    "F_complejo": "TC018.M3N.valor_basura_complejo",
    "positivo": "TC018.M3N.valor_pos",
    "M3d": "TC018.M3N.m3d_valor_basura_ne_cero",
    "M3": "TC018.M3N.m3_equivalente",
}


def leer(p):
    if not p.is_file():
        return None, []
    meta, filas = {}, []
    for l in p.read_text(encoding="utf-8", errors="replace").splitlines():
        if l.startswith("# "):
            k, _, v = l[2:].partition("\t")
            meta[k] = v
        elif "\t" in l:
            filas.append(l.partition("\t")[2])
    return meta, filas


def sin_comentarios(texto):
    texto = re.sub(r"/-.*?-/", " ", texto, flags=re.S)
    return "\n".join(l.split("--", 1)[0] for l in texto.splitlines())


def main():
    ev, fuente = Path(sys.argv[1]), Path(sys.argv[2])
    codigos = dict(l.split() for l in (ev / "codigos.txt").read_text().splitlines() if l.strip())
    codigos = {k: int(v) for k, v in codigos.items()}
    _, salida = leer(ev / "m3n.tsv")
    axiomas = {m.group(1): {a.strip() for a in m.group(2).split(",") if a.strip()} for l in salida for m in [AX.search(l)] if m}
    guardas = {m.group(1) for l in salida for m in [GUARDA.search(l)] if m}
    errores = [l for l in salida if re.search(r"(^|\s)error:", l)]
    prohibidos = sorted({m.group(1) for m in PROHIBIDO.finditer(sin_comentarios(fuente.read_text(encoding="utf-8")))})

    def vale(nombre):
        return (codigos.get("build") == 0 and codigos.get("m3n") == 0 and not errores and not prohibidos
                and axiomas.get(nombre) == ESTANDAR and nombre in guardas)

    v = {
        "F": {"pred": "Demostrada", "obs": "Demostrada" if vale(TEOREMAS["F"]) and vale(TEOREMAS["F_complejo"]) else "SIN DECIDIR"},
        "M3d": {"pred": "Demostrado",
                "obs": "Demostrado" if vale(TEOREMAS["M3d"]) and vale(TEOREMAS["positivo"]) else "INDECIDIDO en Lean"},
        "M3": {"pred": "EQUIVALENT demostrado", "obs": "EQUIVALENT demostrado" if vale(TEOREMAS["M3"]) else "INDECIDIDO en Lean"},
    }
    for k in v:
        v[k]["como_se_predijo"] = v[k]["obs"] == v[k]["pred"]
    no_estandar = {k: sorted(a) for k, a in axiomas.items() if a != ESTANDAR}
    res = {"codigos": codigos, "veredictos": v, "teoremas": TEOREMAS,
           "axiomas": {k: sorted(a) for k, a in axiomas.items()}, "axiomas_no_estandar": no_estandar,
           "guardas_ok": sorted(guardas), "auditados_sin_guarda": sorted(set(axiomas) - guardas),
           "errores": errores, "palabras_prohibidas_en_la_fuente": prohibidos,
           "todo_como_se_predijo": all(x["como_se_predijo"] for x in v.values()) and not no_estandar
           and set(axiomas) <= guardas and set(TEOREMAS.values()) <= set(axiomas)}
    (ev / "TC018-m3.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{'caso':5} {'predicho':24} {'observado':24}")
    for k, x in v.items():
        print(f"{k:5} {x['pred']:24} {x['obs']:24} {'✓' if x['como_se_predijo'] else '✗'}")
    print("axiomas fuera de lo estándar:", no_estandar or "ninguno", "·", len(axiomas), "teoremas auditados ·",
          len(guardas), "guardas OK · palabras prohibidas en la fuente:", prohibidos or "ninguna")
    print("todo como se predijo:", res["todo_como_se_predijo"])
    return 0 if res["todo_como_se_predijo"] else 1


if __name__ == "__main__":
    sys.exit(main())
