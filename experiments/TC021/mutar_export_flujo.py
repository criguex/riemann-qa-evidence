#!/usr/bin/env python3
"""TC021: la misma mutación que mutate_export.py, pero leyendo el export en flujo.

Registro previo: prereg/TC021-alpoge-kernel-independiente.md

mutate_export.py carga el export entero en memoria (en la Mac mini, 4,8 GB de RSS y 274 s para un export
de 362 MB). El export de la prueba de Alpöge es mucho más grande, así que aquí se hace lo mismo en dos
pasadas sin cargarlo:
  1. Se leen los nombres ("in") y los teoremas ("thm"); se ubica la línea del teorema TARGET y la de WRONG,
     y se comprueba que los "ie" (expresiones) son 0, 1, 2, … sin huecos (así «la expresión existe antes
     del final» es «su id es menor que el número de expresiones»).
  2. Se escriben dos archivos: la base, con la línea de TARGET movida al final, y el mutante, igual pero con
     el "value" de TARGET cambiado por el de WRONG. Las demás líneas se copian sin tocar.
Las comprobaciones son las de mutate_export.py: dos teoremas, de tipos distintos, valores distintos y
existentes, y "all" de TARGET igual a [TARGET]. Diferencia: aquí las líneas no se vuelven a serializar,
así que los bytes no son los de mutate_export.py; los registros (JSON leído) sí deben ser iguales
(--comparar-con lo comprueba).
Uso: mutar_export_flujo.py --input E --baseline-output B --output M [--target T --wrong W] [--comparar-con B2 M2]
"""
import argparse
import json
import sys
from pathlib import Path


def nombres_y_teoremas(ruta, target, wrong):
    partes, encontrados, n_ie, n_lineas = {}, {}, 0, 0
    with open(ruta, "rb") as f:
        primera = json.loads(f.readline())
        if primera.get("meta", {}).get("format", {}).get("version") != "3.1.0":
            raise ValueError("se esperaba el formato 3.1.0 de lean4export")
        n_lineas = 1
        for i, linea in enumerate(f, start=1):
            n_lineas += 1
            if linea.startswith(b'{"in":'):
                r = json.loads(linea)
                if "str" in r and isinstance(r["str"], dict):
                    padre = partes.get(r["str"].get("pre", 0), "")
                    partes[r["in"]] = f"{padre}.{r['str']['str']}" if padre else r["str"]["str"]
                elif "num" in r and r["num"].get("pre") in partes:
                    partes[r["in"]] = f"{partes[r['num']['pre']]}.{r['num']['i']}"
                continue
            if b'"ie":' in linea:
                r = json.loads(linea)
                if r["ie"] != n_ie:
                    raise ValueError(f"los ids de expresión no son consecutivos en la línea {i + 1}: {r['ie']} != {n_ie}")
                n_ie += 1
                continue
            if linea.startswith(b'{"thm":'):
                r = json.loads(linea)
                nombre = partes.get(r["thm"]["name"])
                if nombre in (target, wrong):
                    if nombre in encontrados:
                        raise ValueError(f"teorema duplicado: {nombre}")
                    encontrados[nombre] = (i, r["thm"], n_ie)
    return encontrados, n_ie, n_lineas


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--input", required=True, type=Path)
    ap.add_argument("--baseline-output", required=True, type=Path)
    ap.add_argument("--output", required=True, type=Path)
    ap.add_argument("--target", default="target")
    ap.add_argument("--wrong", default="wrong")
    ap.add_argument("--comparar-con", nargs=2, type=Path, metavar=("BASE", "MUTANTE"),
                    help="salidas de mutate_export.py para comprobar que los registros son los mismos")
    a = ap.parse_args()
    if a.output.exists() or a.baseline_output.exists():
        ap.error("una salida ya existe; no se sobrescribe evidencia")
    enc, n_ie, n_lineas = nombres_y_teoremas(a.input, a.target, a.wrong)
    if set(enc) != {a.target, a.wrong}:
        raise SystemExit(f"se esperaban los teoremas {a.target!r} y {a.wrong!r}; encontrados {sorted(enc)}")
    i_t, t, _ = enc[a.target]
    _, w, _ = enc[a.wrong]
    if t["type"] == w["type"]:
        raise SystemExit("los tipos son iguales: la mutación no probaría el chequeo de tipos")
    if t["value"] == w["value"]:
        raise SystemExit("los valores son iguales")
    if not (0 <= t["value"] < n_ie and 0 <= w["value"] < n_ie and 0 <= t["type"] < n_ie):
        raise SystemExit("un valor o tipo apunta a una expresión que no existe")
    if t.get("all") != [t["name"]]:
        raise SystemExit("el 'all' de TARGET no es [TARGET]")
    mut = json.loads(json.dumps({"thm": t}))
    mut["thm"]["value"] = w["value"]
    linea_t = None
    a.baseline_output.parent.mkdir(parents=True, exist_ok=True)
    a.output.parent.mkdir(parents=True, exist_ok=True)
    with open(a.input, "rb") as f, open(a.baseline_output, "wb") as b, open(a.output, "wb") as m:
        for i, linea in enumerate(f):
            if i == i_t:
                linea_t = linea if linea.endswith(b"\n") else linea + b"\n"
                continue
            b.write(linea if linea.endswith(b"\n") else linea + b"\n")
            m.write(linea if linea.endswith(b"\n") else linea + b"\n")
        b.write(linea_t)
        m.write((json.dumps(mut, separators=(",", ":"), ensure_ascii=False) + "\n").encode("utf-8"))
    info = {"result": "MUTATED_TYPE_MISMATCH", "lineas": n_lineas, "expresiones": n_ie, "target": a.target,
            "wrong": a.wrong, "target_type": t["type"], "original_value": t["value"],
            "replacement_value": w["value"], "wrong_type": w["type"]}
    if a.comparar_con:
        iguales = True
        for propio, ajeno in ((a.baseline_output, a.comparar_con[0]), (a.output, a.comparar_con[1])):
            with open(propio, "rb") as x, open(ajeno, "rb") as y:
                for lx, ly in zip(x, y):
                    if json.loads(lx) != json.loads(ly):
                        iguales = False
                        break
                if x.readline() or y.readline():
                    iguales = False
        info["registros_iguales_a_mutate_export"] = iguales
        if not iguales:
            print(json.dumps(info, sort_keys=True))
            return 1
    print(json.dumps(info, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
