"""TC022a-L: compara lo elaborado en Linux con la caché (bajada en Linux y en la Mac mini) y con el build de la Mac mini.

Uso:  python3 -I comparar_l.py <reelaborar.json> <distintos.json de TC022a-x-b> <controles.json de TC022a-x-b>
          --control Mathlib/Algebra/Homology/Bifunctor --json <veredictos.json> --tsv <tabla.tsv>

De TC022a-x-b salen, por módulo y extensión, los SHA-256 de A (la caché, bajada en la Mac mini) y de B (el build
de la Mac mini). De reelaborar.json, los de la caché bajada en Linux y los de cada repetición en Linux.
Aplica las reglas del registro previo (prereg/TC022a-L-linux.md):
  C0  la caché bajada en Linux es la misma que bajó la Mac mini (las 6 extensiones de los 12 módulos);
  K   el módulo de control sale igual en la caché, en la Mac mini y en cada repetición en Linux;
  P   las extensiones que en TC022a eran iguales (A = B) salen iguales en cada repetición de los 11 módulos;
  D   las 2 repeticiones de cada módulo dan lo mismo (las 6 extensiones);
  T   el depHash de la traza de Lake de cada repetición es el de la caché;
  L1  en las extensiones donde A ≠ B, cada repetición es «= caché», «= Mac mini» o «ninguna»; por módulo y global.
Sale con 0 si pudo comparar todo (cualquiera sea el resultado) y con 1 si falta algún dato.
"""
import argparse
import json
import sys
from pathlib import Path

EXTS = ("olean", "olean.server", "olean.private", "ilean", "c", "ir")


def etiqueta(v, cache, mac):
    if v is None:
        return "falta"
    if v == cache and v == mac:
        return "= las dos"
    if v == cache:
        return "= caché"
    if v == mac:
        return "= Mac mini"
    return "ninguna"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("linux"); ap.add_argument("distintos"); ap.add_argument("controles")
    ap.add_argument("--control", required=True)
    ap.add_argument("--json", required=True); ap.add_argument("--tsv", required=True)
    a = ap.parse_args()
    L = json.loads(Path(a.linux).read_text(encoding="utf-8"))
    mac = json.loads(Path(a.distintos).read_text(encoding="utf-8"))
    mac.update({k: v for k, v in json.loads(Path(a.controles).read_text(encoding="utf-8")).items() if k == a.control})
    falta = [m for m in mac if m not in L or not L[m].get("reps")]
    filas, por_mod = [], {}
    c0 = k = p = d = t = True
    for m, fm in mac.items():
        if m in falta:
            continue
        fl = L[m]
        reps = fl["reps"]
        dif = [e for e in EXTS if fm["A"][e] != fm["B"][e]]   # donde la caché y la Mac mini difieren (TC022a)
        labs = {}
        for e in EXTS:
            cl, ca, cb = fl["cache"]["por_ext"][e], fm["A"][e], fm["B"][e]
            ok0 = cl == ca
            c0 &= ok0
            ls = [etiqueta(r["por_ext"][e], ca, cb) for r in reps]
            labs[e] = ls
            if m == a.control:
                k &= all(x == "= las dos" for x in ls) and ok0
            elif e not in dif:
                p &= all(x == "= las dos" for x in ls)
            d &= len({r["por_ext"][e] for r in reps}) == 1
            filas.append([m, e, "sí" if e in dif else "no", ca[:12] if ca else "-", cb[:12] if cb else "-",
                          (cl or "-")[:12], "=" if ok0 else "≠"] + [(r["por_ext"][e] or "-")[:12] for r in reps] + ls)
        t &= all(r["depHash"] == fl["cache"]["depHash"] for r in reps)
        if m == a.control:
            veredicto = "control"
        else:
            todas = [x for e in dif for x in labs[e]]
            if todas and all(x == "= caché" for x in todas):
                veredicto = "= caché"
            elif todas and all(x == "= Mac mini" for x in todas):
                veredicto = "= Mac mini"
            elif todas and all(x == "ninguna" for x in todas):
                veredicto = "ninguna"
            else:
                veredicto = "mixto"
        por_mod[m] = {"extensiones_distintas_en_TC022a": dif, "etiquetas": labs, "veredicto": veredicto,
                      "depHash_cache": fl["cache"]["depHash"], "depHash_reps": [r["depHash"] for r in reps],
                      "segundos": [r["segundos"] for r in reps], "reps_validas": all(r["valida"] for r in reps)}
    vs = [v["veredicto"] for m, v in por_mod.items() if m != a.control]
    if falta:
        l1 = "incompleta"
    elif all(v == "= caché" for v in vs):
        l1 = "= caché: la diferencia es de plataforma"
    elif all(v == "= Mac mini" for v in vs):
        l1 = "= Mac mini: no es la plataforma, es otra cosa (versiones, opciones, cómo arma el CI)"
    elif all(v == "ninguna" for v in vs):
        l1 = "ninguna de las dos"
    else:
        l1 = "mixto: " + ", ".join(f"{v} {vs.count(v)}" for v in sorted(set(vs)))
    res = {"faltan": falta, "C0_cache_igual_a_la_de_la_Mac": c0, "K_control": k, "P_publicos_iguales": p,
           "D_determinista_en_Linux": d, "T_depHash_igual_a_la_cache": t, "L1": l1,
           "conteo_L1": {v: vs.count(v) for v in sorted(set(vs))}, "modulos": por_mod}
    Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    nrep = max((len(L[m]["reps"]) for m in L if L[m].get("reps")), default=0)
    cab = ["modulo", "ext", "distinta_en_TC022a", "cache_mac_A", "mac_B", "cache_linux", "C0"] + \
          [f"linux_r{i}" for i in range(1, nrep + 1)] + [f"r{i}" for i in range(1, nrep + 1)]
    Path(a.tsv).write_text("\n".join("\t".join(f) for f in [cab] + filas) + "\n", encoding="utf-8")
    for m, v in por_mod.items():
        print(f"{m}: {v['veredicto']}  " + "  ".join(f"{e} {'/'.join(v['etiquetas'][e])}" for e in v["extensiones_distintas_en_TC022a"])
              + f"  ({v['segundos']} s)", flush=True)
    for x in ("C0_cache_igual_a_la_de_la_Mac", "K_control", "P_publicos_iguales", "D_determinista_en_Linux",
              "T_depHash_igual_a_la_cache", "L1"):
        print(f"{x}: {res[x]}", flush=True)
    if falta:
        print(f"faltan: {falta}", flush=True)
    return 1 if falta else 0


if __name__ == "__main__":
    sys.exit(main())
