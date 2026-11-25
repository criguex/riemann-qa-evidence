"""TC003D: corre el motor propio (Rust) hasta el cero 10⁶ y lo compara con zeros6 de Odlyzko y con FLINT (oráculo).

Registro previo: prereg/TC003D-motor-hasta-el-cero-un-millon.md.
Uso (desde la raíz del repo):
  python -I experiments/TC003D/correr_d.py --modo regresion --motor <bin> --ceros-b evidence/TC003B/real.ceros.gz \
      --oraculo-b evidence/TC003B/oraculo.json --json evidence/TC003D/regresion.json --salida experiments/TC003D/salidas/regresion.ceros.gz
  python -I experiments/TC003D/correr_d.py --modo real --mutante ninguno --motor <bin> --oraculo evidence/TC003D/oraculo.json \
      --oraculo-b evidence/TC003B/oraculo.json --tabla experiments/TC003D/datos/zeros6.gz \
      --json evidence/TC003D/real.json --salida experiments/TC003D/salidas/real.ceros.gz

Comparaciones exactas: H2 con enteros escalados (unidades de 10⁻¹²); H0, H3, C5, B1 y B2 en decimal.Decimal (40 cifras).
Código de salida:
  regresion: 0 si el texto es idéntico al de TC003B; 1 si no.
  real sin mutante: 0 si los controles C1–C7 responden (la prueba es válida); 2 si alguno no responde.
  mutantes: 0 (los veredictos van al JSON).
"""
import argparse
import bisect
import gzip
import hashlib
import json
import random
import statistics
import subprocess
import sys
import time
from decimal import Decimal, getcontext
from pathlib import Path

getcontext().prec = 40

T0, T1 = "1000", "600270"
CORTE_PROCESOS = "378000"
FRONTERAS = ["1000"] + [str(6000 * k) for k in range(1, 101)] + ["600270"]
REG_T0, REG_T1 = "1000", "74921"
SHA_CEROS_B = "f096a1ddd69a13030b592259e82eb51dbc95918efdbcc376060dfcc8eee7a143"
SHA_ZEROS6 = "6acacb4707c429bf368f32823a8eef0e0737b6318d3e144c78975a4986d155da"
ESCALA = 12                                   # enteros en unidades de 10⁻¹²
TOL_H2 = 5000                                 # 5·10⁻⁹
TOL_C3 = 1                                    # 10⁻¹²
CORRIMIENTO_C1 = 100000                       # 10⁻⁷
TOL_FLINT = Decimal("1e-9")
TOL_TABLA_C5 = Decimal("4e-9")
GABCKE = Decimal("0.017")
REDONDEO_Z = Decimal("1e-12")
CORTE_BAJO = Decimal("200")
SEMILLA = 20261125


