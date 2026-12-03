"""TC024 · ¿Qué tan difícil es des-multiplicar? Registro previo: prereg/TC024-estres-de-candados.md

Solo semiprimos generados aquí con semilla fija (SHAKE-256 en contador). Nunca llaves de nadie.

Uso:
  python3 -u tc024.py h1 <salida>                  multiplicar (H1) y el control del reloj
  python3 -u tc024.py h2 <metodo> <salida>         des-multiplicar (H2): tentativa | rho | flint
  python3 -u tc024.py h3 <salida>                  candados mal hechos (H3) y el de control
  python3 -u tc024.py cver <salida>                control del verificador (C-VER)
Opciones: --semilla-base (por defecto TC024), --presupuesto-s, --tope-s (para el humo).
Cada intento corre en un proceso hijo con tope de tiempo y de memoria (RLIMIT_AS); el padre lo mata al tope.
El tiempo se mide dentro del hijo (perf_counter y process_time) solo alrededor del método.
"""
import argparse
import hashlib
import json
import math
import multiprocessing as mp
import os
import resource
import statistics
import sys
import time
import timeit

import flint
import gmpy2
from gmpy2 import mpz

MB = 1 << 20


# ---------------------------------------------------------------- generador
class Flujo:
    """Bits deterministas: SHAKE-256(semilla || '/' || contador)."""

    def __init__(self, semilla):
        self.semilla = semilla.encode()
        self.k = 0

    def bits(self, k):
        nb = (k + 7) // 8
        h = hashlib.shake_256(self.semilla + b"/" + str(self.k).encode()).digest(nb)
        self.k += 1
        return int.from_bytes(h, "big") >> (8 * nb - k)


def primo_de(f, k):
    """Primo de exactamente k bits con los dos bits altos en 1 (k >= 4). Prueba: gmpy2.is_prime (MR, 30 rondas)."""
    intentos = 0
    while True:
        c = f.bits(k) | (3 << (k - 2)) | 1
        intentos += 1
        if gmpy2.is_prime(c, 30):
            return int(c), intentos


def semiprimo(bits, semilla):
    """n = p·q balanceado: p y q de bits/2 bits cada uno, p != q, n de exactamente `bits` bits."""
    f = Flujo(semilla)
    k = bits // 2
    p, _ = primo_de(f, k)
    while True:
        q, _ = primo_de(f, k)
        if q != p:
            break
    p, q = min(p, q), max(p, q)
    n = p * q
    assert n.bit_length() == bits, (bits, n.bit_length())
    return p, q, n


# ---------------------------------------------------------------- verificación independiente
def es_primo_indep(x):
    """Test independiente del generador (gmpy2): FLINT. Prueba completa hasta 1100 bits; arriba, BPSW de FLINT."""
    x = flint.fmpz(x)
    if x.bit_length() <= 1100:
        return bool(x.is_prime()), "flint.is_prime (prueba)"
    return bool(x.is_probable_prime()), "flint.is_probable_prime (BPSW)"


def verificar(n, f):
    """¿f es un factor propio de n y n = f·(n/f) con los dos primos? Multiplica de vuelta y prueba con FLINT y gmpy2."""
    if f is None:
        return {"ok": None}
    f = int(f)
    if not (1 < f < n) or n % f:
        return {"ok": False, "motivo": "no es factor propio"}
    g = n // f
    producto = f * g == n
    pf, cual = es_primo_indep(f)
    pg, _ = es_primo_indep(g)
    gm = bool(gmpy2.is_prime(f, 30)) and bool(gmpy2.is_prime(g, 30))
    return {"ok": bool(producto and pf and pg and gm), "producto": producto, "f_primo": pf, "g_primo": pg,
            "gmpy2_ambos_primos": gm, "test": cual}


# ---------------------------------------------------------------- métodos (corren en el hijo)
def m_tentativa(n, limite=None):
    """División por tentativa ingenua en Python puro: 2 y luego impares 3, 5, 7, … hasta √n (o hasta `limite`)."""
    if n % 2 == 0:
        return 2, 1
    r = math.isqrt(n) if limite is None else min(math.isqrt(n), limite)
    d = 3
    while d <= r:
        if n % d == 0:
            return d, (d - 1) // 2 + 1
        d += 2
    return None, (d - 1) // 2


