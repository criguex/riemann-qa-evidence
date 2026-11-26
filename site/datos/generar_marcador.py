"""Escribe site/datos/marcador.json: el marcador de las pruebas ya corridas
(A, B, B2, C y R0) leído de la evidencia commiteada, y los 12 casos del plan
externo (TC-001 … TC-012) marcados «pendiente».

Nada se escribe a mano: cada número sale de un archivo de evidence/, de un
RESULTADOS.md, del registro previo o de un documento del repo, y el script
comprueba que el texto citado esté de verdad en ese archivo. También recalcula
el SHA-256 del plan externo y de la tabla de Odlyzko y lo compara con el
registrado.

Para completar un caso del plan cuando exista su resultado, escribe
site/datos/tc_resultados.json con una lista de objetos {"id": "TC-005",
"estado": "hecha", "total": 3, "atrapadas": 3, "resumen": "…",
"fuente": "experiments/…/RESULTADOS.md"} (estado: hecha, invalida o bloqueada;
total y atrapadas son opcionales y van juntos) y corre
    bash site/datos/generar_todo.sh
que le pasa ese archivo a este script (--tc) y reescribe SHA256SUMS.txt.
El script valida que el caso exista, que la fuente esté en el repo y que
atrapadas ≤ total; si algo falla, se detiene sin escribir nada.

Uso: /home/user/venv-rh/bin/python -I site/datos/generar_marcador.py
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comun import DATOS, RAIZ, escribir_json, generador, leer_json, rel, sha256  # noqa: E402

LEIDOS = {}


def leer(ruta_rel):
    ruta = RAIZ / ruta_rel
    LEIDOS[ruta_rel] = sha256(ruta)
    return ruta.read_text(encoding="utf-8")


def json_de(ruta_rel):
    return json.loads(leer(ruta_rel))


def cita(ruta_rel, texto):
    """Devuelve el texto citado tras comprobar que está en el archivo."""
    if texto not in leer(ruta_rel):
        raise SystemExit(f"no encuentro «{texto}» en {ruta_rel}")
    return {"texto": texto, "fuente": ruta_rel}


def fila_tabla(ruta_rel, primera_celda):
    """Celdas de la fila de una tabla Markdown que empieza con `primera_celda`."""
    for linea in leer(ruta_rel).splitlines():
        celdas = [c.strip() for c in linea.strip().strip("|").split(" | ")]
        if linea.startswith("|") and celdas[0] == primera_celda:
            return celdas
    raise SystemExit(f"no encuentro la fila «{primera_celda}» en {ruta_rel}")


def sin_markdown(texto):
    return re.sub(r"\*\*|`|\[|\]\([^)]*\)", "", texto)


def prueba_a():
    real = json_de("evidence/A/real.json")
    codigos = dict(l.split(" exit=") for l in leer("evidence/A/codigos.txt").split("\n") if " exit=" in l)
    controles = []
    for c in ("C1", "C2", "C3"):
        datos = json_de(f"evidence/A/{c}.json")
        fila = fila_tabla("experiments/A/RESULTADOS.md", c)
        controles.append({
            "id": c,
            "que_se_rompio": sin_markdown(fila[1]),
            "prediccion": sin_markdown(fila[2]),
            "observado": sin_markdown(fila[3]),
            "fallos": datos["fallos"],
            "valores": datos["lineas"],
            "codigo_salida": int(codigos[c]),
            "atrapado": int(codigos[c]) != 0 and datos["fallos"] > 0,
        })
    readme = fila_tabla("README.md", "[A](experiments/A/RESULTADOS.md)")
    return {
        "id": "A",
        "pregunta": readme[1],
        "resultado_readme": sin_markdown(readme[2]),
        "estado": "hecha",
        "valida": True,
        "datos": {"ceros": real["lineas"], "fallos": real["fallos"], "peor_diferencia": real["peor_dif"],
                  "margen": real["tol"], "codigo_salida": int(codigos["real"])},
        "controles": controles,
        "marcador": {"total": len(controles), "atrapadas": sum(c["atrapado"] for c in controles),
                     "que_cuenta": "controles (errores sembrados) que el comparador detectó"},
        "fuente": ["experiments/A/RESULTADOS.md", "evidence/A/real.json", "evidence/A/codigos.txt"],
    }


def prueba_b():
    c1 = json_de("evidence/B/C1.json")
    readme = fila_tabla("README.md", "[B](experiments/B/RESULTADOS.md)")
    fila = fila_tabla("experiments/B/RESULTADOS.md", "C1 · tabla perfecta (FLINT redondeado a 9 decimales)")
    return {
        "id": "B",
        "pregunta": readme[1],
        "resultado_readme": sin_markdown(readme[2]),
        "estado": "invalida",
        "valida": False,
        "control": {"que_se_probo": fila[0], "prediccion": fila[1], "observado": sin_markdown(fila[2]),
                    "casos_por_encima": c1["cuantos_mas_que_redondeo"], "ceros": c1["ceros"],
                    "paso": c1["cuantos_mas_que_redondeo"] == 0},
        "causa": cita("experiments/B/RESULTADOS.md", "Error nuestro de diseño, no de la tabla ni de FLINT."),
        "fuente": ["experiments/B/RESULTADOS.md", "evidence/B/C1.json"],
    }


def prueba_b2():
    c1 = json_de("evidence/B2/C1.json")
    real = json_de("evidence/B2/real.json")
    readme = fila_tabla("README.md", "[B2](experiments/B2/RESULTADOS.md)")
    return {
        "id": "B2",
        "pregunta": readme[1],
        "resultado_readme": sin_markdown(readme[2]),
        "estado": "hecha",
        "valida": c1["cuantos_mas_que_redondeo"] == 0,
        "control": {"casos_por_encima": c1["cuantos_mas_que_redondeo"], "paso": c1["cuantos_mas_que_redondeo"] == 0},
        "datos": {"ceros": real["ceros"], "por_encima_del_redondeo": real["cuantos_mas_que_redondeo"],
                  "fraccion": real["fraccion_mas_que_redondeo"], "spearman_altura_error": real["spearman_n_absd"]},
        "marcador": {"total": 1, "atrapadas": 1 if c1["cuantos_mas_que_redondeo"] == 0 else 0,
                     "que_cuenta": "control de la tabla perfecta que pasó"},
        "fuente": ["experiments/B2/RESULTADOS.md", "evidence/B2/C1.json", "evidence/B2/real.json"],
    }


def prueba_c():
    prereg = "prereg/C-mutar-el-contador.md"
    base = json_de("evidence/C/ninguno.json")
    guardias = {}
    for k, nombre in (("K1", "conteo riguroso"), ("K2", "tabla"), ("K3", "precisión"), ("K4", "ubicación")):
        linea = next(l for l in leer(prereg).splitlines() if l.startswith(f"- **{k} · {nombre}:**"))
        guardias[k] = {"nombre": nombre, "regla": sin_markdown(linea.split(":**", 1)[1].strip())}
    mutantes = []
    for m in ("M1", "M2", "M3", "M4", "M5"):
        datos = json_de(f"evidence/C/{m}.json")
        fila = fila_tabla(prereg, m)
        prediccion = "SURVIVED" if "SURVIVED" in fila[2] else "KILLED"
        observado = "KILLED" if datos["guardias_que_fallan"] else "SURVIVED"
        mutantes.append({
            "id": m,
            "que_se_rompe": sin_markdown(fila[1]),
            "prediccion": prediccion,
            "prediccion_texto": sin_markdown(fila[2]),
            "observado": observado,
            "cambios_de_signo": datos["cambios_de_signo"],
            "indeterminados": datos["indeterminados"],
            "guardias_que_gritaron": [g.split("_")[0] for g in datos["guardias_que_fallan"]],
            "coincide_con_prediccion": prediccion == observado,
        })
    readme = fila_tabla("README.md", "[C](experiments/C/RESULTADOS.md)")
    return {
        "id": "C",
        "pregunta": readme[1],
        "resultado_readme": sin_markdown(readme[2]),
        "estado": "hecha",
        "valida": not base["guardias_que_fallan"],
        "linea_base": {"T": base["T"], "cambios_de_signo": base["cambios_de_signo"],
                       "conteo_riguroso": base["riguroso"].split(".")[0], "ceros_tabla": base["ceros_tabla"],
                       "guardias_que_gritaron": base["guardias_que_fallan"]},
        "guardias": guardias,
        "mutantes": mutantes,
        "marcador": {"total": len(mutantes), "atrapadas": sum(m["observado"] == "KILLED" for m in mutantes),
                     "que_cuenta": "mutantes atrapados (KILLED)"},
        "sobreviviente": cita("experiments/C/RESULTADOS.md", "el sobreviviente es el equivalente que se predijo"),
        "fuente": ["experiments/C/RESULTADOS.md", "prereg/C-mutar-el-contador.md"] + [f"evidence/C/{m}.json" for m in ("ninguno", "M1", "M2", "M3", "M4", "M5")],
    }


def prueba_r0():
    r0 = json_de("evidence/R0/R0.json")
    plan = "plan-externo/v1.0/riemann_hypothesis_test_suite.md"
    h1, h2, h3, h4 = r0["H1"], r0["H2"], r0["H3"], r0["H4"]
    cifras = [
        {"hipotesis": "H1", "tema": "separación del par de Lehmer",
         "dice_el_plan": cita(plan, "spacing $\\Delta t \\approx 0.00018$"),
         "medido": h1["separacion"], "mal": h1["veredicto_dato_del_plan"] == "defecto del plan",
         "veces_mas_grande": round(h1["factor_plan_vs_medido"], 1)},
        {"hipotesis": "H2", "tema": "intervalo del primer millón de ceros",
         "dice_el_plan": cita(plan, "$0 < t \\le 600,269.677$"),
         "medido": h2["gamma_1000000"], "mal": not h2["cero_un_millon_dentro_del_intervalo_del_plan"]},
        {"hipotesis": "H3", "tema": "Robin en 5040",
         "dice_el_plan": cita(plan, "Fails as expected at $n = 5040$ (equality/violation boundary)"),
         "medido": h3["puntos"]["5040"]["sigma_menos_lado_derecho"], "mal": False,
         "nota": cita("experiments/R0/RESULTADOS.md", "La cuarta (Robin en 5040) es correcta en lo esencial, pero no es una igualdad.")},
        {"hipotesis": "H4", "tema": "parte real de los ceros",
         "dice_el_plan": cita(plan, "$\\operatorname{Re}(\\rho_n) = 0.5 \\pm 2^{-128}$"),
         "medido": f"{h4['parte_real_exacta_1_2']} de {h4['ceros']} con parte real ½ exacta",
         "mal": h4["parte_real_exacta_1_2"] == h4["ceros"]},
    ]
    readme = fila_tabla("README.md", "[R0](experiments/R0/RESULTADOS.md)")
    controles = r0["controles"]
    # Los defectos se cuentan en la tabla de la revisión (filas «| DEF-nn |»), no se copian de un texto:
    # la revisión previa halló DEF-01 a DEF-17 y DEF-18 salió después, al ejecutar TC002.
    revision = "plan-externo/v1.0/REVISION.md"
    defectos = sorted({m.group(1) for m in re.finditer(r"^\| (DEF-\d+) \|", leer(revision), re.M)})
    nota_def18 = cita(revision, "en total son **18 defectos**")
    return {
        "id": "R0",
        "pregunta": readme[1],
        "resultado_readme": sin_markdown(readme[2]),
        "estado": "hecha",
        "valida": all(controles.values()),
        "controles": controles,
        "marcador": {"total": len(controles), "atrapadas": sum(bool(v) for v in controles.values()),
                     "que_cuenta": "controles que respondieron"},
        "cifras_del_plan": {"revisadas": len(cifras), "mal_o_mal_planteadas": sum(c["mal"] for c in cifras), "detalle": cifras},
        "defectos_del_plan": {"total": len(defectos), "ids": defectos, "nota": nota_def18, "fuente": revision},
        "fuente": ["experiments/R0/RESULTADOS.md", "evidence/R0/R0.json"],
    }


NOMBRES_TC = {
    "TC-001": "La regla escrita en Lean es la misma de Mathlib",
    "TC-002": "Los bordes: el polo, los ceros triviales y la orilla de la franja",
    "TC-003": "Un millón de ceros contra la tabla",
    "TC-004": "El par de Lehmer: dos ceros muy juntos",
    "TC-005": "El cero falso 0,500001",
    "TC-006": "Contar primos y compararlos con la curva li(x)",
    "TC-007": "La desigualdad de Robin",
    "TC-008": "Una cota falsa que no se puede demostrar",
    "TC-009": "Primos de verdad para candados RSA",
    "TC-010": "Los testigos de Miller–Rabin",
    "TC-011": "Un bit volteado en un archivo",
    "TC-012": "La misma huella en varias máquinas",
}
ESTADOS = {"pendiente", "hecha", "invalida", "bloqueada"}


def casos_del_plan():
    casos = []
    for tc, nombre in NOMBRES_TC.items():
        fila = fila_tabla("plan-externo/v1.0/REVISION.md", tc)
        casos.append({
            "id": tc,
            "nombre": nombre,
            "revision": sin_markdown(fila[1]),
            "que_se_haria": sin_markdown(fila[2]),
            "ya_cubierto": sin_markdown(fila[3]),
            "pendiente": True,
            "estado": "pendiente",
            "total": None,
            "atrapadas": None,
            "resumen": None,
            "fuente": None,
        })
    return casos


def completar(casos, ruta):
    por_id = {c["id"]: c for c in casos}
    for r in json.loads(Path(ruta).read_text(encoding="utf-8")):
        c = por_id.get(r.get("id"))
        if c is None:
            raise SystemExit(f"caso desconocido: {r.get('id')}")
        if r.get("estado") not in ESTADOS - {"pendiente"}:
            raise SystemExit(f"{c['id']}: estado debe ser uno de {sorted(ESTADOS - {'pendiente'})}")
        if not r.get("fuente") or not (RAIZ / r["fuente"]).is_file():
            raise SystemExit(f"{c['id']}: la fuente {r.get('fuente')} no existe en el repo")
        total, atrapadas = r.get("total"), r.get("atrapadas")
        if (total is None) != (atrapadas is None) or (total is not None and not 0 <= atrapadas <= total):
            raise SystemExit(f"{c['id']}: total y atrapadas van juntos y atrapadas ≤ total")
        LEIDOS[r["fuente"]] = sha256(RAIZ / r["fuente"])
        c.update({"pendiente": False, "estado": r["estado"], "total": total, "atrapadas": atrapadas,
                  "resumen": r.get("resumen"), "fuente": r["fuente"]})


def huellas():
    sumas = leer("plan-externo/v1.0/SHA256SUMS.txt")
    plan = "plan-externo/v1.0/riemann_hypothesis_test_suite.md"
    registrado_plan = next(l.split()[0] for l in sumas.splitlines() if l.endswith("riemann_hypothesis_test_suite.md"))
    tabla = "evidence/A/zeros1.gz"
    registrado_tabla = leer("evidence/A/zeros1.gz.sha256").split()[0]
    medido_plan, medido_tabla = sha256(RAIZ / plan), sha256(RAIZ / tabla)
    if medido_plan != registrado_plan or medido_tabla != registrado_tabla:
        raise SystemExit("un hash recalculado no coincide con el registrado")
    obs = json_de("evidence/R0/R0.json")["observacion_script_del_plan"]
    return {
        "plan": {"archivo": plan, "sha256": medido_plan, "registrado_en": "plan-externo/v1.0/SHA256SUMS.txt",
                 "coincide": True, "bytes": (RAIZ / plan).stat().st_size},
        "tabla_odlyzko": {"archivo": tabla, "sha256": medido_tabla, "registrado_en": "evidence/A/zeros1.gz.sha256",
                          "coincide": True, "bytes": (RAIZ / tabla).stat().st_size},
        "tamano_que_imprime_el_plan": {"impreso": obs["impreso"], "bytes_reales": obs["bytes_reales"],
                                       "fuente": "evidence/R0/R0.json"},
    }


def citas():
    inv = "docs/INVENTARIO.md"
    fila = fila_tabla(inv, "Récord riguroso")
    altura = re.search(r"H = ([\d ]+)\*\*", fila[1]).group(1)
    ceros = re.search(r"primeros \*\*([\d ]+)\*\* ceros", fila[1]).group(1)
    r0 = json_de("evidence/R0/R0.json")["H3"]
    tc007 = json_de("evidence/TC007/tc007.json")
    tc007_cita = cita("experiments/TC007/RESULTADOS.md", "en 5041 ≤ n ≤ 10⁹ no hay violaciones")
    nota = cita("experiments/R0/RESULTADOS.md", "**Robin entre 5041 y 100 000** con la constante real: ningún fallo ni caso indeterminado.")
    hasta = int(re.search(r"entre 5041 y ([\d ]+)\*\*", nota["texto"]).group(1).replace(" ", ""))
    return {
        "record_platt_trudgian": {
            "ceros": int(ceros.replace(" ", "")), "altura": int(altura.replace(" ", "")),
            "texto": sin_markdown(fila[1]), "referencia": sin_markdown(fila[2]).split(", DOI")[0].replace("*", ""), "fuente": inv},
        "sigue_abierta": cita("plan-externo/v1.0/REVISION.md", "Certificar ceros hasta una altura es evidencia, no demostración"),
        "readme_ninos": cita("README.md", "nadie ha podido demostrar todavía"),
        "robin": {
            "fallos_entre_2_y_5040": r0["fallos_2_a_5040"],
            "cuantos_fallos": r0["cantidad_fallos"],
            "exceso_en_5040": round(r0["margen_5040_cota_inferior"], 2),
            "revisado_hasta": hasta,
            "fallos_entre_5041_y_revisado_hasta": r0["observacion_no_registrada_5041_a_100000_no_cumple"],
            "nota_revisado_hasta": nota,
            "tc007": {"desde": int(re.search(r"en (\d+) ≤ n", tc007_cita["texto"]).group(1)), "hasta": tc007["N"], "violaciones": tc007["H1"]["n_violaciones_f64"],
                      "veredicto": tc007["H1"]["veredicto"], "fuente": "evidence/TC007/tc007.json",
                      "resultado": tc007_cita},
            "equivale_a_rh": cita("plan-externo/v1.0/REVISION.md", "Robin para todo n > 5040 **equivale** a RH (Robin, 1984)"),
            "fuente": "evidence/R0/R0.json",
        },
        "rsa_no_depende_de_rh": cita("plan-externo/v1.0/REVISION.md", "La seguridad de RSA no depende de RH"),
        "rsa_tamano_del_plan": cita("plan-externo/v1.0/riemann_hypothesis_test_suite.md", "1024-bit prime generation (`p`, `q`) for RSA-2048"),
        "cero_falso_del_plan": cita("plan-externo/v1.0/riemann_hypothesis_test_suite.md", "$\\rho_{\\text{fake}} = 0.500001 + 14.134725i$"),
        "recta_movida_del_plan": cita("plan-externo/v1.0/riemann_hypothesis_test_suite.md", "altering the critical line to $s.\\text{re} = 1/2 + \\epsilon$"),
        "bit_volteado_del_plan": cita("plan-externo/v1.0/riemann_hypothesis_test_suite.md", "Flip 1 bit in binary Arb zero-enclosure certificate"),
        "lehmer_del_plan": cita("plan-externo/v1.0/REVISION.md", "Usar 0,0377; diseñar la prueba de que una malla gruesa se lo salta"),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tc", help="JSON con resultados de casos TC-xxx para completar el marcador")
    a = ap.parse_args()
    pruebas = [prueba_a(), prueba_b(), prueba_b2(), prueba_c(), prueba_r0()]
    casos = casos_del_plan()
    if a.tc:
        completar(casos, a.tc)
    if pruebas[1]["control"]["paso"] or pruebas[3]["marcador"]["atrapadas"] != sum(m["prediccion"] == "KILLED" for m in pruebas[3]["mutantes"]):
        raise SystemExit("la evidencia no dice lo que dicen los RESULTADOS: revisar a mano")
    salida = {
        "que_es": "Marcador de las pruebas del proyecto, para la página de los guardianes. Cada cifra sale de la evidencia commiteada (ver «fuente» y «entradas»).",
        "generador": generador(__file__),
        "pruebas": pruebas,
        "casos_del_plan": casos,
        "como_completar": "Un caso TC con pendiente=true todavía no tiene resultado. Para completarlo, corre generar_marcador.py --tc <json> con {id, estado (hecha|invalida|bloqueada), total, atrapadas, resumen, fuente}; el script valida que la fuente exista y que atrapadas ≤ total.",
        "huellas": huellas(),
        "citas": citas(),
    }
    salida["entradas"] = dict(sorted(LEIDOS.items()))
    escribir_json(DATOS / "marcador.json", salida)


if __name__ == "__main__":
    main()