def sha256(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def escala(s):
    """Texto decimal -> entero en unidades de 10⁻¹² (exacto; falla si hay más de 12 decimales)."""
    s = s.strip()
    neg = s.startswith("-")
    ent, _, frac = s.lstrip("-").partition(".")
    if len(frac) > ESCALA:
        raise ValueError(f"más de {ESCALA} decimales: {s}")
    v = int(ent) * 10**ESCALA + int((frac + "0" * ESCALA)[:ESCALA])
    return -v if neg else v


def a_texto(v):
    return f"{v // 10**ESCALA}.{v % 10**ESCALA:0{ESCALA}d}"


def correr_motor(binario, args, entrada=None):
    r = subprocess.run([binario, *args], input=entrada, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"el motor falló ({r.returncode}): {r.stderr[-2000:]}")
    return r.stdout, r.stderr


def z_motor(binario, ts, mutante="ninguno", terminos=4):
    out, _ = correr_motor(binario, ["z", "--mutante", mutante, "--terminos", str(terminos)], "\n".join(ts) + "\n")
    return {t: Decimal(z) for t, z in (l.split() for l in out.splitlines())}


def gabcke(t):
    return GABCKE * Decimal(t) ** Decimal("-2.75")


def ceros_en_paralelo(binario, mutante, tramos, carpeta, etiqueta):
    """Corre el motor en varios procesos a la vez (uno por tramo) y devuelve las líneas en orden."""
    procs = []
    for i, (a, b) in enumerate(tramos):
        out = open(carpeta / f"{etiqueta}.parte{i}.txt", "w", encoding="ascii")
        err = open(carpeta / f"{etiqueta}.parte{i}.err", "w", encoding="ascii")
        procs.append((subprocess.Popen([binario, "ceros", a, b, "--mutante", mutante], stdout=out, stderr=err), out, err, i))
    lineas, resumenes = [], []
    for p, out, err, i in procs:
        codigo = p.wait()
        out.close()
        err.close()
        if codigo != 0:
            raise SystemExit(f"el motor falló en el tramo {tramos[i]}: {(carpeta / f'{etiqueta}.parte{i}.err').read_text()[-2000:]}")
    for i in range(len(tramos)):
        lineas.extend((carpeta / f"{etiqueta}.parte{i}.txt").read_text(encoding="ascii").splitlines())
        resumenes.append(json.loads((carpeta / f"{etiqueta}.parte{i}.err").read_text(encoding="ascii")))
        (carpeta / f"{etiqueta}.parte{i}.txt").unlink()
        (carpeta / f"{etiqueta}.parte{i}.err").unlink()
    return lineas, resumenes


def guardar_gz(ruta, lineas):
    with open(ruta, "wb") as f, gzip.GzipFile(fileobj=f, mode="wb", mtime=0, filename="") as g:
        for j, l in enumerate(lineas, start=1):
            _, gam, pend = l.split()
            g.write(f"{j} {gam} {pend}\n".encode("ascii"))


def bajas(binario, mutante, oraculo_b):
    """B1 y B2: los criterios P1 y P2 de TC003B, con los Z de FLINT de evidence/TC003B/oraculo.json."""
    ts = list(oraculo_b["Z_piloto"].keys())
    ref = {t: tuple(Decimal(x) for x in oraculo_b["Z_piloto"][t]) for t in ts}
    err = {k: {t: abs(v - ref[t][0]) for t, v in z_motor(binario, ts, mutante, k).items()} for k in range(5)}
    b1 = {}
    for nombre, filtro in (("100_a_200", lambda t: Decimal(t) < CORTE_BAJO), ("200_a_1000", lambda t: Decimal(t) >= CORTE_BAJO)):
        sel = [t for t in ts if filtro(t)]
        med = {f"e{k}/e{k-1}": str(statistics.median([err[k][t] / err[k - 1][t] for t in sel if err[k - 1][t] > 0])) for k in range(1, 5)}
        b1[nombre] = {"puntos": len(sel), "medianas": med, "cumple": all(Decimal(v) <= Decimal("0.5") for v in med.values())}
    malos, peor = [], Decimal(0)
    for t in ts:
        if Decimal(t) < CORTE_BAJO:
            continue
        cota = gabcke(t) + REDONDEO_Z + ref[t][1]
        peor = max(peor, err[4][t] / cota)
        if err[4][t] > cota:
            malos.append({"t": t, "e4": str(err[4][t]), "cota": str(cota)})
    return ({"detalle": b1, "cumple": all(v["cumple"] for v in b1.values())},
            {"puntos": sum(1 for t in ts if Decimal(t) >= CORTE_BAJO), "fallan": len(malos), "primeros_que_fallan": malos[:10],
             "max_e4_sobre_cota": str(peor), "cumple": not malos})


def modo_regresion(a):
    sha_b = sha256(a.ceros_b)
    with gzip.open(a.ceros_b, "rt", encoding="ascii") as f:
        ref = [l.split() for l in f.read().splitlines()]
    out, err = correr_motor(a.motor, ["ceros", REG_T0, REG_T1, "--mutante", "ninguno"])
    nuevo = [l.split() for l in out.splitlines()]
    guardar_gz(a.salida, out.splitlines())
    distintos, peor = [], 0
    for j, (r, n) in enumerate(zip(ref, nuevo)):
        if r[1:] != n[1:]:
            distintos.append(j + 1)
            peor = max(peor, abs(escala(r[1]) - escala(n[1])))
    with open(a.oraculo_b, encoding="utf-8") as f:
        oraculo_b = json.load(f)
    b1, b2 = bajas(a.motor, "ninguno", oraculo_b)
    res = {"ceros_b_sha256": sha_b, "ceros_b_sha256_esperado": SHA_CEROS_B, "lineas_tc003b": len(ref), "lineas_nuevas": len(nuevo),
           "lineas_distintas": len(distintos), "primeras_distintas": distintos[:20], "max_dif_gamma": a_texto(peor),
           "resumen_motor": json.loads(err), "B1": b1, "B2": b2, "motor_sha256": sha256(a.motor)}
    res["P_identico"] = sha_b == SHA_CEROS_B and len(ref) == len(nuevo) and not distintos
    return res, 0 if res["P_identico"] else 1


def leer_zeros6(ruta, hasta):
    out = []
    with gzip.open(ruta, "rt", encoding="ascii") as f:
        for linea in f:
            if linea.strip():
                out.append(escala(linea))
                if len(out) >= hasta:
                    break
    return out


def modo_real(a):
    with open(a.oraculo, encoding="utf-8") as f:
        oraculo = json.load(f)
    with open(a.oraculo_b, encoding="utf-8") as f:
        oraculo_b = json.load(f)
    carpeta = Path(a.salida).parent
    sha6 = sha256(a.tabla)
    res = {"mutante": a.mutante, "rango": [T0, T1], "motor_sha256": sha256(a.motor), "zeros6_sha256": sha6}
    ap_out, _ = correr_motor(a.motor, ["autoprueba"])
    res["autoprueba"] = json.loads(ap_out)
    t_ini = time.time()
    lineas, resumenes = ceros_en_paralelo(a.motor, a.mutante, [(T0, CORTE_PROCESOS), (CORTE_PROCESOS, T1)], carpeta, Path(a.salida).stem)
    res["segundos_motor_pared"] = round(time.time() - t_ini, 2)
    res["resumen_motor"] = resumenes
    guardar_gz(a.salida, lineas)
    ceros = [escala(l.split()[1]) for l in lineas]
    pend = [float(l.split()[2]) for l in lineas]
    del lineas
    res["ordenados"] = all(x < y for x, y in zip(ceros, ceros[1:]))
    n_t0 = oraculo["N"][T0]

    # H0 · valor de Z
    ts = list(oraculo["Z_H0"].keys())
    zm = z_motor(a.motor, ts, a.mutante)
    fallan0, peor0, maxd0 = [], Decimal(0), Decimal(0)
    for t in ts:
        zf, rf = (Decimal(x) for x in oraculo["Z_H0"][t])
        d = abs(zm[t] - zf)
        cota = gabcke(t) + REDONDEO_Z + rf
        maxd0, peor0 = max(maxd0, d), max(peor0, d / cota)
        if d > cota:
            fallan0.append({"t": t, "motor": str(zm[t]), "flint": str(zf), "dif": str(d), "cota": str(cota)})
    res["H0_valor_Z"] = {"puntos": len(ts), "fallan": len(fallan0), "primeros_que_fallan": fallan0[:10], "max_dif": str(maxd0),
                         "max_dif_sobre_cota": str(peor0), "cumple": not fallan0}

    # H1 · conteo por bloques
    fr = [escala(b) for b in FRONTERAS]

    def conteo_bloques(lista):
        filas = []
        for k in range(len(fr) - 1):
            motor = bisect.bisect_left(lista, fr[k + 1]) - bisect.bisect_left(lista, fr[k])
            esperado = oraculo["N"][FRONTERAS[k + 1]] - oraculo["N"][FRONTERAS[k]]
            filas.append([FRONTERAS[k], FRONTERAS[k + 1], motor, esperado])
        return filas

    filas = conteo_bloques(ceros)
    malos1 = [f for f in filas if f[2] != f[3]]
    res["H1_conteo_bloques"] = {"bloques": len(filas), "bloques_que_fallan": malos1, "total_motor": len(ceros),
                                "total_esperado": oraculo["N"][T1] - n_t0, "cumple": not malos1, "tabla": filas}

    # H2 · zeros6 (enteros escalados)
    tabla = leer_zeros6(a.tabla, n_t0 + len(ceros) + 2)
    n0 = bisect.bisect_left(tabla, escala(T0))

    def compara_tabla(lista, tol):
        fallan, peor, j_peor = [], 0, None
        for j, g in enumerate(lista):
            n = n0 + j
            if n >= len(tabla):
                fallan.append(j)
                continue
            d = abs(g - tabla[n])
            if d > peor:
                peor, j_peor = d, j
            if d > tol:
                fallan.append(j)
        return fallan, peor, j_peor

    f2, peor2, jp2 = compara_tabla(ceros, TOL_H2)
    res["H2_zeros6"] = {"comparados": len(ceros), "n0_tabla": n0, "fallan": len(f2), "peor_dif": a_texto(peor2),
                        "peor_n": None if jp2 is None else n0 + jp2 + 1, "cumple": not f2,
                        "detalle": [{"n": n0 + j + 1, "motor": a_texto(ceros[j]),
                                     "zeros6": a_texto(tabla[n0 + j]) if n0 + j < len(tabla) else None,
                                     "dif": a_texto(abs(ceros[j] - tabla[n0 + j])) if n0 + j < len(tabla) else None,
                                     "pendiente": pend[j]} for j in f2[:20]]}
    difs = sorted(abs(g - tabla[n0 + j]) for j, g in enumerate(ceros) if n0 + j < len(tabla))
    if difs:
        res["obs_dif_zeros6"] = {"mediana": a_texto(difs[len(difs) // 2]), "p99": a_texto(difs[int(len(difs) * 0.99)]),
                                 "max": a_texto(difs[-1]), "mayores_4e-9": sum(1 for d in difs if d > 4000)}
    if pend:
        k = min(range(len(pend)), key=lambda i: abs(pend[i]))
        res["obs_pendiente_minima"] = {"n": n_t0 + k + 1, "cero": a_texto(ceros[k]), "pendiente": pend[k]}

    # H3 · FLINT en vivo en S
    vivo = {int(n): (Decimal(m), Decimal(r)) for n, (m, r) in oraculo["ceros_S"].items()}
    fallan3, peor3, n_peor3 = [], Decimal(0), None
    for n, (m, r) in sorted(vivo.items()):
        j = n - n_t0 - 1
        if not 0 <= j < len(ceros):
            fallan3.append({"n": n, "motivo": "sin cero del motor"})
            continue
        d = abs(Decimal(a_texto(ceros[j])) - m)
        if d > peor3:
            peor3, n_peor3 = d, n
        if d > TOL_FLINT + r:
            fallan3.append({"n": n, "motor": a_texto(ceros[j]), "flint": str(m), "dif": str(d), "pendiente": pend[j]})
    res["H3_flint_vivo"] = {"comparados": len(vivo), "fallan": len(fallan3), "primeros_que_fallan": fallan3[:20],
                            "peor_dif": str(peor3), "peor_n": n_peor3, "cumple": not fallan3}

    # B1, B2 · guardianes de baja altura de TC003B
    res["B1"], res["B2"] = bajas(a.motor, a.mutante, oraculo_b)

    res["G1_conteo_mata"] = not res["H1_conteo_bloques"]["cumple"]
    res["G2_tabla_mata"] = not res["H2_zeros6"]["cumple"]
    mata = res["G1_conteo_mata"] or res["G2_tabla_mata"]
    res["veredicto_mutante"] = ("KILLED" if mata else "SURVIVED") if a.mutante != "ninguno" else ("PASS" if not mata else "FALLA")

    codigo = 0
    if a.mutante == "ninguno":
        c = {}
        idx = random.Random(SEMILLA).randrange(len(ceros))
        movidos = list(ceros)
        movidos[idx] += CORRIMIENTO_C1
        f, _, _ = compara_tabla(movidos, TOL_H2)
        c["C1_un_cero_corrido"] = {"n": n0 + idx + 1, "fallan": [n0 + j + 1 for j in f[:5]], "responde": f == [idx]}
        f, _, _ = compara_tabla(ceros[1:], TOL_H2)
        c["C2_desfase"] = {"fallan": len(f), "de": len(ceros) - 1, "responde": len(f) > 0.99 * (len(ceros) - 1)}
        f, _, _ = compara_tabla(ceros, TOL_C3)
        c["C3_tolerancia_1e-12"] = {"fallan": len(f), "de": len(ceros), "responde": len(f) > 0.5 * len(ceros)}
        sin_uno = ceros[:idx] + ceros[idx + 1:]
        malos4 = [x for x in conteo_bloques(sin_uno) if x[2] != x[3]]
        k_esperado = bisect.bisect_right(fr, ceros[idx]) - 1
        c["C4_conteo_sin_un_cero"] = {"bloques_que_fallan": malos4, "bloque_del_cero": FRONTERAS[k_esperado],
                                      "responde": len(malos4) == 1 and malos4[0][0] == FRONTERAS[k_esperado]}
        malos5, peor5 = [], Decimal(0)
        for n, (m, r) in vivo.items():
            d = abs(Decimal(a_texto(tabla[n - 1])) - m)
            peor5 = max(peor5, d)
            if d > TOL_TABLA_C5 + r:
                malos5.append({"n": n, "zeros6": a_texto(tabla[n - 1]), "flint": str(m), "dif": str(d)})
        c["C5_zeros6_vs_flint_en_S"] = {"comparados": len(vivo), "peor_dif": str(peor5), "fallan": malos5[:10], "responde": not malos5}
        c["C6_autoprueba"] = {"responde": bool(res["autoprueba"]["pasa"] and all(r_["autoprueba"]["pasa"] for r_ in resumenes))}
        c["C7_sha256_zeros6"] = {"observado": sha6, "esperado": SHA_ZEROS6, "responde": sha6 == SHA_ZEROS6}
        res["controles"] = c
        res["controles_responden"] = all(v["responde"] for v in c.values())
        codigo = 0 if res["controles_responden"] else 2
    return res, codigo


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--modo", choices=["regresion", "real"], required=True)
    ap.add_argument("--mutante", default="ninguno", choices=["ninguno", "c4-constante", "fase-f64"])
    ap.add_argument("--motor", required=True)
    ap.add_argument("--oraculo")
    ap.add_argument("--oraculo-b", required=True, help="evidence/TC003B/oraculo.json (Z de FLINT en t = 100…990)")
    ap.add_argument("--ceros-b", help="evidence/TC003B/real.ceros.gz (regresión)")
    ap.add_argument("--tabla")
    ap.add_argument("--json", required=True)
    ap.add_argument("--salida", required=True, help="lista de ceros del motor, .gz (carpeta ignorada en git)")
    a = ap.parse_args()
    t_ini = time.time()
    res, codigo = modo_regresion(a) if a.modo == "regresion" else modo_real(a)
    res["segundos_total"] = round(time.time() - t_ini, 2)
    res["codigo_salida"] = codigo
    with open(a.json, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1, ensure_ascii=False)
    claves = ("P_identico", "lineas_distintas", "veredicto_mutante", "controles_responden", "segundos_motor_pared", "segundos_total")
    resumen = {k: res[k] for k in claves if k in res}
    for h in ("H0_valor_Z", "H1_conteo_bloques", "H2_zeros6", "H3_flint_vivo", "B1", "B2"):
        if h in res:
            resumen[h] = res[h]["cumple"]
    print(json.dumps(resumen, ensure_ascii=False))
    return codigo


if __name__ == "__main__":
    sys.exit(main())