def m_rho(n, c0=1):
    """Pollard ρ con la variante de Brent (1980), producto de 128 diferencias por mcd, aritmética gmpy2. Pasos = evaluaciones de x² + c."""
    n = mpz(n)
    if n % 2 == 0:
        return 2, 1, 0
    pasos = 0
    reinicios = 0
    c = mpz(c0)
    m = 128
    while True:
        y, r, q, g = mpz(2), 1, mpz(1), mpz(1)
        x = ys = y
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            pasos += r
            k = 0
            while k < r and g == 1:
                ys = y
                t = min(m, r - k)
                for _ in range(t):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                pasos += t
                g = gmpy2.gcd(q, n)
                k += m
            r *= 2
        if g == n:
            g = mpz(1)
            while g == 1:
                ys = (ys * ys + c) % n
                pasos += 1
                g = gmpy2.gcd(abs(x - ys), n)
        if g != n:
            return int(g), pasos, reinicios
        c += 1
        reinicios += 1


def m_flint(n):
    """fmpz.factor de python-flint (FLINT 3.6.0, fmpz_factor). Devuelve el menor primo."""
    fs = flint.fmpz(n).factor()
    return int(min(p for p, e in fs)), len(fs)


def a_fermat(n, iteraciones=1 << 20):
    """Fermat: a desde ⌈√n⌉; busca a² − n cuadrado. Presupuesto 2²⁰ iteraciones (el de TC009)."""
    n = mpz(n)
    a = gmpy2.isqrt(n)
    if a * a < n:
        a += 1
    for i in range(1, iteraciones + 1):
        b2 = a * a - n
        if gmpy2.is_square(b2):
            return int(a - gmpy2.isqrt(b2)), i
        a += 1
    return None, iteraciones


def _criba(B):
    s = bytearray([1]) * (B + 1)
    s[0] = s[1] = 0
    for i in range(2, math.isqrt(B) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(range(i * i, B + 1, i)))
    return [i for i in range(B + 1) if s[i]]


def a_pm1(n, B=1 << 20):
    """Pollard p − 1, solo etapa 1, cota B = 2²⁰, base 2 (los de TC009): a = 2^(∏ pᵉ ≤ B) mod n, g = mcd(a − 1, n)."""
    n = mpz(n)
    a = mpz(2)
    for p in _criba(B):
        pe = p
        while pe * p <= B:
            pe *= p
        a = gmpy2.powmod(a, pe, n)
    g = gmpy2.gcd(a - 1, n)
    return (int(g) if 1 < g < n else None), int(g == n)


METODOS = {
    "tentativa": lambda n: m_tentativa(n),
    "rho": lambda n: m_rho(n),
    "flint": lambda n: m_flint(n),
    "A-fermat": lambda n: a_fermat(n),
    "A-pm1": lambda n: a_pm1(n),
    "A-tentativa": lambda n: m_tentativa(n, limite=1 << 24),
    "A-rho": lambda n: m_rho(n),
    "A-flint": lambda n: m_flint(n),
}


def _hijo(conn, metodo, n, limite_as):
    try:
        if limite_as:
            resource.setrlimit(resource.RLIMIT_AS, (limite_as, limite_as))
        t0, c0 = time.perf_counter(), time.process_time()
        try:
            res, err = METODOS[metodo](n), None
        except BaseException as e:  # noqa: BLE001 — se reporta tal cual
            res, err = None, repr(e)
        t, c = time.perf_counter() - t0, time.process_time() - c0
        conn.send({"res": res, "t_s": t, "cpu_s": c, "error": err,
                   "rss_max_kb": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss})
    finally:
        conn.close()


def intentar(metodo, n, tope_s, limite_as):
    ctx = mp.get_context("fork")
    lect, escr = ctx.Pipe(False)
    p = ctx.Process(target=_hijo, args=(escr, metodo, n, limite_as))
    t0 = time.perf_counter()
    p.start()
    escr.close()
    if lect.poll(tope_s):
        try:
            d = lect.recv()
        except EOFError:
            p.join()
            return {"estado": "cayó", "codigo_hijo": p.exitcode, "t_s": time.perf_counter() - t0}
        p.join()
        d["estado"] = "error" if d["error"] else "terminó"
        return d
    p.kill()
    p.join()
    return {"estado": "tope", "t_s": time.perf_counter() - t0, "codigo_hijo": p.exitcode}


