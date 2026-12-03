"""TC017: veredictos a partir de las salidas de correr.sh (war) o de correr_macmini.sh (--macmini).

Registro previo: prereg/TC017-alpoge-axiomas.md
Uso:  python3 -I experiments/TC017/resumen.py <carpeta de evidencia> [--macmini]
Escribe <carpeta>/TC017.json (o TC017-macmini.json). Sale con 0 si la corrida vale como medición, 1 si no.
"""
import json
import re
import sys
from pathlib import Path

PERMITIDOS = ["Classical.choice", "Quot.sound", "propext"]
TEOS = ["riemannHypothesis", "riemannZeta_eq_zero_re", "LFunction_ne_zero_of_half_lt_re", "LFunction_eq_zero_re",
        "LFunction_eq_zero_re_of_isPrimitive"]
RX_PRINT = re.compile(r"'([^']+)' depends on axioms: \[([^\]]*)\]")


def leer(p):
    return json.loads(Path(p).read_text(encoding="utf-8")) if Path(p).exists() else None


def codigos(out):
    c = {}
    for l in (out / "codigos.txt").read_text().splitlines():
        n, v = l.split()
        c[n] = int(v)
    return c


def war(out):
    c = codigos(out)
    r = {"codigos": c}
    # A1
    texto = (out / "a1_print_axioms.tsv").read_text(encoding="utf-8", errors="replace") if (out / "a1_print_axioms.tsv").exists() else ""
    a1 = {m.group(1): sorted(x.strip() for x in m.group(2).split(",") if x.strip()) for m in RX_PRINT.finditer(texto)}
    r["A1"] = a1
    h1 = all(a1.get(t) == PERMITIDOS for t in TEOS)
    hallazgo1 = any(set(a1.get(t, [])) - set(PERMITIDOS) for t in TEOS)
    r["H1"] = "PASS" if h1 else ("HALLAZGO" if hallazgo1 else ("PASS con nota (subconjunto)" if all(t in a1 and set(a1[t]) <= set(PERMITIDOS) for t in TEOS) else "FAIL"))
    a2 = leer(out / "a2.json")
    if a2:
        teos = {t["teorema"]: t for t in a2["teoremas"]}
        r["H2"] = "PASS" if all(t in teos and sorted(teos[t].get("axiomas_recalculados", [])) == a1.get(t) for t in TEOS) else "FAIL"
        proy = [x for x in a2["por_axioma"] if x["origen"] == "proyecto"]
        r["H3a"] = {"axiomas_del_proyecto": [x["axioma"] for x in proy], "veredicto": "PASS" if not proy else "HALLAZGO"}
        malos = [x for x in a2["por_axioma"] if not x["permitido"] and x["por_origen"].get("proyecto", 0) > 0]
        r["H3b"] = {"axiomas_no_permitidos_con_dependientes_del_proyecto": {x["axioma"]: x["por_origen"]["proyecto"] for x in malos},
                    "veredicto": "PASS" if not malos else "HALLAZGO"}
        r["H3c"] = sorted(x["axioma"] for x in a2["por_axioma"] if x["origen"] != "proyecto")
        r["H4"] = {k: a2[k] for k in ("listas_guardadas_comparadas", "listas_guardadas_distintas", "guardadas_con_axiomas_que_no_recalculo",
                                     "guardadas_a_las_que_les_faltan_axiomas", "distintas_en_un_axioma_no_permitido",
                                     "distintas_en_un_axioma_no_permitido_del_proyecto")}
        r["H4"]["veredicto"] = "PASS" if (a2["guardadas_con_axiomas_que_no_recalculo"] == 0 and a2["distintas_en_un_axioma_no_permitido"] == 0) else "FAIL"
        gen = a2["modulos_generados"][0] if a2["modulos_generados"] else {}
        cop = (out / "copiadas.tsv").read_text(encoding="utf-8", errors="replace") if (out / "copiadas.tsv").exists() else ""
        n = [int(x) for x in re.findall(r"copied (\d+) declarations", cop)]
        lineas = [l.split("\t", 1)[-1].strip() for l in cop.splitlines() if not l.startswith("#")]
        textuales = int(lineas[-1]) if lineas and lineas[-1].isdigit() else None
        r["H5a"] = {"copied_N": n, "textuales_Cpt": textuales, "terminan_en_Cpt": gen.get("terminan_en_Cpt"),
                    "veredicto": "PASS" if (n and textuales is not None and gen.get("terminan_en_Cpt") == textuales + n[-1]) else "FAIL"}
        axs = set(gen.get("axiomas_y_cuantas_constantes", {}))
        r["H5b"] = "PASS" if axs <= set(PERMITIDOS) else "HALLAZGO"
        r["H5c"] = "PASS" if gen.get("Cpt_en_cierre_de_los_teoremas", 0) > 0 else "FAIL"
        r["K3"] = "responde" if a2["referencias_a_constantes_ausentes"] == 0 else "no responde"
        r["M"] = {k: a2[k] for k in ("modulos", "constantes", "constantes_por_origen", "aristas", "cierre_union_por_origen", "segundos")}
        r["M"]["cierre_por_teorema"] = {t: teos[t].get("cierre") for t in TEOS if t in teos}
    ga = leer(out / "a3_guardian.json")
    if ga:
        filas = {Path(x["archivo"]).name: x for x in ga["archivos"]}
        ok = True
        for nombre, x in filas.items():
            esperado = ["declaración con tipo RiemannHypothesis/RHPlan/RHClay: riemannHypothesis"] if nombre == "Main.lean" else []
            if x["GA"]["motivos"] != esperado or x["GB"]["veredicto"] != "PASS":
                ok = False
        r["H7"] = {"veredicto": "PASS" if ok else "FAIL", "codigo_guardian": c.get("a3_guardian"),
                   "por_archivo": {n: {"GA": x["GA"], "GB": x["GB"]["veredicto"]} for n, x in filas.items()}}
    r["corrida_valida"] = c.get("a1_print_axioms") == 0 and c.get("a2_entorno") == 0 and r.get("K3") == "responde"
    return r


