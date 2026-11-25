"""TC003B: corre el motor propio (Rust) y lo compara con la tabla de Odlyzko y con FLINT (oráculo).

Registro previo: prereg/TC003B-motor-riemann-siegel.md.
Uso (desde la raíz del repo):
  python -I experiments/TC003B/correr.py --modo piloto --motor <bin> --oraculo evidence/TC003B/oraculo.json \
      --flint-b2 evidence/B2/flint_ceros.txt --json evidence/TC003B/piloto.json --ceros evidence/TC003B/piloto.ceros.gz
  python -I experiments/TC003B/correr.py --modo real --mutante ninguno --motor <bin> --oraculo ... \
      --tabla evidence/A/zeros1.gz --flint-b2 ... --json evidence/TC003B/real.json --ceros evidence/TC003B/real.ceros.gz

Todas las restas y comparaciones de ceros y de Z se hacen en decimal.Decimal (40 cifras), leyendo texto.
Código de salida:
  piloto: 0 si P1, P2 y P3 se cumplen; 1 si no.
  real sin mutante: 0 si los controles C1–C6 responden (la prueba es válida); 2 si alguno no responde.
  mutantes: 0 (los veredictos van al JSON).
"""
import argparse
import gzip
import hashlib
import json
import random
import statistics
import subprocess
import sys
import time
from decimal import Decimal, getcontext

getcontext().prec = 40

T0, T1 = "1000", "74921"
PILOTO_T0, PILOTO_T1 = "200", "1000"
CORTE_PILOTO = Decimal("200")  # P1 se evalúa por separado en [100, 200) y [200, 1000)
TOL_TABLA = Decimal("4e-9")
TOL_FLINT = Decimal("1e-9")
TOL_PILOTO = Decimal("1e-7")
GABCKE = Decimal("0.017")
REDONDEO_Z = Decimal("1e-12")
SEMILLA = 20261125
CORRIMIENTO_C1 = Decimal("1e-7")
TOL_C3 = Decimal("1e-12")