# ---------------------------------------------------------------- H1
def h1(salida, base):
    filas = []
    for k in (16, 32, 64, 128, 256, 512, 1024, 2048):
        f = Flujo(f"{base}/h1/{k}/v1")
        p, _ = primo_de(f, k)
        q, _ = primo_de(f, k)
        for impl, P, Q in (("int de Python", p, q), ("gmpy2.mpz", mpz(p), mpz(q))):
            tm = timeit.Timer("P * Q", globals={"P": P, "Q": Q})
            numero, _ = tm.autorange()
            numero = max(numero, 10000)
            reps = [x / numero for x in tm.repeat(repeat=15, number=numero)]
            fila = {"k_bits": k, "n_bits": (p * q).bit_length(), "impl": impl, "numero": numero, "repeticiones": 15,
                    "mediana_s": statistics.median(reps), "min_s": min(reps), "max_s": max(reps),
                    "producto_correcto": int(P * Q) == p * q}
            filas.append(fila)
            print(f"H1 {impl:14s} p,q de {k:4d} bits  mediana {fila['mediana_s'] * 1e9:9.1f} ns  (min {fila['min_s'] * 1e9:.1f}, max {fila['max_s'] * 1e9:.1f})", flush=True)
    # Control del reloj: el mismo cronómetro tiene que ver más de 1 ms en algo lento (tentativa sobre un semiprimo de 40 bits).
    p, q, n = semiprimo(40, f"{base}/h1/control/v1")
    tm = timeit.Timer("m_tentativa(N)", globals={"m_tentativa": m_tentativa, "N": n})
    reps = [x / 3 for x in tm.repeat(repeat=5, number=3)]
    ctrl = {"n": n, "n_bits": 40, "mediana_s": statistics.median(reps), "factor": m_tentativa(n)[0]}
    print(f"H1 control: tentativa sobre un semiprimo de 40 bits, mediana {ctrl['mediana_s'] * 1e3:.2f} ms", flush=True)
    json.dump({"filas": filas, "control_reloj": ctrl}, open(os.path.join(salida, "h1.json"), "w"), ensure_ascii=False, indent=1)


# ---------------------------------------------------------------- H2
TAMANOS = {
    "tentativa": list(range(20, 121, 4)),
    "rho": list(range(20, 201, 4)),
    "flint": list(range(20, 200, 4)) + list(range(200, 401, 10)),
}
TOPES = {"tentativa": 60, "rho": 120, "flint": 300}
PRESUPUESTOS = {"tentativa": 15 * 60, "rho": 20 * 60, "flint": 35 * 60}
LIMITE_AS = {"tentativa": 512 * MB, "rho": 512 * MB, "flint": 768 * MB}
REPETICIONES = 3

COLS = ["metodo", "n_bits", "rep", "n", "p", "q", "estado", "t_s", "cpu_s", "pasos", "factor", "verificado", "rss_max_kb", "error"]


def h2(metodo, salida, base, tope_s=None, presupuesto_s=None, tamanos=None):
    tope = tope_s or TOPES[metodo]
    presupuesto = presupuesto_s or PRESUPUESTOS[metodo]
    ruta = os.path.join(salida, f"h2_{metodo}.tsv")
    t_ini = time.time()
    motivo_fin = "se acabaron los tamaños"
    with open(ruta, "w") as out:
        out.write("\t".join(COLS) + "\n")
        for bits in (tamanos or TAMANOS[metodo]):
            topes = 0
            for rep in range(REPETICIONES):
                p, q, n = semiprimo(bits, f"{base}/h2/{bits}/{rep}/v1")
                gen_ok = es_primo_indep(p)[0] and es_primo_indep(q)[0] and p * q == n
                if not gen_ok:
                    print(f"H2 GENERADOR MAL en {bits}/{rep}", flush=True)
                r = intentar(metodo, n, tope, LIMITE_AS[metodo])
                factor = pasos = None
                if r["estado"] == "terminó":
                    res = r["res"]
                    factor = res[0]
                    pasos = res[1] if metodo != "flint" else None
                v = verificar(n, factor)
                topes += r["estado"] == "tope"
                fila = [metodo, bits, rep, n, p, q, r["estado"], f"{r['t_s']:.6g}", f"{r.get('cpu_s', float('nan')):.6g}",
                        pasos if pasos is not None else "", factor if factor is not None else "",
                        {True: "sí", False: "NO", None: ""}[v["ok"]] + ("" if gen_ok else " (generador mal)"),
                        r.get("rss_max_kb", ""), r.get("error") or ""]
                out.write("\t".join(map(str, fila)) + "\n")
                out.flush()
                print(f"H2 {metodo:9s} {bits:4d} bits rep {rep}: {r['estado']:7s} {r['t_s']:10.4f} s  pasos={pasos}  verificado={fila[11]}", flush=True)
            if topes:
                motivo_fin = f"tope de {tope} s en {bits} bits ({topes} de {REPETICIONES})"
                break
            if time.time() - t_ini > presupuesto:
                motivo_fin = f"presupuesto de {presupuesto} s agotado después de {bits} bits"
                break
    resumen = {"metodo": metodo, "tope_s": tope, "presupuesto_s": presupuesto, "limite_as_bytes": LIMITE_AS[metodo],
               "repeticiones": REPETICIONES, "motivo_fin": motivo_fin, "duracion_s": round(time.time() - t_ini, 1)}
    json.dump(resumen, open(os.path.join(salida, f"h2_{metodo}.json"), "w"), ensure_ascii=False, indent=1)
    print(f"H2 {metodo}: fin ({motivo_fin}), {resumen['duracion_s']} s", flush=True)


