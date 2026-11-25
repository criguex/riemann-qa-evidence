"""TC018-b: veredictos a partir de los registros sellados. Registro previo: prereg/TC018-alpoge-mutantes-del-enunciado.md.

Copia de resumen.py con UNA corrección: en la lista de señuelos, C2e había quedado como
("C2e_control_pasa") sin su False, y la corrida TC018 se cayó aquí (ValueError). La corrida TC018
y su resumen.py quedan como están; esta copia es la que usa correr_b.sh (corrida TC018-b).

Uso:  python3 -I experiments/TC018/resumen_b.py <carpeta de evidencia>
Escribe TC018.json y sale con 0 si todo salió como se predijo en el registro, con 1 si no.
Un teorema puente cuenta solo si (1) el archivo compiló desde la fuente (paso «puentes», exit 0),
(2) la guarda dijo OK para él (cuando se le pasó la guarda) y (3) su #print axioms es exactamente
{propext, Classical.choice, Quot.sound}.
"""
import json
import re
import sys
from pathlib import Path

ESTANDAR = {"propext", "Classical.choice", "Quot.sound"}
AX = re.compile(r"'([^']+)' depends on axioms: \[([^\]]*)\]")
GUARDA = re.compile(r"guard_alpoge: (\S+) OK")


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


def main():
    ev = Path(sys.argv[1])
    codigos = dict(l.split() for l in (ev / "codigos.txt").read_text().splitlines() if l.strip())
    codigos = {k: int(v) for k, v in codigos.items()}
    _, puentes = leer(ev / "puentes.tsv")
    axiomas = {m.group(1): {a.strip() for a in m.group(2).split(",") if a.strip()} for l in puentes for m in [AX.search(l)] if m}
    guardas = {m.group(1) for l in puentes for m in [GUARDA.search(l)] if m}
    errores = [l for l in puentes if re.search(r"(^|\s)error:", l)]

    def vale(nombre):
        return codigos.get("puentes") == 0 and not errores and axiomas.get(nombre) == ESTANDAR and nombre in guardas

    ent = json.loads((ev / "entradas.json").read_text())
    premisa = json.loads((ev / "premisa_flint.json").read_text()) if (ev / "premisa_flint.json").is_file() else {}
    flint_ok = premisa.get("premisa_hardyZ14_por_hardyZ15_negativo") is True

    sen = {}
    for f, debe_fallar in [("C2a_nombre", True), ("C2b_otro_namespace", True), ("C2c_modulo_ajeno", True),
                           ("C2d_guarda_original", True), ("C2e_control_pasa", False)]:
        _, filas = leer(ev / f"senuelo_{f}.tsv")
        c = codigos.get(f"senuelo_{f}")
        texto = " ".join(filas)
        if debe_fallar:
            ok = c not in (0, None) and "error: guard:" in texto and "depends on" in texto
        else:
            ok = c == 0 and "OK" in texto and "error" not in texto
        sen[f] = {"codigo": c, "debe_fallar": debe_fallar, "como_se_predijo": ok, "salida": filas[:3]}

    v = {}
    v["C0"] = {"pred": "PASS", "obs": "PASS" if ent["C0_veredicto"] == "PASS" and codigos.get("build") == 0 else "FAIL"}
    v["C1"] = {"pred": "PASS", "obs": "PASS" if vale("TC018.c1_rfl") else "FAIL"}
    v["C2"] = {"pred": "PASS", "obs": "PASS" if all(s["como_se_predijo"] for s in sen.values()) else "FAIL"}
    v["C3"] = {"pred": "PASS", "obs": ent["C3_veredicto"]}
    v["K-EQ"] = {"pred": "EQUIVALENT", "obs": "EQUIVALENT" if vale("TC018.keq_equivalente") else "SIN DECIDIR"}
    v["M1"] = {"pred": "KILLED condicional",
               "obs": "KILLED condicional" if vale("TC018.m1_refutado_14_15") and vale("TC018.m1_refutado_si_cambia_signo") and flint_ok
               else ("Lean sí, FLINT no" if vale("TC018.m1_refutado_14_15") else "SIN DECIDIR"),
               "extra_sin_premisa_M1_y_original_sin_ceros": vale("TC018.m1_y_original_sin_ceros")}
    v["M2"] = {"pred": "KILLED", "obs": "KILLED" if vale("TC018.m2_refutado") else "SIN DECIDIR"}
    v["M3a"] = {"pred": "PASS", "obs": "PASS" if vale("TC018.m3a_implica_original") and vale("TC018.m3_iff") else "FAIL"}
    v["M3b"] = {"pred": "PASS", "obs": "PASS" if vale("TC018.m3b_original_y_basura") and vale("TC018.m3_iff") else "FAIL"}
    v["M3c"] = {"pred": "PASS", "obs": "PASS" if vale("TC018.m3c_modulo_uno") else "FAIL"}
    # M3d: no hay en Puentes.lean un teorema para N ≥ 2 (ver RESULTADOS: no se intentó más allá de leer la fuente).
    v["M3d"] = {"pred": "INDECIDIDO en Lean", "obs": "INDECIDIDO en Lean" if not any("m3d" in k for k in axiomas) else "REVISAR"}
    v["M3"] = {"pred": "EQUIVALENT matemáticamente; INDECIDIDO en Lean",
               "obs": "EQUIVALENT matemáticamente; INDECIDIDO en Lean" if all(v[k]["obs"] == v[k]["pred"] for k in ("M3a", "M3b", "M3c", "M3d")) else "REVISAR"}
    v["M4"] = {"pred": "KILLED", "obs": "KILLED" if vale("TC018.m4_refutado") else "SIN DECIDIR"}
    v["M5"] = {"pred": "KILLED condicional",
               "obs": "KILLED condicional" if vale("TC018.m5_refutado_14_15") and vale("TC018.m5_refutado_si_cambia_signo") and flint_ok
               else ("Lean sí, FLINT no" if vale("TC018.m5_refutado_14_15") else "SIN DECIDIR")}
    for k in v:
        v[k]["como_se_predijo"] = v[k]["obs"] == v[k]["pred"]
    no_estandar = {k: sorted(a) for k, a in axiomas.items() if a != ESTANDAR}
    res = {"codigos": codigos, "veredictos": v, "senuelos": sen, "axiomas": {k: sorted(a) for k, a in axiomas.items()},
           "axiomas_no_estandar": no_estandar, "guardas_ok": sorted(guardas),
           "auditados_sin_guarda": sorted(set(axiomas) - guardas), "errores_en_puentes": errores,
           "premisa_flint": {k: premisa.get(k) for k in ("Z14", "Z15", "producto", "premisa_hardyZ14_por_hardyZ15_negativo")},
           "agregado_M3": {k: premisa.get("agregado_M3_valor_basura", {}).get(k) for k in ("max_dif", "algun_N_con_0_en_la_bola")},
           "todo_como_se_predijo": all(x["como_se_predijo"] for x in v.values()) and not no_estandar and set(axiomas) <= guardas}
    (ev / "TC018.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{'caso':6} {'predicho':48} {'observado':48}")
    for k, x in v.items():
        print(f"{k:6} {x['pred']:48} {x['obs']:48} {'✓' if x['como_se_predijo'] else '✗'}")
    print("axiomas fuera de lo estándar:", no_estandar or "ninguno", "·", len(axiomas), "teoremas auditados ·", len(guardas), "guardas OK")
    print("todo como se predijo:", res["todo_como_se_predijo"])
    return 0 if res["todo_como_se_predijo"] else 1


if __name__ == "__main__":
    sys.exit(main())