def sha256(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def correr_motor(binario, args, entrada=None):
    r = subprocess.run([binario, *args], input=entrada, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"el motor falló ({r.returncode}): {r.stderr[-2000:]}")
    return r.stdout, r.stderr


def autoprueba(binario):
    out, _ = correr_motor(binario, ["autoprueba"])
    return json.loads(out)


def z_motor(binario, ts, mutante="ninguno", terminos=4):
    out, _ = correr_motor(binario, ["z", "--mutante", mutante, "--terminos", str(terminos)], "\n".join(ts) + "\n")
    vals = {}
    for linea in out.splitlines():
        t, z = linea.split()
        vals[t] = Decimal(z)
    return vals


def ceros_motor(binario, t0, t1, mutante, ruta_gz):
    out, err = correr_motor(binario, ["ceros", t0, t1, "--mutante", mutante])
    with open(ruta_gz, "wb") as f, gzip.GzipFile(fileobj=f, mode="wb", mtime=0, filename="") as g:
        g.write(out.encode("ascii"))
    ceros, pendientes = [], []
    for linea in out.splitlines():
        _, g, p = linea.split()
        ceros.append(Decimal(g))
        pendientes.append(float(p))
    return ceros, pendientes, json.loads(err)


def leer_tabla(ruta):
    with gzip.open(ruta, "rt", encoding="ascii") as f:
        return [Decimal(x) for x in (l.strip() for l in f) if x]


def leer_b2(ruta):
    out = {}
    with open(ruta, encoding="ascii") as f:
        for linea in f:
            n, mid, rad = linea.split()
            out[int(n)] = (Decimal(mid), Decimal(rad))
    return out


def gabcke(t):
    return GABCKE * Decimal(t) ** Decimal("-2.75")


def comparar(ceros, referencia, tol):
    """referencia(j) -> (valor, radio) o None si no hay pareja. Devuelve el resumen y los índices que fallan."""
    fallan, peor, j_peor, sin_pareja = [], Decimal(0), None, 0
    for j, g in enumerate(ceros):
        ref = referencia(j)
        if ref is None:
            sin_pareja += 1
            fallan.append(j)
            continue
        valor, radio = ref
        d = abs(g - valor)
        if d > peor:
            peor, j_peor = d, j
        if d > tol + radio:
            fallan.append(j)
    return {
        "comparados": len(ceros), "fallan": len(fallan), "sin_pareja": sin_pareja,
        "peor_dif": str(peor), "j_peor": j_peor,
        "primeros_que_fallan": fallan[:20], "cumple": not fallan,
    }, fallan


def detalle(ceros, pendientes, indice_global, fallan, ref):
    out = []
    for j in fallan[:20]:
        r = ref(j)
        out.append({"j": j + 1, "n": indice_global(j), "motor": str(ceros[j]),
                    "referencia": None if r is None else str(r[0]),
                    "dif": None if r is None else str(abs(ceros[j] - r[0])),
                    "pendiente_motor": pendientes[j] if j < len(pendientes) else None})
    return out


def h0(binario, mutante, oraculo):
    ts = list(oraculo["Z_H0"].keys())
    zm = z_motor(binario, ts, mutante)
    fallan, peor_cociente, filas = [], Decimal(0), []
    for t in ts:
        zf, rf = (Decimal(x) for x in oraculo["Z_H0"][t])
        d = abs(zm[t] - zf)
        cota = gabcke(t) + REDONDEO_Z + rf
        peor_cociente = max(peor_cociente, d / cota)
        filas.append((t, d))
        if d > cota:
            fallan.append({"t": t, "motor": str(zm[t]), "flint": str(zf), "dif": str(d), "cota": str(cota)})
    return {"puntos": len(ts), "fallan": len(fallan), "primeros_que_fallan": fallan[:10],
            "max_dif": str(max(d for _, d in filas)), "max_dif_sobre_cota": str(peor_cociente),
            "cumple": not fallan}


def modo_real(a, oraculo):
    tabla = leer_tabla(a.tabla)
    b2 = leer_b2(a.flint_b2)
    ap = autoprueba(a.motor)
    t_ini = time.time()
    ceros, pend, resumen = ceros_motor(a.motor, T0, T1, a.mutante, a.ceros)
    seg_motor = round(time.time() - t_ini, 2)
    n_t0, n_t1 = oraculo["N"][T0], oraculo["N"][T1]
    esperado = n_t1 - n_t0
    n0_tabla = sum(1 for x in tabla if x < Decimal(T0))

    def ref_tabla(j):
        n = n0_tabla + j
        return (tabla[n], Decimal(0)) if n < len(tabla) else None

    def ref_b2(j):
        return b2.get(n_t0 + j + 1)

    vivo = {int(n): (Decimal(m), Decimal(r)) for n, (m, r) in oraculo["ceros_S"].items()}
    res = {"mutante": a.mutante, "rango": [T0, T1], "motor_sha256": sha256(a.motor),
           "resumen_motor": resumen, "segundos_motor": seg_motor, "autoprueba": ap}

    res["H0_valor_Z"] = h0(a.motor, a.mutante, oraculo)
    res["H1_conteo"] = {"motor": len(ceros), "N_T0": n_t0, "N_T1": n_t1, "esperado": esperado,
                        "cumple": len(ceros) == esperado}
    res["H2_tabla"], f2 = comparar(ceros, ref_tabla, TOL_TABLA)
    res["H2_tabla"]["n0_tabla"] = n0_tabla
    res["H2_tabla"]["detalle"] = detalle(ceros, pend, lambda j: n0_tabla + j + 1, f2, ref_tabla)
    # H3: solo los índices de S que caen en el rango
    js = sorted(n - n_t0 - 1 for n in vivo if 0 <= n - n_t0 - 1 < len(ceros))
    sub = [ceros[j] for j in js]
    res["H3_flint_vivo"], f3 = comparar(sub, lambda k: vivo[n_t0 + js[k] + 1], TOL_FLINT)
    res["H3_flint_vivo"]["indices_S_en_rango"] = len(js)
    res["H3_flint_vivo"]["indices_que_fallan"] = [n_t0 + js[k] + 1 for k in f3[:20]]
    res["H4_flint_b2"], f4 = comparar(ceros, ref_b2, TOL_FLINT)
    res["H4_flint_b2"]["detalle"] = detalle(ceros, pend, lambda j: n_t0 + j + 1, f4, ref_b2)

    # Observaciones (no registradas): distribución de |motor − FLINT| y pendientes
    difs = sorted(abs(g - b2[n_t0 + j + 1][0]) for j, g in enumerate(ceros) if (n_t0 + j + 1) in b2)
    if difs:
        res["obs_dif_flint_b2"] = {
            "mediana": str(difs[len(difs) // 2]), "p99": str(difs[int(len(difs) * 0.99)]), "max": str(difs[-1]),
            "mayores_1e-10": sum(1 for d in difs if d > Decimal("1e-10")),
        }
    if pend:
        k = min(range(len(pend)), key=lambda i: abs(pend[i]))
        res["obs_pendiente_minima"] = {"j": k + 1, "n": n_t0 + k + 1, "cero": str(ceros[k]), "pendiente": pend[k]}

    res["G1_conteo_mata"] = not res["H1_conteo"]["cumple"]
    res["G2_tabla_mata"] = not res["H2_tabla"]["cumple"]
    res["veredicto_mutante"] = ("KILLED" if (res["G1_conteo_mata"] or res["G2_tabla_mata"]) else "SURVIVED") \
        if a.mutante != "ninguno" else ("PASS" if not (res["G1_conteo_mata"] or res["G2_tabla_mata"]) else "FALLA")

    codigo = 0
    if a.mutante == "ninguno":
        c = {}
        idx = random.Random(SEMILLA).randrange(len(ceros))
        movidos = list(ceros)
        movidos[idx] += CORRIMIENTO_C1
        r2, f2c = comparar(movidos, ref_tabla, TOL_TABLA)
        r4, f4c = comparar(movidos, ref_b2, TOL_FLINT)
        c["C1_un_cero_corrido"] = {"indice_j": idx + 1, "n": n_t0 + idx + 1, "H2_fallan": f2c[:5], "H4_fallan": f4c[:5],
                                   "responde": f2c == [idx] and f4c == [idx]}
        r, f = comparar(ceros[1:], ref_tabla, TOL_TABLA)
        c["C2_desfase"] = {"fallan": len(f), "de": len(ceros) - 1, "responde": len(f) > 0.99 * (len(ceros) - 1)}
        r, f = comparar(ceros, ref_tabla, TOL_C3)
        c["C3_tolerancia_1e-12"] = {"fallan": len(f), "de": len(ceros), "responde": len(f) > 0.5 * len(ceros)}
        sin_uno = ceros[:idx] + ceros[idx + 1:]
        c["C4_conteo_sin_un_cero"] = {"motor": len(sin_uno), "esperado": esperado, "responde": len(sin_uno) != esperado}
        peor5, malos5 = Decimal(0), []
        for n, (m, rv) in vivo.items():
            mb, rb = b2[n]
            d = abs(m - mb)
            peor5 = max(peor5, d)
            if d > rv + rb + Decimal("1e-20"):
                malos5.append(n)
        c["C5_b2_vs_vivo"] = {"comparados": len(vivo), "peor_dif": str(peor5), "fallan": malos5[:10], "responde": not malos5}
        c["C6_autoprueba"] = {"motor": ap, "dentro_de_la_corrida": resumen["autoprueba"],
                              "responde": bool(ap["pasa"] and resumen["autoprueba"]["pasa"])}
        res["controles"] = c
        res["controles_responden"] = all(v["responde"] for v in c.values())
        codigo = 0 if res["controles_responden"] else 2
    return res, codigo


def modo_piloto(a, oraculo):
    b2 = leer_b2(a.flint_b2)
    ap = autoprueba(a.motor)
    ts = list(oraculo["Z_piloto"].keys())
    ref = {t: tuple(Decimal(x) for x in oraculo["Z_piloto"][t]) for t in ts}
    err = {}
    for k in range(5):
        zm = z_motor(a.motor, ts, "ninguno", k)
        err[k] = {t: abs(zm[t] - ref[t][0]) for t in ts}
    res = {"motor_sha256": sha256(a.motor), "autoprueba": ap}
    p1 = {}
    for nombre, filtro in (("100_a_200", lambda t: Decimal(t) < CORTE_PILOTO), ("200_a_1000", lambda t: Decimal(t) >= CORTE_PILOTO)):
        sel = [t for t in ts if filtro(t)]
        medianas = {}
        for k in range(1, 5):
            cocientes = [err[k][t] / err[k - 1][t] for t in sel if err[k - 1][t] > 0]
            medianas[f"e{k}/e{k-1}"] = str(statistics.median(cocientes))
        p1[nombre] = {"puntos": len(sel), "medianas": medianas,
                      "error_mediano_por_K": {f"e{k}": str(statistics.median([err[k][t] for t in sel])) for k in range(5)},
                      "cumple": all(Decimal(v) <= Decimal("0.5") for v in medianas.values())}
    res["P1_cada_termino"] = p1
    res["P1_cumple"] = all(v["cumple"] for v in p1.values())
    malos, peor = [], Decimal(0)
    for t in ts:
        if Decimal(t) < CORTE_PILOTO:
            continue
        cota = gabcke(t) + REDONDEO_Z + ref[t][1]
        peor = max(peor, err[4][t] / cota)
        if err[4][t] > cota:
            malos.append({"t": t, "e4": str(err[4][t]), "cota": str(cota)})
    res["P2_gabcke"] = {"puntos": sum(1 for t in ts if Decimal(t) >= CORTE_PILOTO), "fallan": malos, "max_e4_sobre_cota": str(peor),
                        "cumple": not malos}
    ceros, pend, resumen = ceros_motor(a.motor, PILOTO_T0, PILOTO_T1, "ninguno", a.ceros)
    n_a, n_b = oraculo["N"][PILOTO_T0], oraculo["N"][PILOTO_T1]
    r3, f3 = comparar(ceros, lambda j: b2.get(n_a + j + 1), TOL_PILOTO)
    res["P3_ceros_bajos"] = {"motor": len(ceros), "esperado": n_b - n_a, "conteo_cumple": len(ceros) == n_b - n_a,
                             "vs_b2": r3, "detalle": detalle(ceros, pend, lambda j: n_a + j + 1, f3, lambda j: b2.get(n_a + j + 1)),
                             "resumen_motor": resumen}
    res["P3_cumple"] = res["P3_ceros_bajos"]["conteo_cumple"] and r3["cumple"]
    res["piloto_cumple"] = res["P1_cumple"] and res["P2_gabcke"]["cumple"] and res["P3_cumple"] and ap["pasa"]
    return res, 0 if res["piloto_cumple"] else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--modo", choices=["piloto", "real"], required=True)
    ap.add_argument("--mutante", default="ninguno",
                    choices=["ninguno", "sin-c1", "sin-correccion", "theta-signo", "f32-suma", "n-menos-1"])
    ap.add_argument("--motor", required=True)
    ap.add_argument("--oraculo", required=True)
    ap.add_argument("--tabla")
    ap.add_argument("--flint-b2", required=True)
    ap.add_argument("--json", required=True)
    ap.add_argument("--ceros", required=True, help="lista de ceros del motor, comprimida (.gz)")
    a = ap.parse_args()
    with open(a.oraculo, encoding="utf-8") as f:
        oraculo = json.load(f)
    t_ini = time.time()
    res, codigo = modo_piloto(a, oraculo) if a.modo == "piloto" else modo_real(a, oraculo)
    res["segundos_total"] = round(time.time() - t_ini, 2)
    res["codigo_salida"] = codigo
    with open(a.json, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1, ensure_ascii=False)
    claves = ("piloto_cumple", "P1_cumple", "P3_cumple", "veredicto_mutante", "controles_responden", "segundos_total")
    resumen = {k: res[k] for k in claves if k in res}
    for h in ("H0_valor_Z", "H1_conteo", "H2_tabla", "H3_flint_vivo", "H4_flint_b2", "P2_gabcke"):
        if h in res:
            resumen[h] = res[h]["cumple"]
    print(json.dumps(resumen, ensure_ascii=False))
    return codigo


if __name__ == "__main__":
    sys.exit(main())