# ---------------------------------------------------------------- H3
H3_ATAQUES = [("A-fermat", 60), ("A-pm1", 60), ("A-tentativa", 60), ("A-rho", 60), ("A-flint", 120)]
H3_AS = 1024 * MB
NBITS = 2048


def primo_bits_exactos(f, k):
    return primo_de(f, k)[0]


def candados(base):
    """Los cinco candados de 2048 bits. Devuelve [(id, descripción, p, q, n, datos)]."""
    out = []
    # Control: p y q de 1024 bits, aleatorios.
    f = Flujo(f"{base}/h3/control/v1")
    p = primo_bits_exactos(f, 1024)
    q = primo_bits_exactos(f, 1024)
    out.append(("CONTROL", "bien hecho: p y q de 1024 bits al azar", p, q, p * q, {}))
    # M1: p = q.
    f = Flujo(f"{base}/h3/M1/v1")
    p = primo_bits_exactos(f, 1024)
    out.append(("M1", "p = q", p, p, p * p, {}))
    # M2: q = siguiente primo después de p + 2^500.
    f = Flujo(f"{base}/h3/M2/v1")
    p = primo_bits_exactos(f, 1024)
    q = int(gmpy2.next_prime(p + (1 << 500)))
    out.append(("M2", "q = siguiente primo después de p + 2^500", p, q, p * q, {"log2_q_menos_p": math.log2(q - p)}))
    # M3: p − 1 = 2·(primos distintos < 2^16) → p − 1 es 2^16-liso.
    f = Flujo(f"{base}/h3/M3/v1")
    chicos = _criba(1 << 16)[1:]  # sin el 2
    intentos = 0
    while True:
        intentos += 1
        usados, prod = set(), 2
        while prod.bit_length() < 1010:
            r = chicos[f.bits(16) % len(chicos)]
            if r not in usados:
                usados.add(r)
                prod *= r
        p = prod + 1
        if gmpy2.is_prime(p, 30):
            break
    kq = NBITS - p.bit_length()
    while True:
        q = primo_bits_exactos(f, kq)
        if (p * q).bit_length() == NBITS:
            break
        kq += 1 if (p * q).bit_length() < NBITS else -1
    out.append(("M3", "p − 1 liso: p − 1 = 2·∏ primos distintos < 2^16", p, q, p * q,
                {"intentos_para_p": intentos, "primos_en_p_menos_1": len(usados) + 1, "p_bits": p.bit_length(),
                 "mayor_primo_de_p_menos_1": max(usados)}))
    # M4: un primo de 20 bits escondido: n = p·q con p de 20 bits y q de 2028 bits.
    f = Flujo(f"{base}/h3/M4/v1")
    p = primo_bits_exactos(f, 20)
    q = primo_bits_exactos(f, NBITS - 20)
    out.append(("M4", "primo chico escondido: p de 20 bits, q de 2028 bits", p, q, p * q, {}))
    return out