def macmini(out):
    c = codigos(out)
    r = {"codigos": c}
    dif = (out / "h6_diferencias.tsv").read_text(encoding="utf-8").splitlines() if (out / "h6_diferencias.tsv").exists() else []
    solo_cache = [l.strip().split("\t")[0] for l in dif if not l.startswith("\t")]
    solo_fuente = [l.strip().split("\t")[0] for l in dif if l.startswith("\t")]
    ambos = sorted(set(solo_cache) & set(solo_fuente))
    r["H6"] = {"lineas_distintas": len(dif), "constantes_con_axiomas_distintos": ambos,
               "solo_en_cache": sorted(set(solo_cache) - set(ambos)), "solo_en_fuente": sorted(set(solo_fuente) - set(ambos)),
               "veredicto": "PASS" if not ambos else "FAIL"}
    ca, fu = leer(out / "h6_cache.json"), leer(out / "h6_fuente.json")
    if ca and fu:
        r["H6"]["extras_cache"] = ca["extras"]
        r["H6"]["extras_fuente"] = fu["extras"]
        r["H6"]["axiomas_del_entorno_cache"] = sorted(x["axioma"] for x in ca["por_axioma"])
        r["H6"]["axiomas_del_entorno_fuente"] = sorted(x["axioma"] for x in fu["por_axioma"])
    k = leer(out / "control.json")
    if k:
        ax = {x["axioma"]: x for x in k["por_axioma"]}
        teos = {t["teorema"]: t for t in k["teoremas"]}
        k1 = ax.get("trampa", {}).get("origen") == "proyecto" and ax.get("trampaInst", {}).get("origen") == "proyecto" \
            and teos.get("trampaTC", {}).get("axiomas_recalculados") == []
        k2 = teos.get("usaTransitivo", {}).get("axiomas_recalculados") == ["trampa"] and teos.get("usaTransitivo", {}).get("axiomas_collectAxioms") == ["trampa"]
        r["K1"] = "responde" if k1 else "no responde"
        r["K2"] = "responde" if k2 else "no responde"
    r["corrida_valida"] = r.get("K1") == "responde" and r.get("K2") == "responde" and c.get("h6_cache") == 0 and c.get("h6_fuente") == 0
    return r


def main():
    out = Path(sys.argv[1])
    mm = "--macmini" in sys.argv
    r = macmini(out) if mm else war(out)
    (out / ("TC017-macmini.json" if mm else "TC017.json")).write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(r, ensure_ascii=False, indent=1)[:4000])
    return 0 if r["corrida_valida"] else 1


if __name__ == "__main__":
    sys.exit(main())
