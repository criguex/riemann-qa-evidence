"""TC009: densidad de primos, monitores, claves débiles y MODELO contrafactual.
Registro previo: prereg/TC009-densidad-primos-y-monitores.md
Uso (desde la raíz del repo, con el recibo de tools/evidencia.py):
  python -I experiments/TC009/tc009.py a evidence/TC009
  python -I experiments/TC009/tc009.py b evidence/TC009
  python -I experiments/TC009/tc009.py c evidence/TC009
  python -I experiments/TC009/tc009.py d evidence/TC009
"""
import gzip
import hashlib
import json
import math
import random
import sys
import time
from pathlib import Path

import gmpy2
import numpy as np
import sympy
from flint import fmpz
from gmpy2 import mpz

UMBRAL_Z = 3.0
ZEROS_SHA = "0d17d50f8b2a8bd128219ea03c8bce55d7d947ec8f27d7f56f30973c2e91bad0"


# ------------------------------------------------------------- generador

def gen(semilla, bits, i):
    """Candidato impar de `bits` bits: SHAKE-256 en modo contador (ver registro previo)."""
    datos = semilla.encode() + b"\x00" + bits.to_bytes(4, "big") + i.to_bytes(8, "big")
    v = int.from_bytes(hashlib.shake_256(datos).digest(bits // 8), "big")
    return v | (1 << (bits - 1)) | 1


def fuerte(n, a):
    """n pseudoprimo fuerte a la base a (Miller-Rabin, una ronda)."""
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    x = int(gmpy2.powmod(a, d, n))
    if x == 1 or x == n - 1:
        return True
    for _ in range(s - 1):
        x = x * x % n
        if x == n - 1:
            return True
    return False


def mr25(n):
    nb = n.bit_length() // 8 + 16
    for j in range(25):
        h = hashlib.shake_256(b"TC009/mr/v1\x00" + n.to_bytes((n.bit_length() + 7) // 8, "big") + j.to_bytes(4, "big")).digest(nb)
        a = 2 + int.from_bytes(h, "big") % (n - 3)
        if not fuerte(n, a):
            return False
    return True


def bpsw(n):
    return bool(gmpy2.is_bpsw_prp(mpz(n)))


# ------------------------------------------------------------- monitor

def factor_criba(B):
    """F(B) = prod_{3 <= p <= B primo} p/(p-1); 1 si B < 3."""
    f = 1.0
    for p in sympy.primerange(3, B + 1):
        f *= p / (p - 1)
    return f


def monitor_z(cands, K, B=1):
    F = factor_criba(B)
    ps = [min(1.0, F * 2.0 / math.log(n)) for n in cands]
    E = math.fsum(ps)
    V = math.fsum(p * (1 - p) for p in ps)
    z = (K - E) / math.sqrt(V)
    return {"K": K, "N": len(cands), "B": B, "F": F, "E": E, "V": V, "sigma": math.sqrt(V), "z": z, "alerta_z": abs(z) > UMBRAL_Z}


def monitor_dup(cands):
    d = len(cands) - len(set(cands))
    return {"duplicados": d, "alerta_dup": d > 0}


# ------------------------------------------------------------- parte a

def parte_a(carpeta):
    t0 = time.time()
    res = {}
    for bits, N, semilla in ((1024, 100000, "TC009/a/1024/v1"), (2048, 50000, "TC009/a/2048/v1")):
        cands = [gen(semilla, bits, i) for i in range(N)]
        primos, dif_flint, fallos_mr = [], 0, 0
        for n in cands:
            b = bpsw(n)
            if b != bool(fmpz(n).is_probable_prime()):
                dif_flint += 1
            if b:
                primos.append(n)
                if not mr25(n):
                    fallos_mr += 1
        m = monitor_z(cands, len(primos), 1)
        m.update(monitor_dup(cands))
        m.update({"bits": bits, "semilla": semilla, "H_z_menor_3": abs(m["z"]) < UMBRAL_Z,
                  "discrepancias_bpsw_vs_flint": dif_flint, "primos_que_fallan_mr25": fallos_mr,
                  "densidad_observada": len(primos) / N, "densidad_esperada": m["E"] / N})
        res[str(bits)] = m
        if bits == 1024:
            (Path(carpeta) / "primos_1024.txt").write_text("\n".join(format(p, "x") for p in primos) + "\n")
    res["duracion_s"] = round(time.time() - t0, 1)
    (Path(carpeta) / "TC009-a.json").write_text(json.dumps(res, indent=1))
    print(json.dumps({k: (v if k == "duracion_s" else {x: v[x] for x in ("K", "E", "sigma", "z", "H_z_menor_3", "duplicados", "discrepancias_bpsw_vs_flint", "primos_que_fallan_mr25")}) for k, v in res.items()}, indent=1))


# ------------------------------------------------------------- parte b

def parte_b(carpeta):
    t0 = time.time()
    N, bits, sem = 20000, 1024, "TC009/b/base/v1"
    base = [gen(sem, bits, i) for i in range(N)]
    out = {}

    def evaluar(nombre, cands, Bs):
        K = sum(1 for n in cands if bpsw(n))
        r = {"dup": monitor_dup(cands), "z": {}}
        for B in Bs:
            r["z"][f"B={B}"] = monitor_z(cands, K, B)
        out[nombre] = r
        return r

    evaluar("base", base, [1, 1000])
    # M1: todos múltiplos de 3
    m1, fuera = [], 0
    for c in base:
        c2 = c - (c % 3)
        if c2 % 2 == 0:
            c2 += 3
        if c2.bit_length() != bits:
            fuera += 1
        m1.append(c2)
    r = evaluar("M1_multiplos_de_3", m1, [1])
    r["fuera_de_rango_bits"] = fuera
    r["todos_multiplos_de_3"] = all(c % 3 == 0 for c in m1)
    # M2: cribado por primos impares <= 1000 (rechazo y redibujo)
    P = 1
    for p in sympy.primerange(3, 1001):
        P *= p
    m2, j = [], 0
    while len(m2) < N:
        c = gen(sem, bits, j)
        j += 1
        if math.gcd(c, P) == 1:
            m2.append(c)
    r = evaluar("M2_cribado_B1000", m2, [1, 1000])
    r["candidatos_dibujados"] = j
    # M3: poca entropía, 500 candidatos distintos
    m3 = [gen(sem, bits, i % 500) for i in range(N)]
    evaluar("M3_500_distintos", m3, [1])
    out["duracion_s"] = round(time.time() - t0, 1)
    (Path(carpeta) / "TC009-b.json").write_text(json.dumps(out, indent=1))
    resumen = {}
    for k, v in out.items():
        if k == "duracion_s":
            continue
        resumen[k] = {"dup": v["dup"], **{bb: (round(z["z"], 2), z["K"], round(z["E"], 1), z["alerta_z"]) for bb, z in v["z"].items()}}
    print(json.dumps(resumen, indent=1))


# ------------------------------------------------------------- parte c

def cargar_primos(carpeta):
    return [int(x, 16) for x in (Path(carpeta) / "primos_1024.txt").read_text().split()]


def fermat(N, presupuesto):
    a = int(gmpy2.isqrt(N))
    if a * a < N:
        a += 1
    b2 = a * a - N
    for it in range(1, presupuesto + 1):
        if gmpy2.is_square(b2):
            b = int(gmpy2.isqrt(b2))
            return (a - b, a + b, it)
        b2 += 2 * a + 1
        a += 1
    return None


def primos_hasta(B):
    s = np.ones(B + 1, dtype=bool)
    s[:2] = False
    for p in range(2, int(B ** 0.5) + 1):
        if s[p]:
            s[p * p::p] = False
    return np.nonzero(s)[0]


def pollard(N, B, primos):
    a = mpz(2)
    Nm = mpz(N)
    for q in primos:
        q = int(q)
        e = int(math.log(B) / math.log(q) + 1e-12)
        while q ** (e + 1) <= B:
            e += 1
        while q ** e > B:
            e -= 1
        a = gmpy2.powmod(a, q ** e, Nm)
    g = int(gmpy2.gcd(a - 1, Nm))
    return g


def guardian_g1(p, q, nlen=2048):
    return abs(p - q) > (1 << (nlen // 2 - 100))


def parte_c(carpeta):
    t0 = time.time()
    PRES = 1 << 20
    B = 1 << 20
    primos_b = primos_hasta(B)
    pool = cargar_primos(carpeta)
    out = {"n_primos_pool": len(pool), "B": B, "presupuesto_fermat": PRES}
    # controles C-c2, C-c3
    out["C_c2"] = {"fermat_10007_10009": fermat(10007 * 10009, 1000), "fermat_1009_99991_presupuesto10": fermat(1009 * 99991, 10)}
    pt = primos_hasta(11)
    out["C_c3"] = {"pollard_2311_1019_B11": pollard(2311 * 1019, 11, pt), "pollard_1019_1031_B11": pollard(1019 * 1031, 11, pt)}
    # claves aleatorias
    claves = [(pool[2 * i], pool[2 * i + 1]) for i in range(len(pool) // 2)]
    g1 = [guardian_g1(p, q) for p, q in claves]
    out["C_c1"] = {"claves": len(claves), "pasan_g1": sum(g1), "min_log2_dif": min(math.log2(abs(p - q)) for p, q in claves)}
    ctl = {"fermat_recuperadas": 0, "pollard_factorizadas": 0, "claves": 20, "seg_fermat": 0.0, "seg_pollard": 0.0}
    for p, q in claves[:20]:
        N = p * q
        t = time.time()
        if fermat(N, PRES) is not None:
            ctl["fermat_recuperadas"] += 1
        ctl["seg_fermat"] += time.time() - t
        t = time.time()
        g = pollard(N, B, primos_b)
        if 1 < g < N:
            ctl["pollard_factorizadas"] += 1
        ctl["seg_pollard"] += time.time() - t
    out["C_c4"] = ctl
    # M4
    m4 = {"claves": [], "rechazadas_por_g1": 0, "fermat_recupera": 0, "max_iter": 0}
    for i in range(20):
        p = pool[40 + i]
        q = int(gmpy2.next_prime(p + (1 << 64)))
        N = p * q
        ok_g1 = guardian_g1(p, q)
        f = fermat(N, PRES)
        rec = f is not None and {f[0], f[1]} == {p, q}
        m4["rechazadas_por_g1"] += (not ok_g1)
        m4["fermat_recupera"] += int(rec)
        if f:
            m4["max_iter"] = max(m4["max_iter"], f[2])
        m4["claves"].append({"bits_p": p.bit_length(), "bits_q": q.bit_length(), "log2_dif": math.log2(q - p), "pasa_g1": ok_g1, "iter": f[2] if f else None, "recupera": rec})
    out["M4"] = m4
    fr = []
    for j, k in enumerate((500, 520, 530, 540, 560)):
        p = pool[70 + j]
        q = int(gmpy2.next_prime(p + (1 << k)))
        N = p * q
        t = time.time()
        f = fermat(N, PRES)
        fr.append({"k": k, "log2_dif": math.log2(q - p), "pasa_g1": guardian_g1(p, q), "recupera": f is not None and {f[0], f[1]} == {p, q},
                   "iter": f[2] if f else None, "seg": round(time.time() - t, 2), "iter_esperadas_log2": round(2 * math.log2(q - p) - 3 - math.log2(math.isqrt(N)), 1)})
    out["M4_frontera"] = fr
    # M5
    rng = random.Random(20261125)
    lista = [int(x) for x in primos_b]
    m5 = {"claves": [], "pasan_g1": 0, "pollard_factoriza": 0, "intentos_total": 0}
    for i in range(5):
        while True:
            m5["intentos_total"] += 1
            m, usados, fallos = 1, set(), 0
            while (2 * m).bit_length() < 1000 and fallos < 200:
                r = rng.choice(lista)
                if r in usados or (2 * m * r).bit_length() > 1024:
                    fallos += 1
                    continue
                usados.add(r)
                m *= r
            p = 2 * m + 1
            if p.bit_length() >= 1000 and bpsw(p) and mr25(p):
                break
        q = pool[80 + i]
        N = p * q
        t = time.time()
        g = pollard(N, B, primos_b)
        g1_ok = guardian_g1(p, q)
        m5["pasan_g1"] += int(g1_ok)
        fact = 1 < g < N and N % g == 0 and g in (p, q)
        m5["pollard_factoriza"] += int(fact)
        m5["claves"].append({"bits_p": p.bit_length(), "bits_q": q.bit_length(), "primos_en_p_menos_1": len(usados), "pasa_g1": g1_ok,
                             "pollard_g_es_p": g == p, "pollard_g_es_N": g == N, "seg": round(time.time() - t, 2)})
    out["M5"] = m5
    out["duracion_s"] = round(time.time() - t0, 1)
    (Path(carpeta) / "TC009-c.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({k: out[k] for k in ("C_c1", "C_c2", "C_c3", "C_c4")}, indent=1))
    print(json.dumps({"M4": {k: v for k, v in m4.items() if k != "claves"}, "M4_frontera": fr, "M5": {k: v for k, v in m5.items() if k != "claves"}}, indent=1))


# ------------------------------------------------------------- parte d (MODELO)

def cargar_ceros():
    ruta = Path("evidence/A/zeros1.gz")
    if hashlib.sha256(ruta.read_bytes()).hexdigest() != ZEROS_SHA:
        raise SystemExit("hash de zeros1.gz distinto: se detiene")
    g = np.array([float(x) for x in gzip.decompress(ruta.read_bytes()).split()])
    assert len(g) == 100000
    return g


def sumas(xs, gam, checkpoints):
    """S_K(x) = sum_{n<=K} Re(x^rho_n / rho_n), rho = 1/2 + i gamma; devuelve {K: S_K(xs)}."""
    lx = np.log(xs)
    S = np.zeros_like(xs)
    res = {}
    bordes = sorted(set(checkpoints) | set(range(2000, len(gam) + 1, 2000)))
    ini = 0
    for fin in bordes:
        g = gam[ini:fin]
        rho = 0.5 + 1j * g
        # x^rho = exp(rho * ln x)
        t = np.exp(np.outer(rho, lx)) / rho[:, None]
        S += t.real.sum(axis=0)
        ini = fin
        if fin in checkpoints:
            res[fin] = S.copy()
    return res


def termino_extra(xs, rhos):
    lx = np.log(xs)
    s = np.zeros_like(xs)
    for rho in rhos:
        s += (np.exp(rho * lx) / rho).real
    return s


def cota(x):
    return np.sqrt(x) * np.log(x) ** 2 / (8 * math.pi)


def parte_d(carpeta):
    t0 = time.time()
    gam = cargar_ceros()
    out = {"rotulo": "MODELO; los primos reales no cambian"}
    # criba y psi verdadero hasta 10^6
    L = 10 ** 6
    es = np.ones(L + 1, dtype=bool)
    es[:2] = False
    for p in range(2, int(L ** 0.5) + 1):
        if es[p]:
            es[p * p::p] = False
    primos = np.nonzero(es)[0]
    out["C_d1"] = {"pi_criba": int(len(primos)), "pi_sympy": int(sympy.primepi(L)), "ok": len(primos) == int(sympy.primepi(L)) == 78498}
    inc = np.zeros(L + 1)
    for p in primos:
        pk = int(p)
        lp = math.log(pk)
        while pk <= L:
            inc[pk] += lp
            pk *= int(p)
    psi = np.cumsum(inc)  # psi[n] = psi(n)
    # H5
    idx = np.arange(1000)
    xs = np.floor(10 ** (2 + 4 * idx / 999)) + 0.5
    ks = [10, 100, 1000, 10000, 100000]
    S = sumas(xs, gam, set(ks))
    ver = psi[np.floor(xs).astype(int)]
    eps = {}
    for K in ks:
        psiK = xs - 2 * S[K] - math.log(2 * math.pi) - 0.5 * np.log(1 - xs ** -2.0)
        eps[K] = float(np.sqrt(np.mean(((psiK - ver) / np.sqrt(xs)) ** 2)))
    out["H5"] = {"E_K": eps, "decreciente_estricto": all(eps[a] > eps[b] for a, b in zip(ks, ks[1:])), "E100000_menor_E10_sobre_10": eps[100000] <= eps[10] / 10}
    # H6: psi verdadero contra la envolvente
    n = np.arange(74, L).astype(float)
    pn = psi[74:L]
    izq = np.abs(pn - n) / cota(n)
    der = np.abs(pn - (n + 1)) / cota(n + 1)
    x0 = 73.2
    r0 = abs(psi[73] - x0) / float(cota(np.array([x0]))[0])
    mi, md = int(np.argmax(izq)), int(np.argmax(der))
    out["H6"] = {"cociente_max_izquierdo": float(izq[mi]), "n_izq": int(n[mi]), "cociente_max_derecho": float(der[md]), "n_der": int(n[md]),
                 "cociente_en_73_2": float(r0), "violaciones": int(np.sum(izq >= 1) + np.sum(der >= 1) + (r0 >= 1))}
    # H7, M6, C-d2 sobre la rejilla grande
    j = np.arange(4000)
    xg = 10 ** (2 + 10 * j / 3999)
    SK = sumas(xg, gam, {100000})[100000]
    gp = float(gam[0])
    base_dev = -2 * SK - math.log(2 * math.pi) - 0.5 * np.log(1 - xg ** -2.0)
    fake = termino_extra(xg, [0.75 + 1j * gp, 0.25 + 1j * gp])
    ctrl = 2 * termino_extra(xg, [0.5 + 1j * gp])
    env = cota(xg)

    def resumen(dev):
        R = np.abs(dev) / env
        alertas = np.nonzero(R > 1)[0]
        return {"max_R": float(R.max()), "x_max_R": float(xg[int(R.argmax())]), "n_alertas": int(len(alertas)),
                "primer_x_alerta": float(xg[alertas[0]]) if len(alertas) else None, "alerta": bool(len(alertas))}

    out["H7_sano"] = resumen(base_dev)
    out["M6_par_falso_beta_0_75"] = resumen(base_dev - 2 * fake)
    out["C_d2_par_en_la_recta"] = resumen(base_dev - 2 * ctrl)
    out["amplitud_par_falso_sobre_cota_en_1e12"] = float(np.max(np.abs(2 * fake[-200:])) / env[-1])
    out["duracion_s"] = round(time.time() - t0, 1)
    (Path(carpeta) / "TC009-d.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


def parte_d2(carpeta):
    """TC009-d2: rejilla 10^4..10^12 (ver prereg/TC009-d2-modelo-sin-rejilla-chica.md). MODELO."""
    t0 = time.time()
    gam = cargar_ceros()
    out = {"rotulo": "MODELO; los primos reales no cambian"}
    j = np.arange(4000)
    xg = 10 ** (4 + 8 * j / 3999)
    SK = sumas(xg, gam, {100000})[100000]
    gp = float(gam[0])
    base_dev = -2 * SK - math.log(2 * math.pi) - 0.5 * np.log(1 - xg ** -2.0)
    env = cota(xg)

    def resumen(dev):
        R = np.abs(dev) / env
        alertas = np.nonzero(R > 1)[0]
        return {"max_R": float(R.max()), "x_max_R": float(xg[int(R.argmax())]), "n_alertas": int(len(alertas)),
                "primer_x_alerta": float(xg[alertas[0]]) if len(alertas) else None, "alerta": bool(len(alertas))}

    def par(beta):
        return termino_extra(xg, [beta + 1j * gp, (1 - beta) + 1j * gp])

    out["H7b_sano"] = resumen(base_dev)
    out["C_d2b_par_en_la_recta"] = resumen(base_dev - 2 * (2 * termino_extra(xg, [0.5 + 1j * gp])))
    out["M6b_par_falso_beta_0_75"] = resumen(base_dev - 2 * par(0.75))
    out["barrido_beta"] = {str(b): resumen(base_dev - 2 * par(b)) for b in (0.55, 0.6, 0.75, 0.9)}
    out["cociente_amplitud_par_sobre_cota_en_1e12"] = {str(b): float(np.max(np.abs(2 * par(b)[-200:])) / env[-1]) for b in (0.55, 0.6, 0.75, 0.9)}
    out["duracion_s"] = round(time.time() - t0, 1)
    (Path(carpeta) / "TC009-d2.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    {"a": parte_a, "b": parte_b, "c": parte_c, "d": parte_d, "d2": parte_d2}[sys.argv[1]](sys.argv[2])