def g1(p, q, nlen):
    """Guardián G1 de TC009: |p − q| > 2^(nlen/2 − 100)."""
    return abs(p - q) > (1 << (nlen // 2 - 100))


def h3(salida, base):
    filas = []
    for cid, desc, p, q, n, datos in candados(base):
        info = {"id": cid, "descripcion": desc, "n_bits": n.bit_length(), "p_bits": p.bit_length(), "q_bits": q.bit_length(),
                "p_primo": es_primo_indep(p), "q_primo": es_primo_indep(q), "producto": p * q == n,
                "G1_pasa": g1(p, q, n.bit_length()), "n": str(n), "p": str(p), "q": str(q), **datos, "ataques": []}
        print(f"H3 {cid}: {desc}; n de {info['n_bits']} bits; G1 {'pasa' if info['G1_pasa'] else 'RECHAZA'}", flush=True)
        for ataque, tope in H3_ATAQUES:
            r = intentar(ataque, n, tope, H3_AS)
            factor = extra = None
            if r["estado"] == "terminó":
                factor, extra = r["res"]
            v = verificar(n, factor)
            abrio = bool(v["ok"])
            info["ataques"].append({"ataque": ataque, "tope_s": tope, "estado": r["estado"], "t_s": r["t_s"],
                                    "cpu_s": r.get("cpu_s"), "abrio": abrio, "factor": str(factor) if factor else None,
                                    "extra": extra, "verificacion": v, "error": r.get("error"), "codigo_hijo": r.get("codigo_hijo"),
                                    "rss_max_kb": r.get("rss_max_kb")})
            print(f"H3 {cid:7s} {ataque:12s} {r['estado']:7s} {r['t_s']:10.4f} s  abrió={'SÍ' if abrio else 'no'}  extra={extra}  {r.get('error') or ''}", flush=True)
        filas.append(info)
        json.dump(filas, open(os.path.join(salida, "h3.json"), "w"), ensure_ascii=False, indent=1)
    print("H3: fin", flush=True)


# ---------------------------------------------------------------- C-VER
def cver(salida, base):
    """El verificador tiene que rechazar factores falsos: f + 2, 1, n, un primo que no divide y un compuesto que divide (n = p·q·r)."""
    p, q, n = semiprimo(64, f"{base}/cver/v1")
    r = primo_de(Flujo(f"{base}/cver/r/v1"), 32)[0]
    casos = [("bueno", n, p, True), ("f + 2", n, p + 2, False), ("1", n, 1, False), ("n", n, n, False),
             ("primo que no divide", n, int(gmpy2.next_prime(q)), False),
             ("compuesto que divide (n = p·q·r, f = p·q)", n * r, p * q, False)]
    out = []
    for nombre, N, f, esperado in casos:
        v = verificar(N, f)
        out.append({"caso": nombre, "esperado_ok": esperado, "ok": v["ok"], "responde": bool(v["ok"]) == esperado})
        print(f"C-VER {nombre:45s} ok={v['ok']}  esperado={esperado}  {'✓' if out[-1]['responde'] else '✗'}", flush=True)
    json.dump(out, open(os.path.join(salida, "cver.json"), "w"), ensure_ascii=False, indent=1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("parte", choices=["h1", "h2", "h3", "cver"])
    ap.add_argument("resto", nargs="+")
    ap.add_argument("--semilla-base", default="TC024")
    ap.add_argument("--tope-s", type=float)
    ap.add_argument("--presupuesto-s", type=float)
    ap.add_argument("--tamanos", help="lista separada por comas (solo humo)")
    a = ap.parse_intermixed_args()
    print(f"# python {sys.version.split()[0]}  python-flint {flint.__version__} (FLINT {flint.__FLINT_VERSION__})  gmpy2 {gmpy2.version()}  "
          f"hilos FLINT {flint.ctx.threads}  semilla {a.semilla_base}", flush=True)
    salida = a.resto[-1]
    os.makedirs(salida, exist_ok=True)
    if a.parte == "h1":
        h1(salida, a.semilla_base)
    elif a.parte == "h2":
        tam = [int(x) for x in a.tamanos.split(",")] if a.tamanos else None
        h2(a.resto[0], salida, a.semilla_base, a.tope_s, a.presupuesto_s, tam)
    elif a.parte == "h3":
        h3(salida, a.semilla_base)
    else:
        cver(salida, a.semilla_base)


if __name__ == "__main__":
    main()
